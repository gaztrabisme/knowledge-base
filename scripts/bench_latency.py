"""Search-path latency benchmark — before/after anchor for search.py changes.

Deterministic: takes the first N queries from a golden set and runs the REAL
full hybrid_search() pipeline (fusion + rerank + cutoff) one at a time, timing
wall-clock per query. Same query set in/out → comparable across runs (⚡2/⚡4).

Reports median / mean / p90 total, plus an isolated query-embed timing (the ⚡4
target: embed_texts on a single query string).

Usage:
  python3 scripts/bench_latency.py --label baseline --n 20
  python3 scripts/bench_latency.py --label after-singleton --n 20 --golden data/golden/golden_queries_hard.jsonl
"""

import argparse
import json
import statistics
import time
from contextlib import ExitStack, contextmanager
from functools import wraps
from pathlib import Path

GOLDEN_PATH = Path(__file__).resolve().parents[1] / "data/golden/golden_queries_hard.jsonl"


@contextmanager
def profile_search_steps(search_module, client):
    """Time calls in this benchmark process; restore every hook on exit.

    Retrieval sums sparse encoding and Qdrant's fused query. Python prefetch
    construction, result assembly and parent deduplication remain in total_ms.
    No clocks run during warmup, and no production search API changes are needed.
    """
    steps = dict(embed_ms=0.0, retrieval_ms=0.0, rerank_ms=0.0)

    def timed_call(original, field):
        @wraps(original)
        def timed(*args, **kwargs):
            started = time.perf_counter()
            try:
                return original(*args, **kwargs)
            finally:
                steps[field] += (time.perf_counter() - started) * 1000
        return timed

    def restore(target, name, original, was_local):
        if was_local:
            setattr(target, name, original)
        elif name in vars(target):
            delattr(target, name)

    with ExitStack() as patches:
        for target, name, field in (
                (search_module, 'embed_texts', 'embed_ms'),
                (search_module, 'text_to_sparse_vector', 'retrieval_ms'),
                (client, 'query_points', 'retrieval_ms'),
                (search_module, '_rerank', 'rerank_ms')):
            original = getattr(target, name)
            # An inherited client method must return to being inherited, rather
            # than leaving a bound-method override in the client's namespace.
            patches.callback(restore, target, name, original, name in vars(target))
            setattr(target, name, timed_call(original, field))
        yield steps


def measure_queries(queries, client, *, hybrid_search, embed_texts, after_warmup=None,
                    search_module=None, on_sample=None, check_budget=None):
    """Shared timing instrument for the CLI and FP gate; return unrounded ms.

    Callers supply the normal search functions and a server client. Keeping ML
    imports at the CLI boundary also permits offline tests with fake functions.
    Supplying search_module measures embed/retrieval/rerank inside the full
    search instead of an extra isolated embed per query. on_sample runs after
    timing. Hooks are confined to this process and restored even on interruption.
    """
    if not queries:
        raise ValueError("latency benchmark requires at least one query")
    if check_budget is not None:
        check_budget()
    # warm up models + lock (exclude cold-start from the measurement)
    _ = hybrid_search(queries[0], client, top_k=10, rerank=True)
    _ = embed_texts([queries[0]], task="retrieval.query")
    if after_warmup is not None:
        after_warmup()  # resource/device validation, outside every timed interval

    samples = {key: [] for key in ('totals_ms', 'embeds_ms', 'result_counts')}
    if search_module is not None:
        samples.update(retrievals_ms=[], reranks_ms=[])
    with ExitStack() as patches:
        steps = (patches.enter_context(profile_search_steps(search_module, client))
                 if search_module is not None else {})
        for i, q in enumerate(queries, 1):
            if check_budget is not None:
                check_budget()
            steps.clear()
            if search_module is not None:
                steps.update(embed_ms=0.0, retrieval_ms=0.0, rerank_ms=0.0)
            else:
                t0 = time.perf_counter()
                _ = embed_texts([q], task="retrieval.query")
                steps['embed_ms'] = (time.perf_counter() - t0) * 1000

            t0 = time.perf_counter()
            results = hybrid_search(q, client, top_k=10, rerank=True)
            total_ms = (time.perf_counter() - t0) * 1000
            samples['totals_ms'].append(total_ms)
            samples['embeds_ms'].append(steps['embed_ms'])
            samples['result_counts'].append(len(results))
            if search_module is not None:
                samples['retrievals_ms'].append(steps['retrieval_ms'])
                samples['reranks_ms'].append(steps['rerank_ms'])
            if on_sample is not None:
                on_sample(dict(query_index=i, query=q, total_ms=total_ms,
                               result_count=len(results), **steps))
    return samples


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--label", required=True)
    ap.add_argument("--golden", default=str(GOLDEN_PATH))
    ap.add_argument("--n", type=int, default=20)
    args = ap.parse_args()

    rows = [json.loads(l) for l in open(args.golden)][: args.n]
    queries = [r["query"] for r in rows]

    from knowledge_base.index import embed_texts
    from knowledge_base.search import get_client, hybrid_search

    client = get_client()
    try:
        samples = measure_queries(queries, client, hybrid_search=hybrid_search, embed_texts=embed_texts)
    finally:
        client.close()

    def stats(xs):
        xs = sorted(xs)
        p90 = xs[min(len(xs) - 1, int(0.9 * len(xs)))]
        return {"median": round(statistics.median(xs), 1),
                "mean": round(statistics.mean(xs), 1),
                "p90": round(p90, 1)}

    print(f"===== latency [{args.label}]  n={len(queries)} (warmed) =====")
    print(f"  full hybrid_search (ms): {stats(samples['totals_ms'])}")
    print(f"  query embed only  (ms): {stats(samples['embeds_ms'])}")


if __name__ == "__main__":
    main()
