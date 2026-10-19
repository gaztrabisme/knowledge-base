"""Offline P5L contracts: no model loads, live searches, or host probes."""
import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path
from types import ModuleType, SimpleNamespace
from unittest.mock import Mock, patch
from urllib.error import URLError

from scripts.fp import check_latency as check
from scripts import bench_latency as bench
from scripts.fp import latency_health as health_checks


class LatencyTests(unittest.TestCase):
    def run_fake(self, timings, *, health=None, result_counts=None, metadata_source=None):
        receipt = Path(self.temp.name) / 'receipt.json'
        timing_source = Mock(return_value={
            'totals_ms': timings, 'embeds_ms': [1.0] * len(timings),
            'result_counts': result_counts if result_counts is not None else [10] * len(timings),
        })
        metadata = {'alias': 'developer_knowledge', 'collection': 'developer_knowledge_v11',
                    'embedder_id': 'google/embeddinggemma-2', 'device': 'cpu'}
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            code = check.run_check(receipt, timing_source=timing_source,
                                   health_source=health or (lambda: {'free_percent': 20, 'gpu_tenants': []}),
                                   metadata_source=metadata_source or (lambda: metadata))
        return code, json.loads(receipt.read_text()), timing_source

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)

    def test_pass_at_limit_with_receipt(self):
        code, receipt, source = self.run_fake([150.0] * 438)
        self.assertEqual(code, 0)
        self.assertEqual(receipt['status'], 'PASS')
        self.assertEqual(receipt['median_ms'], 150.0)
        self.assertEqual(receipt['p95_ms'], 150.0)
        self.assertEqual(receipt['n'], 438)
        self.assertEqual(receipt['collection'], 'developer_knowledge_v11')
        self.assertEqual(receipt['device'], 'cpu')
        self.assertEqual(receipt['embedder_id'], 'google/embeddinggemma-2')
        self.assertEqual(len(source.call_args.args[0]), 438)

    def test_fail_above_limit_without_rounding_to_pass(self):
        code, receipt, _ = self.run_fake([150.00001] * 438)
        self.assertEqual(code, 1)
        self.assertEqual(receipt['status'], 'FAIL')

    def test_refuse_busy_gpu_before_timing(self):
        code, receipt, source = self.run_fake([1] * 438, health=lambda: {
            'free_percent': 90, 'gpu_tenants': [{'pid': 42, 'kind': 'omlx'}]})
        self.assertEqual(code, 2)
        self.assertEqual(receipt['status'], 'REFUSED')
        self.assertIn('GPU', receipt['reason'])
        source.assert_not_called()

    def test_refuse_memory_below_twenty_before_timing(self):
        code, receipt, source = self.run_fake([1] * 438, health=lambda: {
            'free_percent': 19, 'gpu_tenants': []})
        self.assertEqual(code, 2)
        self.assertIn('19', receipt['reason'])
        source.assert_not_called()

    def test_refuse_unknown_memory_instead_of_benchmarking(self):
        def unknown():
            raise check.Refusal('memory_pressure unavailable')
        code, receipt, source = self.run_fake([1] * 438, health=unknown)
        self.assertEqual(code, 2)
        self.assertIn('unavailable', receipt['reason'])
        source.assert_not_called()

    def test_loaded_mac_after_measurement_invalidates_receipt(self):
        health = Mock(side_effect=[{'free_percent': 80, 'gpu_tenants': []},
                                   {'free_percent': 19, 'gpu_tenants': []}])
        code, receipt, source = self.run_fake([1] * 438, health=health)
        self.assertEqual(code, 2)
        self.assertEqual(receipt['status'], 'REFUSED')
        source.assert_called_once()

    def test_invalid_or_incomplete_samples_cannot_pass(self):
        for timings in ([], [1] * 437, [float('nan')] * 438,
                        [float('inf')] * 438, [-1] * 438):
            with self.subTest(timings=timings[:1]):
                code, receipt, _ = self.run_fake(timings)
                self.assertEqual(code, 2)
                self.assertEqual(receipt['status'], 'REFUSED')

    def test_p95_is_nearest_rank_not_maximum(self):
        code, receipt, _ = self.run_fake(list(range(1, 439)))
        self.assertEqual(code, 1)
        self.assertEqual(receipt['median_ms'], 219.5)
        self.assertEqual(receipt['p95_ms'], 417)

    def test_only_median_is_the_approved_latency_limit(self):
        code, receipt, _ = self.run_fake([150] * 400 + [900] * 38)
        self.assertEqual(code, 0)
        self.assertEqual(receipt['median_ms'], 150)
        self.assertEqual(receipt['p95_ms'], 900)

    def test_empty_search_results_cannot_pass(self):
        code, receipt, _ = self.run_fake([1] * 438, result_counts=[0] * 438)
        self.assertEqual(code, 2)
        self.assertIn('empty results', receipt['reason'])

    def test_alias_change_during_measurement_invalidates_receipt(self):
        metadata = {'alias': 'developer_knowledge', 'collection': 'developer_knowledge_v11',
                    'embedder_id': 'google/embeddinggemma-2', 'device': 'cpu'}
        source = Mock(side_effect=[metadata, {**metadata, 'collection': 'developer_knowledge_v10'}])
        code, receipt, _ = self.run_fake([1] * 438, metadata_source=source)
        self.assertEqual(code, 2)
        self.assertIn('identity changed', receipt['reason'])

    def test_memory_pressure_parses_free_percentage(self):
        self.assertEqual(health_checks.parse_memory_pressure(
            'Pages free: 100\nSystem-wide memory free percentage: 20%\n'), 20)
        with self.assertRaises(check.Refusal):
            health_checks.parse_memory_pressure('no percentage')

    def test_gpu_tenant_output_never_contains_process_arguments(self):
        with patch.object(health_checks, 'read_omlx_status',
                          return_value={'models_loaded': 1, 'models_loading': 0}):
            tenants = health_checks.find_gpu_tenants(
                '42 100 /opt/homebrew/bin/omlx serve --api-key SECRET\n'
                '43 100 /Applications/LM Studio.app/Contents/llmster\n'
                '44 100 /usr/bin/python -m mlx_lm.server\n'
                '45 100 /usr/bin/python knowledge_base/server.py\n')
        self.assertEqual({t['pid'] for t in tenants}, {42, 43, 44})
        self.assertNotIn('SECRET', json.dumps(tenants))

    def test_empty_process_inventory_is_a_refusal(self):
        for inventory in ('', 'unreadable'):
            with self.assertRaises(check.Refusal):
                health_checks.find_gpu_tenants(inventory)

    def test_prompts_and_search_patterns_are_not_gpu_tenants(self):
        self.assertEqual(health_checks.find_gpu_tenants(
            '123 100 /usr/bin/rg omlx README.md\n'
            '124 100 codex --prompt review omlx GPU refusal logic with unbalanced "quotes\n'
            '125 10485760 /usr/bin/python worker.py --prompt mcp.server\n'),
            [{'pid': 125, 'kind': 'Python worker (possible GPU tenant)'}])

    def test_generic_python_worker_cannot_hide_an_mps_tenant(self):
        tenants = health_checks.find_gpu_tenants(
            '125 10485760 /usr/bin/python train.py --device mps\n'
            '126 10485760 /usr/bin/python main.py\n'
            '127 10485760 /Library/Frameworks/Python.framework/Versions/3.11/Resources/Python.app/Contents/MacOS/Python main.py\n'
            '128 10485760 /usr/bin/pythonw3.11 main.py\n')
        self.assertEqual({t['pid'] for t in tenants}, {125, 126, 127, 128})
        with self.assertRaisesRegex(check.Refusal, 'GPU tenant present'):
            health_checks.require_quiet({'free_percent': 92, 'gpu_tenants': tenants})

    def test_october_17_idle_omlx_and_small_tooling_processes_are_quiet(self):
        # PIDs from the refusal receipt; launch identities from the P5Lb brief.
        # The receipt omits argv/RSS, so commands and small RSS are fixture data.
        workers = [3619, 3652, 3715, 8226, 8234, 8248, 14670, 14687, 14692,
                   17315, 17319, 17330, 41520, 55949, 7959, 7965, 7983, 9714]
        commands = ['-m subagent_mcp', '/tools/subagent-mcp/server.py',
                    '-m knowledge_base.server', '/tools/pyright-langserver.py',
                    '-c from multiprocessing.resource_tracker import main;main(5)',
                    '-m mcp.server']
        inventory = ('708 204800 /Applications/oMLX.app/Contents/MacOS/oMLX\n'
                     '4418 204800 /opt/homebrew/bin/omlx-server\n')
        inventory += ''.join(f'{pid} 102400 /usr/bin/python {commands[i % len(commands)]}\n'
                             for i, pid in enumerate(workers))
        with patch.object(health_checks, 'read_omlx_status',
                          return_value={'models_loaded': 0, 'models_loading': 0}) as status:
            tenants = health_checks.find_gpu_tenants(inventory)
        self.assertEqual(tenants, [])
        status.assert_called_once_with()
        health_checks.require_quiet({'free_percent': 92, 'gpu_tenants': tenants})

    def test_omlx_loaded_or_loading_models_refuse_even_with_small_rss(self):
        for loaded, loading in [(1, 0), (0, 1)]:
            with self.subTest(loaded=loaded, loading=loading), \
                    patch.object(health_checks, 'read_omlx_status',
                                 return_value={'models_loaded': loaded, 'models_loading': loading}):
                tenants = health_checks.find_gpu_tenants(
                    '708 100 /Applications/oMLX.app/Contents/MacOS/oMLX\n'
                    '4418 100 /usr/bin/python -m omlx.server\n')
                self.assertEqual({t['pid'] for t in tenants}, {708, 4418})
                with self.assertRaisesRegex(check.Refusal, 'GPU tenant present'):
                    health_checks.require_quiet({'free_percent': 92, 'gpu_tenants': tenants})

    def test_python_rss_threshold_is_strict_and_configurable(self):
        inventory = ('1 4194304 /usr/bin/python worker.py\n'
                     '2 4194305 /usr/bin/python worker.py\n'
                     '3 10485760 /usr/bin/python worker.py\n')
        self.assertEqual({t['pid'] for t in health_checks.find_gpu_tenants(inventory)}, {2, 3})
        self.assertEqual(health_checks.find_gpu_tenants(inventory, python_rss_gb=10), [])

    def test_large_tooling_is_allowlisted_but_named_model_workers_stay_tenants(self):
        tooling = ['-m subagent_mcp', '/tools/subagent-mcp/server.py',
                   '-m knowledge_base.server', 'knowledge_base/server.py',
                   '/tools/pyright-langserver.py', '-m mcp.server',
                   '-m mcp_server_git', '-m mcp.server.fastmcp',
                   '-c from multiprocessing.resource_tracker import main;main(5)']
        inventory = ''.join(f'{i} 10485760 /usr/bin/python {cmd}\n'
                            for i, cmd in enumerate(tooling, start=1))
        inventory += ('100 100 /usr/bin/python -m mlx_lm.generate\n'
                      '101 100 /usr/bin/python -m mlx_lm.server\n'
                      '102 100 /usr/bin/python -m torch.distributed.run train.py\n'
                      '103 100 /usr/bin/python train.py\n')
        self.assertEqual({t['pid'] for t in health_checks.find_gpu_tenants(inventory)},
                         {100, 101, 102, 103})

    def test_omlx_status_failure_refuses_without_printing_credentials(self):
        with patch.object(Path, 'read_text', return_value='{"auth":{"api_key":"SECRET"}}'), \
                patch.object(health_checks, 'HTTPConnection',
                             side_effect=URLError('SECRET')):
            with self.assertRaisesRegex(check.Refusal, 'oMLX.*unknown') as error:
                health_checks.find_gpu_tenants('708 100 /opt/homebrew/bin/omlx-server\n')
        self.assertNotIn('SECRET', str(error.exception))

    def test_omlx_status_uses_authenticated_read_and_rejects_invalid_counters(self):
        for payload in [{'models_loaded': 0, 'models_loading': 0}, {},
                        {'models_loaded': -1, 'models_loading': 0},
                        {'models_loaded': True, 'models_loading': 0},
                        {'models_loaded': '0', 'models_loading': 0}]:
            with self.subTest(payload=payload), \
                    patch.object(Path, 'read_text', return_value='{"auth":{"api_key":"SECRET"}}'), \
                    patch.object(health_checks, 'HTTPConnection') as request:
                response = io.BytesIO(json.dumps(payload).encode())
                response.status = 200
                request.return_value.getresponse.return_value = response
                if payload == {'models_loaded': 0, 'models_loading': 0}:
                    self.assertEqual(health_checks.read_omlx_status(), payload)
                    request.assert_called_once_with('127.0.0.1', 8000, timeout=5)
                    request.return_value.request.assert_called_once_with(
                        'GET', '/api/status', headers={'Authorization': 'Bearer SECRET'})
                    request.return_value.close.assert_called_once_with()
                else:
                    with self.assertRaises(check.Refusal):
                        health_checks.read_omlx_status()

    def test_omlx_redirect_or_http_error_is_unknown_and_does_not_forward_key(self):
        for http_status in [302, 401, 500]:
            with self.subTest(http_status=http_status), \
                    patch.object(Path, 'read_text', return_value='{"auth":{"api_key":"SECRET"}}'), \
                    patch.object(health_checks, 'HTTPConnection') as connection:
                connection.return_value.getresponse.return_value.status = http_status
                with self.assertRaisesRegex(check.Refusal, 'unknown') as error:
                    health_checks.read_omlx_status()
                self.assertNotIn('SECRET', str(error.exception))
                self.assertEqual(connection.return_value.request.call_count, 1)
                connection.return_value.close.assert_called_once_with()

    def test_invalid_rss_or_threshold_refuses_and_absent_omlx_needs_no_status(self):
        with patch.object(health_checks, 'read_omlx_status') as status:
            self.assertEqual(health_checks.find_gpu_tenants('1 100 /usr/bin/python worker.py\n'), [])
            status.assert_not_called()
        for inventory in ['1 unknown /usr/bin/python worker.py', '1 /usr/bin/python worker.py']:
            with self.subTest(inventory=inventory), self.assertRaises(check.Refusal):
                health_checks.find_gpu_tenants(inventory)
        for threshold in [0, -1, float('nan'), float('inf')]:
            with self.subTest(threshold=threshold), self.assertRaises(check.Refusal):
                health_checks.find_gpu_tenants('1 100 /usr/bin/python worker.py', python_rss_gb=threshold)

    def test_mac_health_reads_rss_and_uses_configured_threshold(self):
        for threshold, pids in [(4, {10}), (8, set())]:
            with self.subTest(threshold=threshold), \
                    patch.object(health_checks.sys, 'platform', 'darwin'), \
                    patch.object(health_checks.subprocess, 'run', side_effect=[
                        SimpleNamespace(stdout='System-wide memory free percentage: 20%\n'),
                        SimpleNamespace(stdout='10 8388608 /usr/bin/python worker.py\n')]) as commands:
                health = health_checks.mac_health(python_rss_gb=threshold)
                self.assertEqual(health['free_percent'], 20)
                self.assertEqual({t['pid'] for t in health['gpu_tenants']}, pids)
                self.assertEqual(commands.call_args.args[0],
                                 ['/bin/ps', '-ww', '-axo', 'pid=,rss=,command='])

    def test_python_launch_options_cannot_hide_named_tenants(self):
        for options in ['-W ignore -m ', '-X dev -m ',
                        '--check-hash-based-pycs always -m ', '-I -u -m ', '-m']:
            with self.subTest(options=options), \
                    patch.object(health_checks, 'read_omlx_status',
                                 return_value={'models_loaded': 1, 'models_loading': 0}) as status:
                tenants = health_checks.find_gpu_tenants(
                    f'1 100 /usr/bin/python {options}omlx.server\n'
                    f'2 100 /usr/bin/python {options}mlx_lm.server\n')
                self.assertEqual({t['pid'] for t in tenants}, {1, 2})
                status.assert_called_once_with()

    def test_unquoted_python_executable_path_with_spaces_obeys_rss_guard(self):
        executable = Path(self.temp.name) / 'Application Support/tools/bin/python'
        executable.parent.mkdir(parents=True)
        executable.touch()
        tenants = health_checks.find_gpu_tenants(f'3 10485760 {executable} worker.py\n')
        self.assertEqual({t['pid'] for t in tenants}, {3})

    def test_missing_decision_overwrites_previous_pass_with_refusal(self):
        self.run_fake([1] * 438)
        with patch.object(check, 'LIMIT_PATH', check.ROOT / 'missing-limit.json'):
            code, receipt, source = self.run_fake([1] * 438)
        self.assertEqual(code, 2)
        self.assertEqual(receipt['status'], 'REFUSED')
        self.assertNotIn('median_ms', receipt)
        source.assert_not_called()

    def test_interrupted_measurement_invalidates_previous_pass(self):
        self.run_fake([1] * 438)
        def interrupted():
            raise KeyboardInterrupt()
        code, receipt, source = self.run_fake([1] * 438, health=interrupted)
        self.assertEqual(code, 2)
        self.assertEqual(receipt['status'], 'REFUSED')
        self.assertIn('interrupted', receipt['reason'])
        self.assertNotIn('median_ms', receipt)
        source.assert_not_called()

    def test_workload_hash_drift_refuses_before_timing(self):
        original = check.sha256
        def drift(path):
            return 'changed' if path.suffix == '.jsonl' else original(path)
        with patch.object(check, 'sha256', side_effect=drift):
            code, receipt, source = self.run_fake([1] * 438)
        self.assertEqual(code, 2)
        self.assertIn('query file changed', receipt['reason'])
        source.assert_not_called()

    def test_unexpected_error_does_not_print_keys(self):
        def broken():
            raise RuntimeError('SECRET-API-KEY')
        code, receipt, source = self.run_fake([1] * 438, health=broken)
        self.assertEqual(code, 2)
        self.assertNotIn('SECRET', json.dumps(receipt))
        source.assert_not_called()

    def test_live_adapter_cpu_and_server_only_alias_resolution(self):
        config = ModuleType('knowledge_base.config')
        config.COLLECTION_NAME = 'developer_knowledge'
        config.EMBEDDING_MODEL = 'google/embeddinggemma-2'
        config.EMBEDDING_DIM = 768
        qdrant = ModuleType('qdrant_client')
        client = Mock()
        qdrant.QdrantClient = Mock(return_value=client)
        client.get_aliases.return_value.aliases = [SimpleNamespace(
            alias_name='developer_knowledge', collection_name='developer_knowledge_v11')]
        client.get_collection.return_value = SimpleNamespace(points_count=330833,
            config=SimpleNamespace(params=SimpleNamespace(vectors=SimpleNamespace(size=768))))
        with patch.dict('sys.modules', {'knowledge_base.config': config, 'qdrant_client': qdrant}), \
                patch.dict('os.environ', {'KB_DEVICE': 'mps', 'KB_QDRANT_URL': 'http://127.0.0.1:6333'}):
            live = check.LiveTimingSource()
            self.assertEqual(live.metadata()['collection'], 'developer_knowledge_v11')
            self.assertEqual(__import__('os').environ['KB_DEVICE'], 'cpu')
            qdrant.QdrantClient.assert_called_once_with(url='http://127.0.0.1:6333', timeout=30)
            client.get_collection.assert_called_once_with('developer_knowledge')
            config.EMBEDDING_MODEL = 'google/embeddinggemma-300m'
            with self.assertRaisesRegex(check.Refusal, 'loader does not guarantee'):
                live.metadata()
            config.EMBEDDING_MODEL = 'google/embeddinggemma-2'
            client.get_aliases.side_effect = RuntimeError('SECRET')
            with self.assertRaises(RuntimeError):
                live.metadata()
            # No embedded-store fallback or alternate client is constructed.
            self.assertEqual(qdrant.QdrantClient.call_count, 1)
            live.close()
            client.close.assert_called_once()

    def test_live_adapter_checks_device_and_memory_after_warmup_before_timing(self):
        index = ModuleType('knowledge_base.index')
        index.embed_texts = Mock()
        index.get_model = Mock(return_value=SimpleNamespace(device='cpu'))
        search = ModuleType('knowledge_base.search')
        search.hybrid_search = Mock(return_value=['hit'])
        search.get_ranker = Mock(return_value=SimpleNamespace(device='cpu'))
        torch = ModuleType('torch')
        torch.get_num_threads = Mock(return_value=8)
        modules = {'knowledge_base.index': index, 'knowledge_base.search': search, 'torch': torch}
        for device, free, expected_error in [('mps', 80, 'both be on CPU'),
                                              ('cpu', 19, 'below 20'), ('cpu', 20, None)]:
            with self.subTest(device=device, free=free), patch.dict('sys.modules', modules), \
                    patch.object(check, 'mac_health', return_value={'free_percent': free, 'gpu_tenants': []}), \
                    patch.object(bench.time, 'perf_counter', side_effect=[0, .001, 1, 1.15]) as clock:
                index.get_model.return_value.device = device
                index.embed_texts.reset_mock()
                search.hybrid_search.reset_mock()
                if expected_error:
                    with self.assertRaisesRegex(check.Refusal, expected_error):
                        check.LiveTimingSource().measure(['a'])
                    clock.assert_not_called()
                    self.assertEqual(index.embed_texts.call_count, 1)
                    self.assertEqual(search.hybrid_search.call_count, 1)
                else:
                    samples = check.LiveTimingSource().measure(['a'])
                    self.assertEqual(samples['model_devices'], {'embedder': 'cpu', 'reranker': 'cpu'})
                    self.assertEqual(samples['cpu_threads'], 8)
                    self.assertEqual(clock.call_count, 4)

    def test_benchmark_preserves_warmup_and_existing_timing_order(self):
        events = []
        def search(q, client, **kwargs):
            events.append(('search', q, kwargs))
            return ['hit']
        def embed(q, **kwargs):
            events.append(('embed', q, kwargs))
        with patch.object(bench.time, 'perf_counter', side_effect=[0, .001, 1, 1.15, 2, 2.002, 3, 3.16]):
            result = bench.measure_queries(['a', 'b'], object(),
                                           hybrid_search=search, embed_texts=embed)
        self.assertEqual([e[:2] for e in events], [
            ('search', 'a'), ('embed', ['a']), ('embed', ['a']),
            ('search', 'a'), ('embed', ['b']), ('search', 'b')])
        self.assertEqual(events[0][2], {'top_k': 10, 'rerank': True})
        self.assertAlmostEqual(result['totals_ms'][0], 150)
        self.assertAlmostEqual(result['totals_ms'][1], 160)
        self.assertEqual(result['result_counts'], [1, 1])


if __name__ == '__main__':
    unittest.main()
