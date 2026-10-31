"""P5Le offline contracts: fake models/search only, never use the Mac GPU."""
import contextlib
import io
import json
import signal
import tempfile
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock, patch

from scripts.fp import latency_options as options
from scripts.fp import check_latency as check


class OptionsTests(unittest.TestCase):
    def fake_searcher(self):
        now = [0.0]
        ranker = SimpleNamespace(device='cpu')
        def move(device):
            ranker.device = device
        ranker.to = Mock(side_effect=move)
        embedder = SimpleNamespace(device='cpu')
        search = SimpleNamespace(get_ranker=lambda: ranker)
        def advance(seconds, value):
            now[0] += seconds
            return value
        search.embed_texts = lambda *a, **k: advance(.001, [[1]])
        search.text_to_sparse_vector = lambda q: advance(.002, [1])
        points = [SimpleNamespace(child_id=f'c{i}', parent_id=f'p{i}') for i in range(50)]
        client = SimpleNamespace(query_points=lambda **kw: advance(.003, points[:kw['limit']]))
        def rerank(q, rows, k):
            # MPS is faster, and fewer candidates can change the chosen hits.
            return advance(len(rows) * (.0001 if ranker.device == 'mps' else .001),
                           list(reversed(rows))[:k])
        search._rerank = Mock(side_effect=rerank)
        def hybrid(q, client, top_k=10, candidates=50, rerank=True):
            search.embed_texts([q])
            search.text_to_sparse_vector(q)
            rows = client.query_points(limit=candidates if rerank else top_k)
            return search._rerank(q, rows, top_k) if rerank else rows[:top_k]
        search.hybrid_search = hybrid
        torch = SimpleNamespace(backends=SimpleNamespace(mps=SimpleNamespace(is_available=lambda: True)),
                                mps=SimpleNamespace(synchronize=Mock(), empty_cache=Mock()))
        return search, client, ranker, embedder, torch, now

    def measure(self, option, queries=('q1', 'q2'), *, on_sample=None, check_budget=lambda: None,
                health_source=None, fake=None):
        fake = fake or self.fake_searcher()
        search, client, ranker, embedder, torch, now = fake
        rows = []
        def record(row):
            rows.append(row)
            if on_sample:
                on_sample(row)
        with patch.object(options.bench.time, 'perf_counter', side_effect=lambda: now[0]):
            samples = options.measure_option(
                option, list(queries), client, search=search, embed_texts=search.embed_texts,
                get_embedder=lambda: embedder, torch=torch,
                health_source=health_source or (lambda: {'free_percent': 80, 'gpu_tenants': []}),
                on_sample=record, check_budget=check_budget)
        return samples, rows, fake

    def test_candidate_halving_is_read_from_source(self):
        self.assertEqual(options.current_candidates(), 50)
        self.assertEqual(options.candidate_counts(50), [50, 25, 12, 10])
        self.assertEqual(options.candidate_counts(80), [80, 40, 20, 10])

    def test_frozen_workload_and_expected_hits_are_aligned(self):
        queries, expected, provenance = options.load_inputs()
        self.assertEqual(len(queries), 438)
        self.assertEqual(len(expected), 438)
        self.assertTrue(all(expected))
        self.assertEqual(provenance['query_set']['sha256'], check.sha256(
            check.ROOT / 'data/golden/golden_queries_hard.jsonl'))

    def test_fewer_candidates_only_changes_rerank_input_and_restores_hooks(self):
        fake = self.fake_searcher()
        search, client, ranker, *_ = fake
        original = search._rerank
        samples, rows, _ = self.measure(options.Option('B-cpu-12', 'cpu', 12), fake=fake)
        self.assertEqual([len(call.args[1]) for call in original.call_args_list], [12, 12, 12])
        self.assertIs(search._rerank, original)
        self.assertEqual(rows[0]['chunk_ids'], [f'c{i}' for i in range(11, 1, -1)])
        for key, value in [('embeds_ms', 1), ('retrievals_ms', 5), ('reranks_ms', 12), ('totals_ms', 18)]:
            for actual in samples[key]:
                self.assertAlmostEqual(actual, value)

    def test_no_rerank_returns_fused_top_k_with_zero_rerank_time(self):
        samples, rows, fake = self.measure(options.Option('C-fused', 'cpu', None, False))
        fake[0]._rerank.assert_not_called()
        self.assertEqual(rows[0]['chunk_ids'], [f'c{i}' for i in range(10)])
        self.assertEqual(samples['reranks_ms'], [0, 0])

    def test_mps_synchronizes_and_restores_device_after_callback_failure(self):
        fake = self.fake_searcher()
        original = fake[0]._rerank
        def fail(row):
            raise RuntimeError('callback')
        with self.assertRaises(RuntimeError):
            self.measure(options.Option('A-mps-50', 'mps', 50), fake=fake, on_sample=fail)
        self.assertEqual(fake[2].device, 'cpu')
        self.assertIs(fake[0]._rerank, original)
        self.assertGreaterEqual(fake[4].mps.synchronize.call_count, 4)
        fake[4].mps.empty_cache.assert_called_once()

    def test_mps_budget_exception_restores_device_and_every_hook(self):
        fake = self.fake_searcher()
        search, client = fake[:2]
        names = ['_rerank', 'embed_texts', 'text_to_sparse_vector']
        original = {name: getattr(search, name) for name in names}
        query_points = client.query_points
        def expire(row):
            raise check.BudgetExpired()
        with self.assertRaises(check.BudgetExpired):
            self.measure(options.Option('A', 'mps', 50), fake=fake, on_sample=expire)
        self.assertEqual(fake[2].device, 'cpu')
        self.assertIs(client.query_points, query_points)
        for name in names:
            self.assertIs(getattr(search, name), original[name])

    def test_alarm_during_mps_cleanup_is_deferred_until_device_and_cache_release(self):
        fake = self.fake_searcher()
        ranker = fake[2]
        original_move = ranker.to.side_effect
        def move(device):
            if device == 'cpu':
                signal.raise_signal(signal.SIGALRM)
            original_move(device)
        ranker.to.side_effect = move
        with self.assertRaises(check.BudgetExpired):
            with check.time_budget(100, defer_expiry=lambda: options._restoring_device) as check_budget:
                self.measure(options.Option('A', 'mps', 50), fake=fake, check_budget=check_budget)
        self.assertEqual(ranker.device, 'cpu')
        fake[4].mps.empty_cache.assert_called_once()
        self.assertFalse(options._restoring_device)

    def test_sigint_during_mps_cleanup_finishes_release_then_propagates(self):
        fake = self.fake_searcher()
        ranker = fake[2]
        original_move = ranker.to.side_effect
        previous_interrupt = signal.getsignal(signal.SIGINT)
        def move(device):
            if device == 'cpu':
                signal.raise_signal(signal.SIGINT)
            original_move(device)
        ranker.to.side_effect = move
        with self.assertRaises(KeyboardInterrupt):
            self.measure(options.Option('A', 'mps', 50), fake=fake)
        self.assertEqual(ranker.device, 'cpu')
        fake[4].mps.empty_cache.assert_called_once()
        self.assertFalse(options._restoring_device)
        self.assertIs(signal.getsignal(signal.SIGINT), previous_interrupt)

    def test_mps_refuses_tenant_before_transfer_or_search(self):
        for kind in ['omlx', 'training/image model']:
            with self.subTest(kind=kind):
                fake = self.fake_searcher()
                with self.assertRaises(check.Refusal):
                    self.measure(options.Option('A', 'mps', 50), fake=fake, health_source=lambda: {
                        'free_percent': 80, 'gpu_tenants': [{'pid': 9, 'kind': kind}]})
                fake[2].to.assert_not_called()
                fake[0]._rerank.assert_not_called()

    def test_mps_unavailable_and_cpu_fallback_are_refused(self):
        fake = self.fake_searcher()
        fake[4].backends.mps.is_available = lambda: False
        with self.assertRaises(check.Refusal):
            self.measure(options.Option('A', 'mps', 50), fake=fake)
        with patch.dict('os.environ', {'PYTORCH_ENABLE_MPS_FALLBACK': '1'}):
            with self.assertRaises(check.Refusal):
                self.measure(options.Option('A', 'mps', 50))

    def test_rank_metrics_distinguish_reversal_and_disjoint_results(self):
        baseline = {'chunk_ids': ['a', 'b', 'c'], 'parent_ids': ['p1', 'p2', 'p3']}
        reversed_row = {'chunk_ids': ['c', 'b', 'a'], 'parent_ids': ['p3', 'p2', 'p1']}
        metric = options.quality_summary([reversed_row], [baseline], [{'p1'}])
        self.assertEqual(metric['overlap_at_5'], 1)
        self.assertEqual(metric['spearman_at_10'], -1)
        self.assertEqual(metric['hit_rate_at_10'], 1)
        disjoint = {'chunk_ids': ['x'], 'parent_ids': ['px']}
        metric = options.quality_summary([disjoint], [baseline], [{'p1'}])
        self.assertEqual(metric['overlap_at_10'], 0)
        self.assertIsNone(metric['spearman_at_10'])
        self.assertEqual(metric['rank_correlation_n'], 0)
        self.assertEqual(metric['hit_rate_at_10'], 0)

    def test_quality_reports_label_and_correlation_denominators(self):
        row = {'chunk_ids': ['a'], 'parent_ids': ['p']}
        metric = options.quality_summary([row, row], [row, row], [{'p'}, set()])
        self.assertEqual(metric['expected_hit_n'], 1)
        self.assertEqual(metric['paired_n'], 2)
        self.assertEqual(metric['hit_rate_at_5'], 1)

    def test_hit_rate_uses_parent_labels_and_respects_top_k(self):
        row = {'chunk_ids': [f'c{i}' for i in range(10)],
               'parent_ids': [f'p{i}' for i in range(10)]}
        metric = options.quality_summary([row], [row], [{'p8'}])
        self.assertEqual(metric['hit_rate_at_5'], 0)
        self.assertEqual(metric['hit_rate_at_10'], 1)
        self.assertEqual(metric['spearman_at_10'], 1)

    def run_fake(self, *, budget=100, failure=None, mps_fast=True, health=None, mutate=None,
                 metadata_source=None):
        queries = ['q1', 'q2', 'q3']
        metadata = {'alias': 'developer_knowledge', 'collection': 'v11', 'device': 'cpu',
                    'embedder_id': 'fake'}
        measured = []
        def measure(option, queries, *, on_sample, check_budget):
            measured.append(option.name)
            samples = {key: [] for key in check.TIMING_FIELDS}
            for i, query in enumerate(queries, 1):
                if failure:
                    failure(option, i)
                total = (option.candidates or 1) * (0.1 if mps_fast else 2) if option.device == 'mps' else (option.candidates or 1)
                row = dict(query_index=i, query=query, total_ms=total, embed_ms=0.1,
                           retrieval_ms=0.1, rerank_ms=0 if not option.rerank else total - 0.2,
                           result_count=2, chunk_ids=['a', 'b'], parent_ids=['pa', 'pb'])
                if mutate:
                    mutate(option, row)
                for key, field in check.TIMING_FIELDS.items():
                    samples[key].append(row[field])
                on_sample(row)
            return samples
        with tempfile.TemporaryDirectory() as directory, contextlib.redirect_stdout(io.StringIO()), \
                contextlib.redirect_stderr(io.StringIO()):
            path = Path(directory) / 'options.json'
            code = options.run_options(path, timing_source=measure, metadata_source=metadata_source or (lambda: metadata),
                                       health_source=health or (lambda: {'free_percent': 80, 'gpu_tenants': []}),
                                       max_seconds=budget, input_source=lambda: (
                                           queries, [{'pa'}] * 3, {'fixture': True}), candidates_source=lambda: 50)
            receipt = json.loads(path.read_text())
            markdown = path.with_suffix('.md').read_text()
        return code, receipt, measured, markdown

    def test_options_share_reference_and_d_uses_fastest_complete_b_when_a_helps(self):
        code, receipt, measured, markdown = self.run_fake()
        self.assertEqual(code, 0)
        self.assertEqual(receipt['status'], 'COMPLETE')
        self.assertEqual(measured, ['B-cpu-50', 'A-mps-50', 'B-cpu-25', 'B-cpu-12',
                                    'B-cpu-10', 'C-fused', 'D-mps-10'])
        self.assertEqual(receipt['d_selection']['cpu_option'], 'B-cpu-10')
        self.assertEqual(len(receipt['options'][0]['samples']), 3)
        self.assertIn('Overlap@5', markdown)
        self.assertIn('D-mps-10', markdown)

    def test_d_skipped_if_a_does_not_help(self):
        code, receipt, measured, _ = self.run_fake(mps_fast=False)
        self.assertEqual(code, 0)
        self.assertFalse(any(name.startswith('D-') for name in measured))
        self.assertEqual(receipt['options'][-1]['status'], 'SKIPPED')

    def test_budget_keeps_completed_queries_and_marks_partial(self):
        def failure(option, i):
            if option.name.startswith('A') and i == 2:
                raise check.BudgetExpired()
        code, receipt, measured, markdown = self.run_fake(failure=failure)
        self.assertEqual(code, 2)
        self.assertEqual(receipt['status'], 'INCOMPLETE')
        self.assertEqual(receipt['options'][1]['timings']['n'], 1)
        self.assertEqual(receipt['options'][1]['quality']['paired_n'], 1)
        self.assertEqual(measured, ['B-cpu-50', 'A-mps-50'])
        self.assertIn('INCOMPLETE', markdown)

    def test_real_deadline_retains_completed_baseline_prefix(self):
        def slow(option, i):
            if i == 2:
                time.sleep(.1)
        code, receipt, measured, _ = self.run_fake(budget=.05, failure=slow)
        self.assertEqual(code, 2)
        self.assertEqual(receipt['status'], 'INCOMPLETE')
        self.assertEqual(receipt['options'][0]['timings']['n'], 1)
        self.assertEqual(len(receipt['options'][0]['samples']), 1)
        self.assertEqual(measured, ['B-cpu-50'])

    def test_runtime_identity_drift_refuses_before_next_option(self):
        original = {'alias': 'developer_knowledge', 'collection': 'v11', 'device': 'cpu',
                    'embedder_id': 'fake'}
        metadata = Mock(side_effect=[original, original, {**original, 'collection': 'v12'}])
        code, receipt, measured, _ = self.run_fake(metadata_source=metadata)
        self.assertEqual(code, 2)
        self.assertEqual(receipt['status'], 'REFUSED')
        self.assertEqual(measured, ['B-cpu-50'])

    def test_guard_excludes_only_its_own_pid(self):
        with patch.object(options, 'mac_health', return_value={
            'free_percent': 80, 'gpu_tenants': [
                {'pid': 42, 'kind': 'Python worker'}, {'pid': 99, 'kind': 'omlx'}]}), \
                patch.object(options.os, 'getpid', return_value=42):
            health = options.options_health()
        self.assertEqual(health['gpu_tenants'], [{'pid': 99, 'kind': 'omlx'}])

    def test_invalid_samples_or_identity_and_busy_host_refuse(self):
        for mutation in [lambda o, r: r.update(chunk_ids=['', 'b']),
                         lambda o, r: r.update(total_ms=float('nan')),
                         lambda o, r: r.update(query='wrong'),
                         lambda o, r: r.update(result_count=0)]:
            with self.subTest(mutation=mutation):
                code, receipt, *_ = self.run_fake(mutate=mutation)
                self.assertEqual(code, 2)
                self.assertEqual(receipt['status'], 'REFUSED')
        code, receipt, measured, _ = self.run_fake(health=lambda: {
            'free_percent': 80, 'gpu_tenants': [{'pid': 9, 'kind': 'omlx'}]})
        self.assertEqual(code, 2)
        self.assertEqual(measured, [])

    def test_invalid_budget_never_runs_search(self):
        for budget in [0, -1, float('nan'), True]:
            with self.subTest(budget=budget):
                code, receipt, measured, _ = self.run_fake(budget=budget)
                self.assertEqual(code, 2)
                self.assertEqual(measured, [])

    def test_prior_complete_table_is_invalidated_even_if_process_exits(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'options.json'
            path.write_text('{"status": "COMPLETE"}')
            path.with_suffix('.md').write_text('P5Le: COMPLETE')
            with self.assertRaises(SystemExit):
                options.run_options(path, timing_source=Mock(), metadata_source=Mock(),
                                    health_source=Mock(), input_source=Mock(side_effect=SystemExit))
            self.assertEqual(json.loads(path.read_text())['status'], 'INCOMPLETE')
            self.assertIn('INCOMPLETE', path.with_suffix('.md').read_text())


if __name__ == '__main__':
    unittest.main()
