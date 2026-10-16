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
from pathlib import Path

GOLDEN_PATH = Path(__file__).resolve().parents[1] / "data/golden/golden_queries_hard.jsonl"


def measure_queries(queries, client, *, hybrid_search, embed_texts, after_warmup=None):
    """Shared timing instrument for the CLI and FP gate; return unrounded ms.

    Callers supply the normal search functions and a server client. Keeping ML
    imports at the CLI boundary also permits offline tests with fake functions.
    """
    if not queries:
        raise ValueError("latency benchmark requires at least one query")
    # warm up models + lock (exclude cold-start from the measurement)
    _ = hybrid_search(queries[0], client, top_k=10, rerank=True)
    _ = embed_texts([queries[0]], task="retrieval.query")
    if after_warmup is not None:
        after_warmup()  # resource/device validation, outside every timed interval

    totals, embeds, result_counts = [], [], []
    for q in queries:
        t0 = time.perf_counter()
        _ = embed_texts([q], task="retrieval.query")
        embeds.append((time.perf_counter() - t0) * 1000)

        t0 = time.perf_counter()
        results = hybrid_search(q, client, top_k=10, rerank=True)
        totals.append((time.perf_counter() - t0) * 1000)
        result_counts.append(len(results))
    return {"totals_ms": totals, "embeds_ms": embeds, "result_counts": result_counts}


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
