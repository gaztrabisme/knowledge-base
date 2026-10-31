"""Choice-10 gate. Only the coordinator runs main in a quiet Mac window.

Exit 0: median <= Gary's limit; 1: slower; 2: incomplete/refused/invalid run.
Tests inject timings and metadata; importing this module loads no ML libraries.
KB servers refuse by default; --allow-idle-kb-servers allows only those at or
below --python-rss-gb. Each health snapshot records that opt-in and allowed count.
"""
import argparse
import hashlib
import json
import math
import os
import platform
import signal
import statistics
import sys
import time
from contextlib import contextmanager
from datetime import datetime, timezone
from functools import partial
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from scripts.bench_latency import measure_queries
from scripts.fp.latency_health import DEFAULT_PYTHON_RSS_GB, Refusal, mac_health, require_quiet

def newest_limit_path(directory=None):
    directory = directory or ROOT / 'data/bench'
    return max(directory.glob('latency-limit-????-??-??.json'),
               default=directory / 'latency-limit-2026-10-21.json')


LIMIT_PATH = newest_limit_path()
RECEIPT_PATH = ROOT / 'data/bench/latency-receipt-P5L.json'
TIMING_FIELDS = {'totals_ms': 'total_ms', 'embeds_ms': 'embed_ms',
                 'retrievals_ms': 'retrieval_ms', 'reranks_ms': 'rerank_ms',
                 'result_counts': 'result_count'}


class BudgetExpired(BaseException):
    """Bypass library Exception handlers so a deadline cannot become a retry."""


@contextmanager
def time_budget(seconds, *, defer_expiry=lambda: False):
    """Mac/POSIX main-thread deadline, including setup and model warmup.

    The monotonic check also catches expiry between calls; SIGALRM interrupts
    an active query. Native code may defer Python signals until it returns.
    """
    started = time.monotonic()
    expired = False
    def check_budget(*_):
        if expired or time.monotonic() - started >= seconds:
            raise BudgetExpired()
    def on_alarm(*_):
        nonlocal expired
        expired = True
        if not defer_expiry():
            raise BudgetExpired()
    previous_handler = signal.signal(signal.SIGALRM, on_alarm)
    previous_timer = signal.setitimer(signal.ITIMER_REAL, seconds)
    try:
        yield check_budget
        check_budget()
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, previous_handler)
        delay, interval = previous_timer
        if delay:
            signal.setitimer(signal.ITIMER_REAL,
                             max(.000001, delay - (time.monotonic() - started)), interval)


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_workload(decision):
    plan = decision['measurement_plan']
    path = ROOT / 'data/golden/golden_queries_hard.jsonl'
    if plan['query_file'] != str(path.relative_to(ROOT)) or sha256(path) != plan['sha256']:
        raise Refusal('fixed golden hard query file changed; coordinator must review the workload')
    queries = [json.loads(line)['query'] for line in path.read_text().splitlines()]
    if len(queries) != plan['n'] or not queries or any(not isinstance(q, str) or not q.strip() for q in queries):
        raise Refusal('fixed golden hard query count or contents invalid')
    return queries


def validate_samples(samples, n):
    for key in TIMING_FIELDS.keys() - {'result_counts'}:
        values = samples[key]
        if len(values) != n or any(isinstance(x, bool) or not isinstance(x, (int, float))
                                   or not math.isfinite(x) or x < 0 for x in values):
            raise Refusal('timing source returned incomplete or invalid samples')
    counts = samples['result_counts']
    if len(counts) != n or any(isinstance(c, bool) or not isinstance(c, int) or c <= 0 for c in counts):
        raise Refusal('live search returned empty results; a fast empty search cannot pass')


def timing_summary(samples):
    summary = {'n': len(samples['totals_ms'])}
    for key, field in TIMING_FIELDS.items():
        if key == 'result_counts':
            continue
        values = sorted(samples[key])
        prefix = '' if field == 'total_ms' else field.removesuffix('_ms') + '_'
        summary[prefix + 'median_ms'] = statistics.median(values) if values else None
        summary[prefix + 'p95_ms'] = values[math.ceil(.95 * len(values)) - 1] if values else None
    return summary


