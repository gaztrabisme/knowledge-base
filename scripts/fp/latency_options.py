"""P5Le speed/quality experiment. Coordinator only, in a booked quiet Mac slot.

No production changes: candidate truncation, device moves and timing hooks exist
only in this process. Importing or --help loads no ML libraries. Exit 0 means the
experiment completed, NOT that any option met the 150 ms limit or a quality gate.
Exit 2 means refused, interrupted or budget-limited; completed samples survive.
"""
import argparse
import ast
import json
import math
import os
import platform
import signal
import statistics
import sys
from contextlib import contextmanager
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from functools import partial
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from scripts import bench_latency as bench
from scripts.fp import check_latency as check
from scripts.fp.latency_health import DEFAULT_PYTHON_RSS_GB, Refusal, mac_health, require_quiet

REFERENCE_PATH = ROOT / 'data/bench/gate-v10/per-query/v10-hard.jsonl'
# This tracked archive has expected parent IDs, not current live chunk rankings.
REFERENCE_SHA256 = '5952e68cc4879c634fa0ef4e1c6d975274999c66ed730697aa386bf43f7244dd'
DEFAULT_RECEIPT = ROOT / 'data/bench/latency-options-P5Le.json'
# A run is serial. Its SIGALRM handler must let device cleanup finish before
# raising at the next check_budget(), just as it lets a checkpoint finish.
_restoring_device = False


@dataclass(frozen=True)
class Option:
    name: str
    device: str
    candidates: int | None
    rerank: bool = True


def current_candidates():
    """Read the live function default without importing torch or model loaders."""
    tree = ast.parse((ROOT / 'knowledge_base/search.py').read_text())
    function = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == 'hybrid_search')
    defaults = dict(zip([arg.arg for arg in function.args.args][-len(function.args.defaults):],
                        function.args.defaults))
    value = ast.literal_eval(defaults['candidates'])
    candidate_counts(value)  # fail closed if the production contract has changed
    return value


