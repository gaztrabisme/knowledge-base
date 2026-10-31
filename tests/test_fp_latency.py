"""Offline P5L contracts: no model loads, live searches, or host probes.

KB workers refuse by default; an explicit opt-in allows only those at or below
the Python RSS threshold and records the policy/count in each health snapshot.
"""
import contextlib
import io
import importlib.util
import json
import tempfile
import time
import signal
import threading
import unittest
from pathlib import Path
from types import ModuleType, SimpleNamespace
from unittest.mock import Mock, patch
from urllib.error import URLError

import knowledge_base

from scripts.fp import check_latency as check
from scripts import bench_latency as bench
from scripts.fp import latency_health as health_checks


class LatencyTests(unittest.TestCase):
    def fake_searcher(self, *, before_search=None, results=None, scale_steps=False):
        search = ModuleType('knowledge_base.search')
        search.now = 0.0
        search.calls = 0

        def advance(seconds, value):
            factor = max(1, search.calls - 1) if scale_steps else 1
            search.now += seconds * factor
            return value

        search.embed_texts = Mock(side_effect=lambda *a, **k: advance(.001, [[1]]))
        search.text_to_sparse_vector = Mock(side_effect=lambda q: advance(.001, [1]))
        search._rerank = Mock(side_effect=lambda q, rows, k: advance(.003, rows))
        search.client = SimpleNamespace(query_points=Mock(
            side_effect=lambda **kw: advance(.001, ['hit'] if results is None else results)))

        def hybrid_search(query, client, *, top_k, rerank):
            search.calls += 1
            if before_search is not None:
                before_search(query, search.calls - 1)  # zero is warmup
            search.embed_texts([query], task='retrieval.query')
            search.text_to_sparse_vector(query)
            rows = client.query_points(query=query)
            if rerank and rows:
                rows = search._rerank(query, rows, top_k)
            return rows

        search.hybrid_search = Mock(side_effect=hybrid_search)
        return search

    def run_fake(self, timings, *, health=None, result_counts=None, metadata_source=None):
        receipt = Path(self.temp.name) / 'receipt.json'
        samples = {
            'totals_ms': timings, 'embeds_ms': [1.0] * len(timings),
            'retrievals_ms': [2.0] * len(timings), 'reranks_ms': [3.0] * len(timings),
            'result_counts': result_counts if result_counts is not None else [10] * len(timings),
        }
        def measure(queries, *, on_sample, check_budget):
            for i, query in enumerate(queries[:len(timings)]):
                check_budget()
                on_sample(dict(query_index=i + 1, query=query,
                               **{field: samples[key][i] for key, field in check.TIMING_FIELDS.items()}))
            return samples
        timing_source = Mock(side_effect=measure)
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
        code, receipt, source = self.run_fake([1800.0] * 438)
        self.assertEqual(code, 0)
        self.assertEqual(receipt['status'], 'PASS')
        self.assertEqual(receipt['median_ms'], 1800.0)
        self.assertEqual(receipt['p95_ms'], 1800.0)
        self.assertEqual(receipt['n'], 438)
        self.assertEqual(receipt['collection'], 'developer_knowledge_v11')
        self.assertEqual(receipt['device'], 'cpu')
        self.assertEqual(receipt['embedder_id'], 'google/embeddinggemma-2')
        self.assertEqual(len(source.call_args.args[0]), 438)

    def test_newest_limit_record_preserves_old_decision_and_fixed_workload(self):
        old = json.loads((check.ROOT / 'data/bench/latency-limit-2026-10-16.json').read_text())
        newest = json.loads(check.LIMIT_PATH.read_text())
        self.assertEqual(check.LIMIT_PATH.name, 'latency-limit-2026-10-21.json')
        self.assertEqual(old['limit']['median_ms'], 150)
        self.assertEqual(newest['limit']['median_ms'], 1800)
        self.assertEqual(newest['measurement_plan'], old['measurement_plan'])
        self.assertEqual(newest['scope']['candidates'], 50)
        self.assertIn('Query speed, chosen', newest['provenance'])
        self.assertEqual(newest['supersedes']['sha256'], check.sha256(
            check.ROOT / newest['supersedes']['path']))

    def test_limit_discovery_uses_newest_dated_record_not_file_order(self):
        folder = Path(self.temp.name)
        for name in ['latency-limit-2026-10-21.json', 'latency-limit-2026-10-16.json',
                     'latency-limit-draft.json', 'latency-limit-2026-10-22.json']:
            (folder / name).touch()
        self.assertEqual(check.newest_limit_path(folder).name, 'latency-limit-2026-10-22.json')

    def test_mps_reranker_still_refuses_another_gpu_tenant_before_timing(self):
        metadata = {'alias': 'developer_knowledge', 'collection': 'developer_knowledge_v11',
                    'embedder_id': 'google/embeddinggemma-2', 'device': 'cpu', 'reranker_device': 'mps'}
        code, receipt, source = self.run_fake([1] * 438, metadata_source=lambda: metadata,
            health=lambda: {'free_percent': 80, 'gpu_tenants': [{'pid': 42, 'kind': 'Metal job'}]})
        self.assertEqual(code, 2)
        self.assertIn('GPU tenant', receipt['reason'])
        source.assert_not_called()

    def test_fail_above_limit_without_rounding_to_pass(self):
        code, receipt, _ = self.run_fake([1800.00001] * 438)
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
        self.assertEqual(code, 0)
        self.assertEqual(receipt['median_ms'], 219.5)
        self.assertEqual(receipt['p95_ms'], 417)

    def test_only_median_is_the_approved_latency_limit(self):
        code, receipt, _ = self.run_fake([1800] * 400 + [9000] * 38)
        self.assertEqual(code, 0)
        self.assertEqual(receipt['median_ms'], 1800)
        self.assertEqual(receipt['p95_ms'], 9000)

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
        self.assertEqual({t['pid'] for t in tenants}, {42, 43, 44, 45})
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
                    '/tools/pyright-langserver.py',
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

    def test_other_kb_server_can_hold_mps_and_is_refused_by_default(self):
        for command in ['-m knowledge_base.server', 'knowledge_base/server.py',
                        '/tools/knowledge_base/search.py']:
            for rss in [100, 10485760]:
                with self.subTest(command=command, rss=rss):
                    tenants = health_checks.find_gpu_tenants(f'42 {rss} /usr/bin/python {command}\n')
                    self.assertEqual(tenants, [{'pid': 42, 'kind': 'KB model worker'}])
                    with self.assertRaisesRegex(check.Refusal, 'GPU tenant present'):
                        health_checks.require_quiet({'free_percent': 80, 'gpu_tenants': tenants})

    def test_allow_idle_kb_servers_passes_at_or_below_python_rss_threshold(self):
        for command in ['-m knowledge_base.server', 'knowledge_base/server.py',
                        '/tools/knowledge_base/search.py']:
            for rss, threshold in [(100, 4), (4194304, 4), (10485760, 10)]:
                with self.subTest(command=command, rss=rss, threshold=threshold):
                    tenants = health_checks.find_gpu_tenants(
                        f'42 {rss} /usr/bin/python {command}\n',
                        python_rss_gb=threshold, allow_idle_kb_servers=True)
                    self.assertEqual(tenants, [])
                    health_checks.require_quiet({'free_percent': 80, 'gpu_tenants': tenants})

    def test_allow_idle_kb_servers_refuses_above_python_rss_threshold(self):
        for command in ['-m knowledge_base.server', 'knowledge_base/server.py',
                        '/tools/knowledge_base/search.py']:
            for rss, threshold in [(4194305, 4), (2097153, 2), (524289, .5)]:
                with self.subTest(command=command, rss=rss, threshold=threshold):
                    tenants = health_checks.find_gpu_tenants(
                        f'42 {rss} /usr/bin/python {command}\n',
                        python_rss_gb=threshold, allow_idle_kb_servers=True)
                    self.assertEqual(tenants, [{'pid': 42, 'kind': 'KB model worker'}])
                    with self.assertRaisesRegex(check.Refusal, 'GPU tenant present'):
                        health_checks.require_quiet({'free_percent': 80, 'gpu_tenants': tenants})

    def test_allow_idle_kb_servers_keeps_every_other_tenant_rule(self):
        inventory = ('1 100 /opt/homebrew/bin/omlx-server\n'
                     '2 100 /usr/bin/python -m torch.distributed.run train.py\n'
                     '3 100 /usr/bin/python train.py\n'
                     '4 100 /usr/bin/python -m mlx_lm.server\n'
                     '5 100 /usr/local/bin/ollama serve\n'
                     '6 100 /usr/local/bin/llama-server\n'
                     '7 100 /Applications/LM Studio.app/Contents/llmster\n'
                     '8 4194305 /usr/bin/python worker.py\n'
                     '9 100 /usr/bin/python /other/worktree/scripts/fp/check_latency.py\n'
                     '10 10485760 /usr/bin/python -m mcp.server\n')
        for loaded, loading in [(1, 0), (0, 1)]:
            with self.subTest(loaded=loaded, loading=loading), \
                    patch.object(health_checks, 'read_omlx_status',
                                 return_value={'models_loaded': loaded, 'models_loading': loading}):
                default_tenants = health_checks.find_gpu_tenants(inventory)
                tenants = health_checks.find_gpu_tenants(inventory, allow_idle_kb_servers=True)
                self.assertEqual(tenants, default_tenants)
                self.assertEqual({t['pid'] for t in tenants}, set(range(1, 10)))
                for tenant in tenants:
                    with self.subTest(kind=tenant['kind']), \
                            self.assertRaisesRegex(check.Refusal, 'GPU tenant present'):
                        health_checks.require_quiet({'free_percent': 80, 'gpu_tenants': [tenant]})

    def test_receipt_records_idle_kb_policy_and_allowed_count_in_both_health_snapshots(self):
        for allow in [False, True]:
            inventory = '10 100 /usr/bin/python -m mcp.server --api-key SECRET\n'
            if allow:
                inventory += '11 100 /usr/bin/python -m knowledge_base.server --api-key SECRET\n'
            after = inventory + ('12 4194304 /usr/bin/python knowledge_base/server.py\n' if allow else '')
            with self.subTest(allow=allow), \
                    patch.object(health_checks.sys, 'platform', 'darwin'), \
                    patch.object(health_checks.subprocess, 'run', side_effect=[
                        SimpleNamespace(stdout='System-wide memory free percentage: 80%\n'),
                        SimpleNamespace(stdout=inventory),
                        SimpleNamespace(stdout='System-wide memory free percentage: 80%\n'),
                        SimpleNamespace(stdout=after)]):
                code, receipt, _ = self.run_fake([1] * 438, health=lambda:
                    health_checks.mac_health(allow_idle_kb_servers=allow))
            self.assertEqual(code, 0)
            for key, count in [('health_before', 1), ('health_after', 2)]:
                self.assertIs(receipt[key]['allow_idle_kb_servers'], allow)
                self.assertEqual(receipt[key]['kb_servers_allowed'], count if allow else 0)
                self.assertEqual(receipt[key]['gpu_tenants'], [])
            self.assertNotIn('SECRET', json.dumps(receipt))
            self.assertNotIn('--api-key', json.dumps(receipt))

    def test_refused_receipt_counts_only_kb_servers_allowed_by_opt_in(self):
        inventory = ('11 100 /usr/bin/python -m knowledge_base.server --api-key SECRET\n'
                     '12 4194305 /usr/bin/python knowledge_base/server.py --api-key SECRET\n'
                     '13 100 /usr/bin/python train.py --api-key SECRET\n')
        for allow, pids, count in [(False, {11, 12, 13}, 0), (True, {12, 13}, 1)]:
            with self.subTest(allow=allow), \
                    patch.object(health_checks.sys, 'platform', 'darwin'), \
                    patch.object(health_checks.subprocess, 'run', side_effect=[
                        SimpleNamespace(stdout='System-wide memory free percentage: 80%\n'),
                        SimpleNamespace(stdout=inventory)]):
                code, receipt, source = self.run_fake([1] * 438, health=lambda:
                    health_checks.mac_health(allow_idle_kb_servers=allow))
            self.assertEqual(code, 2)
            self.assertEqual(receipt['status'], 'REFUSED')
            self.assertIs(receipt['health_before']['allow_idle_kb_servers'], allow)
            self.assertEqual(receipt['health_before']['kb_servers_allowed'], count)
            self.assertEqual({t['pid'] for t in receipt['health_before']['gpu_tenants']}, pids)
            self.assertNotIn('SECRET', json.dumps(receipt))
            self.assertNotIn('--api-key', json.dumps(receipt))
            source.assert_not_called()

    def test_main_passes_idle_kb_opt_in_and_rss_threshold_to_all_health_checks(self):
        for options, allow in [([], False), (['--allow-idle-kb-servers'], True)]:
            with self.subTest(allow=allow), \
                    patch('sys.argv', ['check_latency.py', '--python-rss-gb', '2', *options]), \
                    patch.object(check, 'LiveTimingSource') as live, \
                    patch.object(check, 'run_check', return_value=0) as run, \
                    patch.object(check, 'mac_health') as health:
                self.assertEqual(check.main(), 0)
                health_source = run.call_args.kwargs['health_source']
                health_source()
                health.assert_called_once_with(python_rss_gb=2, allow_idle_kb_servers=allow)
                self.assertIs(live.call_args.kwargs['health_source'], health_source)
                live.return_value.close.assert_called_once_with()

    def test_only_this_checker_pid_is_exempt_from_gpu_guard(self):
        for target in [str(health_checks.CHECKER), '/other/worktree/scripts/fp/check_latency.py',
                       '-m scripts.fp.check_latency']:
            with self.subTest(target=target), patch.object(health_checks.os, 'getpid', return_value=42):
                tenants = health_checks.find_gpu_tenants(
                    f'42 10485760 /usr/bin/python {target}\n'
                    f'43 100 /usr/bin/python {target}\n')
                self.assertEqual(tenants, [{'pid': 43, 'kind': 'another latency checker'}])
                with self.assertRaisesRegex(check.Refusal, 'GPU tenant present'):
                    health_checks.require_quiet({'free_percent': 80, 'gpu_tenants': tenants})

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
        config.RERANKER_DEVICE = 'mps'
        config.RERANKER_MODEL = 'cross-encoder/ettin-reranker-150m-v1'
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
            for device in ['cpu', 'mps', 'mps:0']:
                config.RERANKER_DEVICE = device
                self.assertEqual(live.metadata()['reranker_device'], device)
            config.RERANKER_DEVICE = 'cuda'
            with self.assertRaisesRegex(check.Refusal, 'CPU or MPS'):
                live.metadata()
            config.RERANKER_DEVICE = 'mps'
            config.RERANKER_MODEL = 'other-model'
            with self.assertRaisesRegex(check.Refusal, 'approved Ettin'):
                live.metadata()
            config.RERANKER_MODEL = 'cross-encoder/ettin-reranker-150m-v1'
            client.get_aliases.side_effect = RuntimeError('SECRET')
            with self.assertRaises(RuntimeError):
                live.metadata()
            # No embedded-store fallback or alternate client is constructed.
            self.assertEqual(qdrant.QdrantClient.call_count, 1)
            live.close()
            client.close.assert_called_once()

    def test_live_adapter_checks_device_and_memory_after_warmup_before_timing(self):
        search = self.fake_searcher()
        index = ModuleType('knowledge_base.index')
        index.embed_texts = search.embed_texts
        index.get_model = Mock(return_value=SimpleNamespace(device='cpu'))
        search.get_ranker = Mock(return_value=SimpleNamespace(device='cpu'))
        torch = ModuleType('torch')
        torch.get_num_threads = Mock(return_value=8)
        modules = {'knowledge_base.index': index, 'knowledge_base.search': search, 'torch': torch}
        for device, reranker_device, free, expected_error in [
                ('mps', 'cpu', 80, 'embedder must be on CPU'),
                ('cpu', 'cuda', 80, 'reranker must be on CPU or MPS'),
                ('cpu', 'cpu', 19, 'below 20'), ('cpu', 'mps', 19, 'below 20'),
                ('cpu', 'cpu', 20, None), ('cpu', 'mps', 20, None), ('cpu', 'mps:0', 20, None)]:
            with self.subTest(device=device, reranker=reranker_device, free=free), patch.dict('sys.modules', modules), \
                    patch.object(knowledge_base, 'search', search, create=True), \
                    patch.object(check, 'mac_health', return_value={'free_percent': free, 'gpu_tenants': []}), \
                    patch.object(bench.time, 'perf_counter', side_effect=lambda: search.now) as clock:
                index.get_model.return_value.device = device
                search.get_ranker.return_value.device = reranker_device
                index.embed_texts.reset_mock()
                search.hybrid_search.reset_mock()
                live = check.LiveTimingSource()
                live.client = search.client
                if expected_error:
                    with self.assertRaisesRegex(check.Refusal, expected_error):
                        live.measure(['a'])
                    clock.assert_not_called()
                    self.assertEqual(index.embed_texts.call_count, 2)
                    self.assertEqual(search.hybrid_search.call_count, 1)
                else:
                    samples = live.measure(['a'])
                    self.assertEqual(samples['model_devices'], {'embedder': 'cpu', 'reranker': reranker_device})
                    self.assertEqual(samples['cpu_threads'], 8)
                    self.assertEqual(clock.call_count, 10)
                    self.assertAlmostEqual(samples['embeds_ms'][0], 1)
                    self.assertAlmostEqual(samples['retrievals_ms'][0], 2)
                    self.assertAlmostEqual(samples['reranks_ms'][0], 3)

    def test_fallback_during_timed_queries_refuses_mixed_device_receipt(self):
        search = self.fake_searcher()
        model = SimpleNamespace(device='mps')
        search.get_ranker = Mock(return_value=model)
        index = ModuleType('knowledge_base.index')
        index.embed_texts = search.embed_texts
        index.get_model = Mock(return_value=SimpleNamespace(device='cpu'))
        torch = ModuleType('torch')
        torch.get_num_threads = Mock(return_value=8)
        original = search.hybrid_search.side_effect
        def query(*args, **kwargs):
            result = original(*args, **kwargs)
            if search.calls > 1:
                model.device = 'cpu'
            return result
        search.hybrid_search.side_effect = query
        with patch.dict('sys.modules', {'knowledge_base.index': index, 'knowledge_base.search': search, 'torch': torch}), \
                patch.object(knowledge_base, 'search', search, create=True):
            live = check.LiveTimingSource(health_source=lambda: {'free_percent': 80, 'gpu_tenants': []})
            live.client = search.client
            with self.assertRaisesRegex(check.Refusal, 'devices changed'):
                live.measure(['a'])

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

    def test_profiled_samples_reset_each_query_and_restore_hooks(self):
        search = self.fake_searcher(scale_steps=True)
        originals = {name: getattr(search, name)
                     for name in ('embed_texts', 'text_to_sparse_vector', '_rerank')}
        query_points = search.client.query_points
        with patch.object(bench.time, 'perf_counter', side_effect=lambda: search.now):
            samples = bench.measure_queries(['a', 'b'], search.client,
                hybrid_search=search.hybrid_search, embed_texts=search.embed_texts, search_module=search)
        for key, expected in [('totals_ms', [6, 12]), ('embeds_ms', [1, 2]),
                              ('retrievals_ms', [2, 4]), ('reranks_ms', [3, 6])]:
            for actual, value in zip(samples[key], expected, strict=True):
                self.assertAlmostEqual(actual, value)
        for name, original in originals.items():
            self.assertIs(getattr(search, name), original)
        self.assertIs(search.client.query_points, query_points)
        self.assertEqual(search.embed_texts.call_count, 4)  # two warmups + two queries

    def test_profile_hooks_restore_after_stage_or_sample_exception(self):
        for failure in ('embed_texts', 'text_to_sparse_vector', 'query_points', '_rerank', 'on_sample'):
            with self.subTest(failure=failure):
                search = self.fake_searcher()
                originals = {name: getattr(search, name)
                             for name in ('embed_texts', 'text_to_sparse_vector', '_rerank')}
                query_points = search.client.query_points

                def raise_error(*args, **kwargs):
                    raise RuntimeError('test failure')

                def after_warmup():
                    if failure != 'on_sample':
                        target = search.client if failure == 'query_points' else search
                        getattr(target, failure).side_effect = raise_error

                with patch.object(bench.time, 'perf_counter', side_effect=lambda: search.now), \
                        self.assertRaisesRegex(RuntimeError, 'test failure'):
                    bench.measure_queries(['q'], search.client, hybrid_search=search.hybrid_search,
                        embed_texts=search.embed_texts, search_module=search, after_warmup=after_warmup,
                        on_sample=raise_error if failure == 'on_sample' else None)
                for name, original in originals.items():
                    self.assertIs(getattr(search, name), original)
                self.assertIs(search.client.query_points, query_points)

    def test_profiling_restores_inherited_client_method_without_override(self):
        search = self.fake_searcher()
        class Client:
            def query_points(self, **kwargs):
                return search.client.query_points(**kwargs)
        client = Client()
        with patch.object(bench.time, 'perf_counter', side_effect=lambda: search.now):
            samples = bench.measure_queries(['q'], client, hybrid_search=search.hybrid_search,
                embed_texts=search.embed_texts, search_module=search)
        self.assertAlmostEqual(samples['retrievals_ms'][0], 2)
        self.assertNotIn('query_points', vars(client))
        self.assertIs(client.query_points.__func__, Client.query_points)

    def run_profiled(self, search=None, *, n=51, max_seconds=2400):
        search = search if search is not None else self.fake_searcher()
        receipt_path = Path(self.temp.name) / 'profile.json'
        metadata = {'alias': 'developer_knowledge', 'collection': 'live',
                    'embedder_id': 'test', 'device': 'cpu'}
        output = io.StringIO()
        def timing_source(queries, **kwargs):
            return bench.measure_queries(queries, search.client, hybrid_search=search.hybrid_search,
                                         embed_texts=search.embed_texts, search_module=search, **kwargs)
        with patch.object(check, 'load_workload', return_value=[f'q{i}' for i in range(n)]), \
                patch.object(bench.time, 'perf_counter', side_effect=lambda: search.now), \
                contextlib.redirect_stdout(output), contextlib.redirect_stderr(io.StringIO()):
            code = check.run_check(receipt_path, timing_source=timing_source,
                                   health_source=lambda: {'free_percent': 80, 'gpu_tenants': []},
                                   metadata_source=lambda: metadata, max_seconds=max_seconds)
        return code, json.loads(receipt_path.read_text()), output.getvalue()

    def test_profiled_search_writes_each_line_before_next_query_and_reports_progress(self):
        journal = Path(self.temp.name) / 'profile.timings.jsonl'
        def before_search(query, index):
            if index:
                self.assertEqual(len(journal.read_text().splitlines()), index - 1)
        code, receipt, output = self.run_profiled(self.fake_searcher(before_search=before_search))
        self.assertEqual(code, 0)
        self.assertEqual(receipt['status'], 'PASS')
        rows = [json.loads(line) for line in journal.read_text().splitlines()]
        self.assertEqual(len(rows), 51)
        self.assertEqual(rows[0]['query'], 'q0')
        self.assertEqual(rows[-1]['query_index'], 51)
        self.assertEqual(rows[0]['result_count'], 1)
        for step, expected in [('embed', 1), ('retrieval', 2), ('rerank', 3)]:
            self.assertAlmostEqual(rows[0][f'{step}_ms'], expected)
            self.assertAlmostEqual(receipt[f'{step}_median_ms'], expected)
            self.assertAlmostEqual(receipt[f'{step}_p95_ms'], expected)
        progress = [line for line in output.splitlines() if line.startswith('Progress:')]
        self.assertEqual(len(progress), 2)
        self.assertIn('n=25/51', progress[0])
        self.assertIn('n=50/51', progress[1])
        for step in ['total', 'embed', 'retrieval', 'rerank']:
            self.assertIn(f'{step} median=', progress[0])
        self.assertIn('p95=', progress[0])

    def test_budget_interrupts_active_query_and_keeps_partial_stats(self):
        def before_search(query, index):
            if index == 3:
                time.sleep(1)
        search = self.fake_searcher(before_search=before_search, scale_steps=True)
        originals = {name: getattr(search, name)
                     for name in ('embed_texts', 'text_to_sparse_vector', '_rerank')}
        query_points = search.client.query_points
        code, receipt, output = self.run_profiled(search, max_seconds=.05)
        self.assertEqual(code, 2)
        self.assertEqual(receipt['status'], 'INCOMPLETE')
        self.assertEqual(receipt['n'], 2)
        self.assertIn('budget', receipt['reason'])
        self.assertAlmostEqual(receipt['embed_median_ms'], 1.5)
        self.assertAlmostEqual(receipt['embed_p95_ms'], 2)
        self.assertAlmostEqual(receipt['retrieval_median_ms'], 3)
        self.assertAlmostEqual(receipt['rerank_p95_ms'], 6)
        self.assertEqual(len(Path(receipt['timings_file']).read_text().splitlines()), 2)
        self.assertIn('INCOMPLETE:', output)
        for name, original in originals.items():
            self.assertIs(getattr(search, name), original)
        self.assertIs(search.client.query_points, query_points)

    def test_budget_during_warmup_has_zero_samples_and_null_stats(self):
        def before_search(*args):
            time.sleep(1)
        code, receipt, _ = self.run_profiled(self.fake_searcher(before_search=before_search), max_seconds=.02)
        self.assertEqual(code, 2)
        self.assertEqual(receipt['status'], 'INCOMPLETE')
        self.assertEqual(receipt['n'], 0)
        self.assertIsNone(receipt['median_ms'])
        self.assertIsNone(receipt['retrieval_p95_ms'])
        self.assertEqual(Path(receipt['timings_file']).read_text(), '')

    def test_invalid_budgets_refuse_before_search(self):
        for budget in [0, -1, float('nan'), float('inf'), True]:
            with self.subTest(budget=budget):
                search = self.fake_searcher()
                code, receipt, _ = self.run_profiled(search, max_seconds=budget)
                self.assertEqual(code, 2)
                self.assertEqual(receipt['status'], 'REFUSED')
                self.assertIn('max-seconds', receipt['reason'])
                search.hybrid_search.assert_not_called()

    def test_deadline_restores_signal_handler_and_timer(self):
        previous_handler = signal.getsignal(signal.SIGALRM)
        self.assertEqual(signal.getitimer(signal.ITIMER_REAL), (0, 0))
        with self.assertRaises(check.BudgetExpired), check.time_budget(.01):
            time.sleep(1)
        self.assertEqual(signal.getsignal(signal.SIGALRM), previous_handler)
        self.assertEqual(signal.getitimer(signal.ITIMER_REAL), (0, 0))

    def test_alarm_during_journal_write_keeps_receipt_columns_consistent(self):
        self.assert_alarm_commit(lambda: signal.raise_signal(signal.SIGALRM))

    def test_alarm_from_existing_worker_during_journal_write_keeps_columns_consistent(self):
        requested, delivered, cancelled = threading.Event(), threading.Event(), threading.Event()
        def send_alarm():
            if requested.wait(2) and not cancelled.is_set():
                signal.raise_signal(signal.SIGALRM)
            delivered.set()
        worker = threading.Thread(target=send_alarm)
        worker.start()
        def trigger():
            requested.set()
            self.assertTrue(delivered.wait(2))
        try:
            self.assert_alarm_commit(trigger)
        finally:
            cancelled.set()
            requested.set()
            worker.join(timeout=2)
        self.assertFalse(worker.is_alive())

    def assert_alarm_commit(self, trigger):
        original_dumps = json.dumps
        def dump(value, **kwargs):
            encoded = original_dumps(value, **kwargs)
            if 'query_index' in value:
                trigger()
            return encoded
        with patch.object(check.json, 'dumps', side_effect=dump):
            code, receipt, _ = self.run_profiled()
        self.assertEqual(code, 2)
        self.assertEqual(receipt['status'], 'INCOMPLETE')
        self.assertEqual(receipt['n'], 1)
        for key in check.TIMING_FIELDS:
            self.assertEqual(len(receipt[key]), 1)
        self.assertEqual(len(Path(receipt['timings_file']).read_text().splitlines()), 1)

    def test_budget_on_final_query_still_cannot_pass(self):
        now = 0
        def before_search(query, index):
            nonlocal now
            if index:
                now = 2400
        with patch.object(check.time, 'monotonic', side_effect=lambda: now):
            code, receipt, _ = self.run_profiled(self.fake_searcher(before_search=before_search), n=1)
        self.assertEqual(code, 2)
        self.assertEqual(receipt['status'], 'INCOMPLETE')
        self.assertEqual(receipt['n'], 1)

    def test_empty_query_results_still_leave_a_diagnostic_line(self):
        code, receipt, _ = self.run_profiled(self.fake_searcher(results=[]), n=1)
        self.assertEqual(code, 2)
        self.assertEqual(receipt['status'], 'REFUSED')
        rows = [json.loads(line) for line in Path(receipt['timings_file']).read_text().splitlines()]
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]['result_count'], 0)

    def test_real_search_stage_boundaries_with_fake_models_and_client(self):
        # Load the actual search implementation with fake dependencies: no model
        # imports, inference, Qdrant connection or host probe is needed.
        name = 'knowledge_base._latency_test_search'
        spec = importlib.util.spec_from_file_location(name, check.ROOT / 'knowledge_base/search.py')
        search = importlib.util.module_from_spec(spec)
        config = ModuleType('knowledge_base.config')
        for key in ['COLLECTION_NAME', 'QDRANT_DIR', 'RERANKER_MODEL', 'RERANKER_DEVICE',
                    'RERANKER_MIN_RESULTS', 'RERANKER_SCORE_FLOOR']:
            setattr(config, key, 'fake')
        index = ModuleType('knowledge_base.index')
        now = 0
        def advance(seconds, value):
            nonlocal now
            now += seconds
            return value
        index.embed_texts = Mock(side_effect=lambda texts, **k: advance(.001, [[1] for _ in texts]))
        index.text_to_sparse_vector = Mock(side_effect=lambda *a: advance(
            .002, SimpleNamespace(indices=[1], values=[1])))
        qdrant = ModuleType('qdrant_client')
        qdrant.QdrantClient = type('FakeQdrantClient', (), {})
        qdrant.models = SimpleNamespace(Prefetch=Mock(), SparseVector=Mock(),
                                        FusionQuery=Mock(), Fusion=SimpleNamespace(DBSF='dbsf'))
        transformers = ModuleType('sentence_transformers')
        transformers.CrossEncoder = type('FakeCrossEncoder', (), {})
        modules = {name: search, 'knowledge_base.config': config, 'knowledge_base.index': index,
                   'qdrant_client': qdrant, 'sentence_transformers': transformers}
        with patch.dict('sys.modules', modules), \
                patch.object(bench.time, 'perf_counter', side_effect=lambda: now):
            spec.loader.exec_module(search)
            client = SimpleNamespace(query_points=Mock(side_effect=lambda **kw: advance(
                .003, SimpleNamespace(points=[SimpleNamespace(id=1, score=1, payload={})]))))
            search._rerank = Mock(side_effect=lambda q, rows, k: advance(.004, rows))
            search._deduplicate_parents = Mock(side_effect=lambda rows: advance(.005, ['hit']))
            samples = bench.measure_queries(['q'], client, hybrid_search=search.hybrid_search,
                                            embed_texts=index.embed_texts, search_module=search)
            # Full search is timed once; its embed is not measured a second time.
            for key, expected in [('totals_ms', 15), ('embeds_ms', 1),
                                  ('retrievals_ms', 5), ('reranks_ms', 4)]:
                self.assertAlmostEqual(samples[key][0], expected)
            self.assertEqual(index.embed_texts.call_count, 3)  # search warmup + embed warmup + query
            self.assertEqual(client.query_points.call_args.kwargs['limit'], 50)
            self.assertEqual(len(client.query_points.call_args.kwargs['prefetch']), 2)
            self.assertEqual(search._rerank.call_count, 2)
            with bench.profile_search_steps(search, client) as steps:
                search.hybrid_search('q', client, extra_queries=['alternate'])
            self.assertAlmostEqual(steps['embed_ms'], 1)
            self.assertAlmostEqual(steps['retrieval_ms'], 7)  # two sparse encodes + Qdrant
            self.assertAlmostEqual(steps['rerank_ms'], 4)
            self.assertEqual(len(client.query_points.call_args.kwargs['prefetch']), 4)
            client.query_points.side_effect = lambda **kw: SimpleNamespace(points=[])
            empty = bench.measure_queries(['q'], client, hybrid_search=search.hybrid_search,
                                          embed_texts=index.embed_texts, search_module=search)
            self.assertEqual(empty['reranks_ms'], [0])


if __name__ == '__main__':
    unittest.main()