def format_timings(summary):
    def value(x):
        return f'{x:.6f}' if x is not None else 'n/a'
    return ' '.join(f"{step} median={value(summary[prefix + 'median_ms'])} ms "
                    f"p95={value(summary[prefix + 'p95_ms'])} ms"
                    for step, prefix in [('total', ''), ('embed', 'embed_'),
                                         ('retrieval', 'retrieval_'), ('rerank', 'rerank_')])


def write_receipt(path, receipt):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(f'{path.name}.{os.getpid()}.tmp')
    temporary.write_text(json.dumps(receipt, indent=2, allow_nan=False) + '\n')
    temporary.replace(path)


def run_check(receipt_path, *, timing_source, health_source, metadata_source, max_seconds=2400):
    receipt_path = Path(receipt_path)
    timings_path = receipt_path.with_suffix('.timings.jsonl')
    receipt = {'schema_version': 1, 'started_at': datetime.now(timezone.utc).isoformat(),
               'host': platform.node(), 'status': 'REFUSED', 'warmed': False,
               'limit_file': str(LIMIT_PATH.relative_to(ROOT)),
               'timings_file': str(timings_path)}
    # Invalidate any earlier PASS before work begins. Even SIGKILL or a failed
    # final write must not leave a prior run looking like this run's acceptance.
    write_receipt(receipt_path, {**receipt, 'reason': 'measurement incomplete; no accepted timings'})
    recorded = {key: [] for key in TIMING_FIELDS}
    writing_sample = False
    code = 2
    try:
        if (isinstance(max_seconds, bool) or not isinstance(max_seconds, (int, float))
                or not math.isfinite(max_seconds) or max_seconds <= 0):
            raise Refusal('max-seconds must be finite and greater than zero')
        receipt['max_seconds'] = max_seconds
        with timings_path.open('w') as journal, \
                time_budget(max_seconds, defer_expiry=lambda: writing_sample) as check_budget:
            receipt['limit_sha256'] = sha256(LIMIT_PATH)
            receipt['instrument_sha256'] = sha256(ROOT / 'scripts/bench_latency.py')
            receipt['search_sha256'] = sha256(ROOT / 'knowledge_base/search.py')
            receipt['checker_sha256'] = sha256(Path(__file__))
            decision = json.loads(LIMIT_PATH.read_text())
            limit = decision['limit']['median_ms']
            if (decision['approved_by'] != 'Gary' or decision['choice'] != 10
                    or isinstance(limit, bool) or not isinstance(limit, (int, float))
                    or not math.isfinite(limit) or limit < 0):
                raise Refusal('choice-10 decision is invalid')
            receipt['limit_median_ms'] = limit
            receipt['query_set'] = decision['measurement_plan']
            queries = load_workload(decision)
            receipt['health_before'] = health_source()
            require_quiet(receipt['health_before'])
            metadata = metadata_source()
            if metadata['alias'] != 'developer_knowledge' or metadata['device'] != 'cpu':
                raise Refusal('gate requires the live developer_knowledge alias and explicit CPU')
            if not metadata['collection'] or not metadata['embedder_id']:
                raise Refusal('live collection or embedder identity missing')
            receipt.update(metadata)
            print(f"Inputs: alias={metadata['alias']} collection={metadata['collection']} "
                  f"embedder={metadata['embedder_id']} device={metadata['device']} n={len(queries)} "
                  f"warmed limit={limit} ms max-seconds={max_seconds} timings={timings_path}", flush=True)

            def on_sample(row):
                nonlocal writing_sample
                sample = {key: [row[field]] for key, field in TIMING_FIELDS.items()}
                i = len(recorded['totals_ms']) + 1
                if i > len(queries) or row['query_index'] != i or row['query'] != queries[i - 1]:
                    raise Refusal('timing source returned an unexpected query')
                # Defer the exception in Python: an OS thread mask would not
                # protect us if a model worker thread received SIGALRM instead.
                writing_sample = True
                try:
                    journal.write(json.dumps(row, allow_nan=False) + '\n')
                    journal.flush()  # a cut-off run retains every completed query
                    validate_samples(sample, 1)
                    for key in TIMING_FIELDS:
                        recorded[key].extend(sample[key])
                    receipt['warmed'] = True
                finally:
                    writing_sample = False
                check_budget()
                if i % 25 == 0:
                    print(f'Progress: n={i}/{len(queries)} {format_timings(timing_summary(recorded))}',
                          flush=True)

            samples = timing_source(queries, on_sample=on_sample, check_budget=check_budget)
            receipt['warmed'] = True
            check_budget()
            receipt['health_after'] = health_source()
            require_quiet(receipt['health_after'])
            if metadata_source() != metadata:
                raise Refusal('live alias or runtime identity changed during measurement')
            validate_samples(samples, len(queries))
            if any(samples[key] != recorded[key] for key in TIMING_FIELDS):
                raise Refusal('timing source samples do not match incremental records')
        receipt.update(samples)
        receipt.update(timing_summary(recorded))
        receipt['status'] = 'PASS' if receipt['median_ms'] <= limit else 'FAIL'
        code = 0 if receipt['status'] == 'PASS' else 1
        print(f"{receipt['status']}: n={receipt['n']} {format_timings(receipt)} "
              f"device={metadata['device']} collection={metadata['collection']} "
              f"embedder={metadata['embedder_id']}", flush=True)
    except BudgetExpired:
        receipt.update(recorded)
        receipt.update(timing_summary(recorded))
        receipt.update(status='INCOMPLETE', reason=f'{max_seconds:g} second budget reached')
        print(f"INCOMPLETE: {receipt['reason']} n={receipt['n']} {format_timings(receipt)}", flush=True)
    except Refusal as error:
        receipt['reason'] = str(error)
    except KeyboardInterrupt:
        receipt['reason'] = 'measurement interrupted; no accepted timings'
    except Exception as error:
        # Library errors may contain URLs or credentials: do not echo their text.
        receipt['reason'] = f'check unavailable ({type(error).__name__}); no accepted timing receipt'
    if code == 2 and receipt['status'] != 'INCOMPLETE':
        print(f"REFUSED: {receipt['reason']}", file=sys.stderr)
    receipt['finished_at'] = datetime.now(timezone.utc).isoformat()
    write_receipt(receipt_path, receipt)
    print(f'Receipt: {receipt_path}')
    return code