def candidate_counts(current):
    if type(current) is not int or current < 10:
        raise Refusal('live candidate default must be an integer >= 10')
    counts = [current]
    while counts[-1] > 10:
        counts.append(max(10, counts[-1] // 2))
    return counts


def load_inputs():
    decision = json.loads(check.LIMIT_PATH.read_text())
    queries = check.load_workload(decision)
    if check.sha256(REFERENCE_PATH) != REFERENCE_SHA256:
        raise Refusal('frozen expected-hit reference changed; coordinator must review it')
    rows = [json.loads(line) for line in REFERENCE_PATH.read_text().splitlines()]
    if [row['query'] for row in rows] != queries:
        raise Refusal('frozen expected-hit queries do not match the row-10 workload in order')
    expected = []
    for row in rows:
        ids = row.get('positive_parent_ids', [])
        if not isinstance(ids, list) or any(not isinstance(x, str) or not x for x in ids):
            raise Refusal('invalid expected parent IDs in frozen query reference')
        expected.append(set(ids))
    return queries, expected, {
        'query_set': decision['measurement_plan'], 'limit_sha256': check.sha256(check.LIMIT_PATH),
        'expected_hits_file': str(REFERENCE_PATH.relative_to(ROOT)),
        'expected_hits_sha256': REFERENCE_SHA256, 'expected_hits_level': 'parent_id',
        'expected_hit_queries': sum(bool(ids) for ids in expected),
    }


def quality_summary(rows, reference, expected):
    """Reference-normalized overlap; Spearman on common chunks' induced ranks.

    Adaptive cutoff/deduplication can return fewer than k. Overlap's denominator
    is min(k, reference length), so the reference scores 1. Correlation excludes
    queries with <2 shared chunks; its denominator and mean shared count are shown.
    Hit@k is the fraction of labeled queries with any expected parent in top k.
    """
    overlaps = {5: [], 10: []}
    correlations, shared, hits = [], [], {5: [], 10: []}
    for row, baseline, positives in zip(rows, reference, expected):
        ids, ref_ids = row['chunk_ids'], baseline['chunk_ids']
        for k in overlaps:
            overlaps[k].append(len(set(ids[:k]) & set(ref_ids[:k])) / min(k, len(ref_ids)))
            if positives:
                hits[k].append(int(bool(set(row['parent_ids'][:k]) & positives)))
        common = set(ids[:10]) & set(ref_ids[:10])
        shared.append(len(common))
        if len(common) >= 2:
            left = [cid for cid in ref_ids[:10] if cid in common]
            right = {cid: i for i, cid in enumerate(cid for cid in ids[:10] if cid in common)}
            n = len(common)
            correlations.append(1 - 6 * sum((i - right[cid]) ** 2 for i, cid in enumerate(left))
                                / (n * (n ** 2 - 1)))
    def mean(values):
        return statistics.mean(values) if values else None
    return {'paired_n': len(shared), 'overlap_at_5': mean(overlaps[5]),
            'overlap_at_10': mean(overlaps[10]), 'spearman_at_10': mean(correlations),
            'rank_correlation_n': len(correlations), 'mean_shared_at_10': mean(shared),
            'expected_hit_n': len(hits[10]), 'hit_rate_at_5': mean(hits[5]),
            'hit_rate_at_10': mean(hits[10])}


@contextmanager
def apply_option(search, option, *, torch, health_source):
    """Keep retrieval depth unchanged for B; synchronize MPS inside rerank timing."""
    global _restoring_device
    original = search._rerank
    ranker = None
    try:
        if option.rerank:
            if option.device == 'mps':
                require_quiet(health_source())  # BEFORE acquiring any Metal resources
                if os.environ.get('PYTORCH_ENABLE_MPS_FALLBACK', '0') != '0':
                    raise Refusal('disable PYTORCH_ENABLE_MPS_FALLBACK for a genuine MPS measurement')
                if not torch.backends.mps.is_available():
                    raise Refusal('torch MPS is unavailable on this runtime')
            ranker = search.get_ranker()  # KB_DEVICE=cpu; embedder stays on CPU
            if str(ranker.device).split(':')[0] != 'cpu':
                raise Refusal('reranker must start on CPU')
            if option.device == 'mps':
                ranker.to('mps')
            if str(ranker.device).split(':')[0] != option.device:
                raise Refusal('reranker did not move to the requested device')

            def rerank(query, results, top_k):
                if option.device == 'mps':
                    torch.mps.synchronize()
                try:
                    return original(query, results[:option.candidates], top_k)
                finally:
                    if option.device == 'mps':
                        torch.mps.synchronize()
            search._rerank = rerank
        yield
    finally:
        _restoring_device = True
        interrupted = None
        previous_interrupt = signal.getsignal(signal.SIGINT)
        def defer_interrupt(signum, frame):
            nonlocal interrupted
            if previous_interrupt != signal.SIG_IGN:
                interrupted = (signum, frame)
        signal.signal(signal.SIGINT, defer_interrupt)
        try:
            search._rerank = original
            if ranker is not None and option.device == 'mps':
                # Also runs on budget/keyboard/library exceptions, before the next option.
                ranker.to('cpu')
                torch.mps.empty_cache()
        finally:
            try:
                signal.signal(signal.SIGINT, previous_interrupt)
            finally:
                _restoring_device = False
            if interrupted is not None:
                if callable(previous_interrupt):
                    previous_interrupt(*interrupted)
                else:
                    raise KeyboardInterrupt()


def measure_option(option, queries, client, *, search, embed_texts, get_embedder,
                   torch, health_source, on_sample, check_budget):
    latest = []
    warmup = {}

    def hybrid(query, client, **kwargs):
        nonlocal latest
        kwargs['rerank'] = option.rerank
        latest = search.hybrid_search(query, client, **kwargs)
        return latest

    def after_warmup():
        devices = {'embedder': str(get_embedder().device),
                   'reranker': str(search.get_ranker().device) if option.rerank else 'unused'}
        if devices['embedder'].split(':')[0] != 'cpu':
            raise Refusal('embedder must stay on CPU for all options')
        if option.rerank and devices['reranker'].split(':')[0] != option.device:
            raise Refusal('reranker device changed during warmup')
        warmup['model_devices'] = devices
        warmup['health_after_warmup'] = health_source()
        require_quiet(warmup['health_after_warmup'])
        check_budget()

    def sample(row):
        # ID extraction happens after measure_queries has stopped its total clock.
        on_sample({**row, 'chunk_ids': [result.child_id for result in latest],
                   'parent_ids': [result.parent_id for result in latest]})

    with apply_option(search, option, torch=torch, health_source=health_source):
        samples = bench.measure_queries(
            queries, client, hybrid_search=hybrid, embed_texts=embed_texts,
            after_warmup=after_warmup, search_module=search,
            on_sample=sample, check_budget=check_budget)
    return {**samples, **warmup}


class LiveOptionsSource(check.LiveTimingSource):
    def metadata(self):
        metadata = super().metadata()
        from knowledge_base.config import RERANKER_MODEL, RERANKER_MIN_RESULTS, RERANKER_SCORE_FLOOR
        return {**metadata, 'reranker_id': RERANKER_MODEL,
                'rerank_input': os.environ.get('KB_RERANK_INPUT', 'descriptive-heading'),
                'reranker_min_results': RERANKER_MIN_RESULTS,
                'reranker_score_floor': RERANKER_SCORE_FLOOR}

    def measure(self, option, queries, *, on_sample, check_budget):
        from knowledge_base.index import embed_texts, get_model
        import knowledge_base.search as search
        import torch
        result = measure_option(option, queries, self.client, search=search,
                                embed_texts=embed_texts, get_embedder=get_model, torch=torch,
                                health_source=self.health_source, on_sample=on_sample,
                                check_budget=check_budget)
        return {**result, 'cpu_threads': torch.get_num_threads(), 'python': platform.python_version()}


def options_health(*, python_rss_gb=DEFAULT_PYTHON_RSS_GB):
    health = mac_health(python_rss_gb=python_rss_gb)
    # latency_health exempts check_latency.py, but this instrument has a different
    # launch identity. Exclude ONLY this process, never another Python worker.
    return {**health, 'gpu_tenants': [t for t in health['gpu_tenants'] if t['pid'] != os.getpid()]}


def sample_arrays(rows):
    return {key: [row[field] for row in rows] for key, field in check.TIMING_FIELDS.items()}


def markdown_table(receipt):
    lines = [f"P5Le: {receipt['status']}. Times are median / p95 in ms; partial rows are labeled.", '',
             '| Option (status; n) | Total | Embed | Retrieval | Rerank | Overlap@5 | Overlap@10 | Spearman@10 (n) | Hit@5 / @10 (n) |',
             '|---|---:|---:|---:|---:|---:|---:|---:|---:|']
    def number(value):
        return 'n/a' if value is None else f'{value:.3f}'
    for option in receipt['options']:
        timings, quality = option['timings'], option['quality']
        cells = [f"{option['name']} ({option['status']}; {timings['n']})"]
        for prefix in ['', 'embed_', 'retrieval_', 'rerank_']:
            cells.append(' / '.join(number(timings[prefix + suffix]) for suffix in ['median_ms', 'p95_ms']))
        cells += [number(quality['overlap_at_5']), number(quality['overlap_at_10']),
                  f"{number(quality['spearman_at_10'])} ({quality['rank_correlation_n']})",
                  f"{number(quality['hit_rate_at_5'])} / {number(quality['hit_rate_at_10'])} ({quality['expected_hit_n']})"]
        lines.append('| ' + ' | '.join(cells) + ' |')
    lines += ['', 'Overlap uses min(k, CPU reference length); Spearman uses shared chunks only.',
              'Hit rates use frozen expected parent IDs; all quality values are macro means over recorded queries.',
              'COMPLETE describes measurement coverage, not speed/quality acceptance. See the JSON for reasons and raw samples.']
    return '\n'.join(lines) + '\n'


def run_options(receipt_path, *, timing_source, metadata_source, health_source,
                max_seconds=5400, input_source=load_inputs, candidates_source=current_candidates):
    receipt_path = Path(receipt_path)
    if receipt_path.suffix != '.json':
        raise ValueError('receipt path must end in .json (the table uses the .md sibling)')
    markdown_path = receipt_path.with_suffix('.md')
    receipt = {'schema_version': 1, 'started_at': datetime.now(timezone.utc).isoformat(),
               'host': platform.node(), 'status': 'INCOMPLETE', 'options': [],
               'reason': 'experiment started; no complete result yet',
               'order_reference': 'first B option: full production CPU rerank, top_k=10',
               'retrieval_policy': 'production candidate depth for A/B/D; C uses rerank=False, top_k=10',
               'quality_definitions': quality_summary.__doc__}
    writing = False
    expected = []

    def save():
        nonlocal writing
        writing = True
        try:
            reference = receipt['options'][0]['samples'] if receipt['options'] else []
            for result in receipt['options']:
                result['timings'] = check.timing_summary(sample_arrays(result['samples']))
                result['quality'] = quality_summary(result['samples'], reference, expected)
            check.write_receipt(receipt_path, receipt)
        finally:
            writing = False

    # Invalidate the old table first: a crash while replacing JSON must not leave
    # a previous COMPLETE table presented as this run's outcome.
    markdown_path.parent.mkdir(parents=True, exist_ok=True)
    markdown_path.write_text(markdown_table(receipt))
    save()
    code = 2
    active = None
    try:
        if (isinstance(max_seconds, bool) or not isinstance(max_seconds, (float, int))
                or not math.isfinite(max_seconds) or max_seconds <= 0):
            raise Refusal('max-seconds must be finite and greater than zero')
        receipt['max_seconds'] = max_seconds
        with check.time_budget(max_seconds, defer_expiry=lambda: writing or _restoring_device) as check_budget:
            queries, expected, provenance = input_source()
            receipt.update(provenance)
            receipt['search_sha256'] = check.sha256(ROOT / 'knowledge_base/search.py')
            receipt['instrument_sha256'] = check.sha256(ROOT / 'scripts/bench_latency.py')
            receipt['checker_sha256'] = check.sha256(Path(__file__))
            counts = candidate_counts(candidates_source())
            receipt['candidate_counts'] = counts
            receipt['health_before'] = health_source()
            require_quiet(receipt['health_before'])
            metadata = metadata_source()  # local server only; no embedded fallback
            if (metadata.get('alias') != 'developer_knowledge' or metadata.get('device') != 'cpu'
                    or not metadata.get('collection') or not metadata.get('embedder_id')):
                raise Refusal('requires live developer_knowledge metadata and explicit CPU embedder')
            receipt['runtime'] = metadata
            full = counts[0]
            plan = [Option(f'B-cpu-{full}', 'cpu', full), Option(f'A-mps-{full}', 'mps', full)]
            plan += [Option(f'B-cpu-{n}', 'cpu', n) for n in counts[1:]]
            plan.append(Option('C-fused', 'cpu', None, False))
            # D is appended only once A and every B have completed.
            for option in plan:
                check_budget()
                active = {**asdict(option), 'status': 'INCOMPLETE', 'samples': []}
                receipt['options'].append(active)
                save()
                active['health_before'] = health_source()
                require_quiet(active['health_before'])
                if metadata_source() != metadata:
                    raise Refusal('live alias or runtime identity changed before option')
                print(f"Option {option.name}: n={len(queries)} (serial, warmed)", flush=True)

                def on_sample(row):
                    nonlocal writing
                    i = len(active['samples'])
                    if i >= len(queries) or row['query_index'] != i + 1 or row['query'] != queries[i]:
                        raise Refusal('unexpected query in timing source')
                    check.validate_samples(sample_arrays([row]), 1)
                    for field in ['chunk_ids', 'parent_ids']:
                        ids = row[field]
                        if (not isinstance(ids, list) or len(ids) != row['result_count']
                                or any(not isinstance(cid, str) or not cid for cid in ids)
                                or len(set(ids)) != len(ids)):
                            raise Refusal('missing, duplicate or invalid returned chunk/parent IDs')
                    # SIGALRM cannot split the in-memory append from its checkpoint.
                    writing = True
                    try:
                        active['samples'].append(row)
                        save()
                    finally:
                        writing = False
                    check_budget()
                    if (i + 1) % 25 == 0:
                        require_quiet(health_source())
                        print(f"{option.name}: {i + 1}/{len(queries)}", flush=True)

                samples = timing_source(option, queries, on_sample=on_sample, check_budget=check_budget)
                check_budget()
                check.validate_samples(samples, len(queries))
                if any(samples[key] != values for key, values in sample_arrays(active['samples']).items()):
                    raise Refusal('timing source disagrees with recorded samples')
                active['runtime'] = {k: v for k, v in samples.items() if k not in check.TIMING_FIELDS}
                active['health_after'] = health_source()
                require_quiet(active['health_after'])
                if metadata_source() != metadata:
                    raise Refusal('live alias or runtime identity changed during option')
                active['status'] = 'COMPLETE'
                save()
                if option.name == 'C-fused':
                    baseline, a = receipt['options'][:2]
                    if a['timings']['median_ms'] < baseline['timings']['median_ms']:
                        best = min((row for row in receipt['options'] if row['name'].startswith('B-')),
                                   key=lambda row: row['timings']['median_ms'])
                        receipt['d_selection'] = {'cpu_option': best['name'],
                            'rule': 'lowest complete B total median; no quality-loss threshold is asserted'}
                        plan.append(Option(f"D-mps-{best['candidates']}", 'mps', best['candidates']))
                    else:
                        receipt['options'].append({**asdict(Option('D-mps-best', 'mps', None)),
                            'status': 'SKIPPED', 'samples': [], 'reason': 'A did not reduce the CPU reference median'})
            check_budget()
        receipt['status'] = 'COMPLETE'
        receipt.pop('reason', None)
        code = 0
    except check.BudgetExpired:
        receipt.update(status='INCOMPLETE', reason=f'{max_seconds:g} second budget reached')
    except Refusal as error:
        receipt.update(status='REFUSED', reason=str(error))
        if active is not None:
            active['status'] = 'REFUSED'
            active['reason'] = str(error)
    except KeyboardInterrupt:
        receipt.update(status='INCOMPLETE', reason='experiment interrupted')
    except Exception as error:
        # Do not echo library errors: they may contain URL credentials or tokens.
        receipt.update(status='REFUSED', reason=f'experiment unavailable ({type(error).__name__})')
        if active is not None:
            active['status'] = 'REFUSED'
    receipt['finished_at'] = datetime.now(timezone.utc).isoformat()
    save()
    markdown = markdown_table(receipt)
    markdown_path.write_text(markdown)
    print(markdown, end='')
    print(f'Receipt: {receipt_path}')
    return code


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--receipt', type=Path, default=DEFAULT_RECEIPT)
    parser.add_argument('--max-seconds', type=float, default=5400,
                        help='whole-run wall budget including setup, warmup and all options (default: 5400)')
    parser.add_argument('--python-rss-gb', type=float, default=DEFAULT_PYTHON_RSS_GB)
    args = parser.parse_args()
    health_source = partial(options_health, python_rss_gb=args.python_rss_gb)
    live = LiveOptionsSource(health_source=health_source)
    try:
        return run_options(args.receipt, timing_source=live.measure, metadata_source=live.metadata,
                           health_source=health_source, max_seconds=args.max_seconds)
    finally:
        live.close()


if __name__ == '__main__':
    sys.exit(main())
