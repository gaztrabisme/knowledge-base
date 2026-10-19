"""Choice-10 gate. Only the coordinator runs main in a quiet Mac window.

Exit 0: median <= Gary's limit; 1: slower; 2: refused/invalid run.
Tests inject timings and metadata; importing this module loads no ML libraries.
"""
import argparse
import hashlib
import json
import math
import os
import platform
import statistics
import sys
from datetime import datetime, timezone
from functools import partial
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from scripts.bench_latency import measure_queries
from scripts.fp.latency_health import DEFAULT_PYTHON_RSS_GB, Refusal, mac_health, require_quiet

LIMIT_PATH = ROOT / 'data/bench/latency-limit-2026-10-16.json'
RECEIPT_PATH = ROOT / 'data/bench/latency-receipt-P5L.json'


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
    for key in ('totals_ms', 'embeds_ms'):
        values = samples[key]
        if len(values) != n or any(isinstance(x, bool) or not isinstance(x, (int, float))
                                   or not math.isfinite(x) or x < 0 for x in values):
            raise Refusal('timing source returned incomplete or invalid samples')
    counts = samples['result_counts']
    if len(counts) != n or any(not isinstance(c, int) or c <= 0 for c in counts):
        raise Refusal('live search returned empty results; a fast empty search cannot pass')


def write_receipt(path, receipt):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(f'{path.name}.{os.getpid()}.tmp')
    temporary.write_text(json.dumps(receipt, indent=2, allow_nan=False) + '\n')
    temporary.replace(path)


def run_check(receipt_path, *, timing_source, health_source, metadata_source):
    receipt = {'schema_version': 1, 'started_at': datetime.now(timezone.utc).isoformat(),
               'host': platform.node(), 'status': 'REFUSED', 'warmed': False,
               'limit_file': str(LIMIT_PATH.relative_to(ROOT))}
    # Invalidate any earlier PASS before work begins. Even SIGKILL or a failed
    # final write must not leave a prior run looking like this run's acceptance.
    write_receipt(receipt_path, {**receipt, 'reason': 'measurement incomplete; no accepted timings'})
    code = 2
    try:
        receipt['limit_sha256'] = sha256(LIMIT_PATH)
        receipt['instrument_sha256'] = sha256(ROOT / 'scripts/bench_latency.py')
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
              f"warmed limit={limit} ms", flush=True)
        samples = timing_source(queries)
        receipt['warmed'] = True
        receipt['health_after'] = health_source()
        require_quiet(receipt['health_after'])
        if metadata_source() != metadata:
            raise Refusal('live alias or runtime identity changed during measurement')
        validate_samples(samples, len(queries))
        totals = sorted(samples['totals_ms'])
        median = statistics.median(totals)
        receipt.update(samples)
        receipt.update(median_ms=median, p95_ms=totals[math.ceil(.95 * len(totals)) - 1],
                       n=len(totals), embed_median_ms=statistics.median(samples['embeds_ms']),
                       status='PASS' if median <= limit else 'FAIL')
        code = 0 if receipt['status'] == 'PASS' else 1
        print(f"{receipt['status']}: median={median:.6f} ms p95={receipt['p95_ms']:.6f} ms "
              f"n={len(totals)} device={metadata['device']} collection={metadata['collection']} "
              f"embedder={metadata['embedder_id']}")
    except Refusal as error:
        receipt['reason'] = str(error)
    except KeyboardInterrupt:
        receipt['reason'] = 'measurement interrupted; no accepted timings'
    except Exception as error:
        # Library errors may contain URLs or credentials: do not echo their text.
        receipt['reason'] = f'check unavailable ({type(error).__name__}); no accepted timing receipt'
    if code == 2:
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
        # Both embedder and reranker read KB_DEVICE from the environment (config.py
        # has no separate device constant). CPU is explicitly permitted by P5L.
        os.environ['KB_DEVICE'] = 'cpu'
        os.environ['HF_HUB_OFFLINE'] = '1'
        os.environ['TRANSFORMERS_OFFLINE'] = '1'
        from knowledge_base.config import COLLECTION_NAME, EMBEDDING_MODEL, EMBEDDING_DIM
        from qdrant_client import QdrantClient
        if COLLECTION_NAME != 'developer_knowledge':
            raise Refusal('KB_COLLECTION must resolve to live developer_knowledge, not a candidate')
        # Other registry entries use a loader that may auto-select MPS. Refuse
        # before constructing a model rather than trusting KB_DEVICE alone.
        if EMBEDDING_MODEL not in {'google/embeddinggemma-2', 'jinaai/jina-embeddings-v5-text-small-retrieval'}:
            raise Refusal('configured embedder loader does not guarantee explicit CPU; cannot benchmark safely')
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
                'embedder_id': EMBEDDING_MODEL, 'device': 'cpu', 'embedding_dim': EMBEDDING_DIM}

    def measure(self, queries):
        from knowledge_base.index import embed_texts, get_model
        from knowledge_base.search import hybrid_search, get_ranker
        import torch
        warmup = {}

        def check_warmup():
            devices = {'embedder': str(get_model().device), 'reranker': str(get_ranker().device)}
            if any(device.split(':')[0] != 'cpu' for device in devices.values()):
                raise Refusal('loaded embedder and reranker must both be on CPU')
            warmup['model_devices'] = devices
            warmup['health_after_warmup'] = self.health_source()
            require_quiet(warmup['health_after_warmup'])

        samples = measure_queries(queries, self.client, hybrid_search=hybrid_search,
                                  embed_texts=embed_texts, after_warmup=check_warmup)
        return {**samples, **warmup, 'cpu_threads': torch.get_num_threads(),
                'python': platform.python_version()}

    def close(self):
        if self.client is not None:
            self.client.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--receipt', type=Path, default=RECEIPT_PATH)
    parser.add_argument('--python-rss-gb', type=float, default=DEFAULT_PYTHON_RSS_GB,
                        help='generic Python tenant RSS threshold in GiB (default: 4)')
    args = parser.parse_args()
    health_source = partial(mac_health, python_rss_gb=args.python_rss_gb)
    live = LiveTimingSource(health_source=health_source)
    try:
        return run_check(args.receipt, timing_source=live.measure,
                         health_source=health_source, metadata_source=live.metadata)
    finally:
        live.close()


if __name__ == '__main__':
    sys.exit(main())