class LiveTimingSource:
    """Server-only read client: deliberately avoid get_client's embedded fallback."""
    def __init__(self, *, health_source=None):
        self.client = None
        self.health_source = health_source or mac_health

    def metadata(self):
        # Keep embedding on CPU; the reranker has its own device policy (P5Lf).
        os.environ['KB_DEVICE'] = 'cpu'
        os.environ['HF_HUB_OFFLINE'] = '1'
        os.environ['TRANSFORMERS_OFFLINE'] = '1'
        from knowledge_base.config import (COLLECTION_NAME, EMBEDDING_MODEL, EMBEDDING_DIM,
                                           RERANKER_DEVICE, RERANKER_MODEL)
        from qdrant_client import QdrantClient
        if COLLECTION_NAME != 'developer_knowledge':
            raise Refusal('KB_COLLECTION must resolve to live developer_knowledge, not a candidate')
        # Other registry entries use a loader that may auto-select MPS. Refuse
        # before constructing a model rather than trusting KB_DEVICE alone.
        if EMBEDDING_MODEL not in {'google/embeddinggemma-2', 'jinaai/jina-embeddings-v5-text-small-retrieval'}:
            raise Refusal('configured embedder loader does not guarantee explicit CPU; cannot benchmark safely')
        if RERANKER_DEVICE.split(':')[0] not in {'cpu', 'mps'}:
            raise Refusal('reranker must be configured for CPU or MPS')
        if RERANKER_MODEL != 'cross-encoder/ettin-reranker-150m-v1':
            raise Refusal('gate requires the approved Ettin reranker')
        url = os.environ.get('KB_QDRANT_URL', 'http://127.0.0.1:6333')
        parsed = urlsplit(url)
        if (parsed.scheme not in {'http', 'https'} or parsed.hostname not in {'localhost', '127.0.0.1', '::1'}
                or parsed.username or parsed.password or parsed.query or parsed.fragment):
            raise Refusal('KB_QDRANT_URL must be a local Mac Qdrant server without URL credentials')
        if self.client is None:
            self.client = QdrantClient(url=url, timeout=30)
        aliases = self.client.get_aliases().aliases
        targets = [a.collection_name for a in aliases if a.alias_name == COLLECTION_NAME]
        if len(targets) != 1:
            raise Refusal('developer_knowledge must be a live Qdrant alias with one target')
        info = self.client.get_collection(COLLECTION_NAME)
        if info.config.params.vectors.size != EMBEDDING_DIM or not info.points_count:
            raise Refusal('live alias has incompatible embedding dimensions or no points')
        return {'alias': COLLECTION_NAME, 'collection': targets[0],
                'embedder_id': EMBEDDING_MODEL, 'device': 'cpu', 'embedding_dim': EMBEDDING_DIM,
                'reranker_id': RERANKER_MODEL, 'reranker_device': RERANKER_DEVICE}

    def measure(self, queries, *, on_sample=None, check_budget=None):
        from knowledge_base.index import embed_texts, get_model
        import knowledge_base.search as search
        import torch
        warmup = {}

        def model_devices():
            devices = {'embedder': str(get_model().device), 'reranker': str(search.get_ranker().device)}
            if (devices['embedder'].split(':')[0] != 'cpu'
                    or devices['reranker'].split(':')[0] not in {'cpu', 'mps'}):
                raise Refusal('loaded embedder must be on CPU; reranker must be on CPU or MPS')
            return devices

        def check_warmup():
            warmup['model_devices'] = model_devices()
            warmup['health_after_warmup'] = self.health_source()
            require_quiet(warmup['health_after_warmup'])

        samples = measure_queries(queries, self.client, hybrid_search=search.hybrid_search,
                                  embed_texts=embed_texts, after_warmup=check_warmup,
                                  search_module=search, on_sample=on_sample, check_budget=check_budget)
        if model_devices() != warmup['model_devices']:
            raise Refusal('model devices changed during measurement; rerun after CPU fallback')
        return {**samples, **warmup, 'cpu_threads': torch.get_num_threads(),
                'python': platform.python_version()}

    def close(self):
        if self.client is not None:
            self.client.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--receipt', type=Path, default=RECEIPT_PATH)
    parser.add_argument('--max-seconds', type=float, default=2400,
                        help='wall-clock budget including setup/warmup (default: 2400); expiry exits 2')
    parser.add_argument('--python-rss-gb', type=float, default=DEFAULT_PYTHON_RSS_GB,
                        help='generic Python tenant RSS threshold in GiB (default: 4)')
    parser.add_argument('--allow-idle-kb-servers', action='store_true',
                        help='allow KB servers at or below --python-rss-gb; other tenants still refuse')
    args = parser.parse_args()
    health_source = partial(mac_health, python_rss_gb=args.python_rss_gb,
                            allow_idle_kb_servers=args.allow_idle_kb_servers)
    live = LiveTimingSource(health_source=health_source)
    try:
        return run_check(args.receipt, timing_source=live.measure,
                         health_source=health_source, metadata_source=live.metadata,
                         max_seconds=args.max_seconds)
    finally:
        live.close()


if __name__ == '__main__':
    sys.exit(main())
