# P5Le — latency option benchmark handoff

Owner: Gary / FP coordinator. Built 2026-10-20 in `unit/fp-P5L`, starting at
`789ac16`. This is the unit's durable build and run record. Changes are uncommitted.

## Run only in the coordinator's booked quiet Mac slot

**This unit did not run the benchmark.** No live search, model load, Qdrant access,
MPS acquisition, oMLX request or host load probe was performed during the build.

Exact command, from this worktree:

```sh
cd /Users/GaryT/Documents/Work/tools/knowledge-base-wt/P5L
export FP_PYTHON=/Users/GaryT/Documents/Work/tools/knowledge-base/.venv/bin/python
PYTHONDONTWRITEBYTECODE=1 PYTORCH_ENABLE_MPS_FALLBACK=0 \
  "$FP_PYTHON" scripts/fp/latency_options.py \
  --receipt data/bench/latency-options-P5Le.json \
  --max-seconds 5400
```

The command writes one JSON receipt with raw per-query timings, chunk/parent IDs,
runtime identities, health snapshots and summaries, plus
`data/bench/latency-options-P5Le.md`. It also prints the short Markdown table.
Exit **0** means the experiment completed; **2** means refused, interrupted or
budget-limited. Neither exit code grants permission to change live search.
`COMPLETE` is measurement coverage, not acceptance against 150 ms or a quality gate.

The 5,400-second budget covers setup, warmup and the serial options. Every completed
query is atomically checkpointed outside its timing interval. Budget expiry writes
partial statistics/quality and exits 2. As in `check_latency`, native kernels may
defer Python signals until returning. Device/cache cleanup and final receipt writes
finish before exit; they can extend the wall bound. A fresh run invalidates both old
outputs before setup, so a crash cannot leave an earlier COMPLETE table as its result.

The inherited `latency_health.py` guard requires at least 20% free memory and no
loaded/loading oMLX model or other detected GPU tenant. It reads oMLX `/api/status`
when an oMLX process is present and refuses unknown status. It runs before setup,
each option, MPS transfer, after warmup, every 25 measured queries and after each
option. Only the benchmark's own PID is excluded from generic Python RSS detection.
The shared guard uses launch identities/RSS as its documented occupancy proxy; it
does not claim hardware-wide Metal attribution. The benchmark never unloads another
session's models. A refusal stops the run and retains completed results.

The embedder stays on CPU, model downloads are disabled, and the client uses only
the local live Qdrant alias through `LiveTimingSource` (no embedded-store fallback).
MPS fallback must be disabled; unavailable MPS, model errors or identity drift produce
a refused receipt, rather than substituting CPU timings for A/D. MPS synchronization
is included in rerank timing. Transfers, warmup, health probes, ID extraction and
receipt writes are outside measured query intervals. The reranker returns to CPU and
releases its MPS cache before the next option, including on errors/budget expiry.

## Options and booking estimate

The script reads `hybrid_search`'s current candidate default from its source AST,
without importing models. It is **50** in this worktree. Floor-halving down to 10
gives **50, 25, 12, 10**. Actual runtime counts are recorded in the receipt.

| Execution order | Option | Estimated measured-query wall time |
|---|---|---:|
| 1 | B-cpu-50: full production CPU rerank; also the order reference | 17 minutes |
| 2 | A-mps-50: full candidate count on MPS | Unknown; reserve up to 18 minutes |
| 3 | B-cpu-25 | 8.7 minutes |
| 4 | B-cpu-12 | 4.4 minutes |
| 5 | B-cpu-10 | 3.8 minutes |
| 6 | C-fused: production `rerank=False`, fused order, top_k=10 | 0.5 minute |
| 7, conditional | D-mps-best: fastest measured complete B candidate count on MPS | Unknown; reserve up to 18 minutes |

These are planning estimates, **not measurements or promised speedups**. CPU estimates
use row 10's 2,322 ms median and approximately 40 ms embed + 31 ms retrieval +
2,241 ms rerank, assuming rerank cost scales with candidates. Query length, batching,
model setup and checkpointing can change wall time. Budget about **90 minutes** for
the entire experiment, including setup/warmup and uncertain MPS performance.

A/B/D retain production retrieval depth (50 today). B/D truncate only the fused
candidate list passed to `_rerank`; they retain production adaptive cutoff and parent
deduplication. C uses the actual no-rerank path, including its top_k retrieval limit.
Each option runs the same 438 queries once in frozen file order, with one search
warmup and one isolated embedding warmup excluded. There are no concurrent options.

D runs only if A's unrounded total median is lower than the full CPU reference.
Its candidate count is the B option with the lowest total median (ties retain the
first measured count). No quality-loss tolerance was supplied, so this is a speed
selection for measurement, **not a recommendation to accept its quality**. All B
quality numbers remain visible for Gary's decision. If A does not help, D is SKIPPED.

## Quality and provenance

- Workload: the exact `check_latency.load_workload` check against
  `data/bench/latency-limit-2026-10-16.json`: 438 queries, SHA-256
  `16641565b1f299716f2a4605bc273fe09b07c591f8dd3d0c66ee6e6897cb6cb1`.
- Order reference: a **fresh full CPU rerank over the current live alias**, B-50.
  Its raw returned chunk IDs are saved; historical v10 rankings are not substituted.
- Expected hits: the existing tracked archive
  `data/bench/gate-v10/per-query/v10-hard.jsonl`, pinned to SHA-256
  `5952e68cc4879c634fa0ef4e1c6d975274999c66ed730697aa386bf43f7244dd`.
  All 438 query strings match in order; all have `positive_parent_ids`. These labels
  come from the local archived v10 query results, not a new relevance adjudication.
  This pin identifies this local archive, not `baseline.json`'s separate remote
  control-file digest. Missing/mutated references refuse before model work.
- Overlap@5/@10: intersection of returned **chunk IDs**, divided by
  `min(k, CPU reference result count)` for each query, then macro-averaged. Production
  cutoff/deduplication can return fewer than k; the reference therefore scores 1.
- Rank correlation: Spearman over the induced orders of common chunk IDs in the
  returned top 10. Queries with fewer than two shared IDs are undefined, excluded
  from that mean, and counted explicitly. JSON includes mean shared IDs; interpret
  correlation together with overlap because it does not penalize absent IDs.
- Hit@5/@10: fraction of labeled queries whose returned parent IDs contain at least
  one frozen expected parent. The label denominator and correlation denominator are
  reported separately. Partial runs report only completed, paired query prefixes.

## Build verification

Pattern: coordinator-direct implementation, deterministic fake-searcher contracts,
and independent read-only review. The existing instrument/search implementation,
row-10 decision and frozen query artifacts ground the benchmark contract. The live
Knowledge Base search gate was deliberately skipped under the user's no-heavy-work
instruction; no architecture or model selection decision was made here.

Exact offline test command:

```sh
PYTHONDONTWRITEBYTECODE=1 PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 \
  FP_PYTHON=/Users/GaryT/Documents/Work/tools/knowledge-base/.venv/bin/python \
  /Users/GaryT/Documents/Work/tools/knowledge-base/.venv/bin/python \
  -m pytest tests/test_fp_latency_options.py tests/test_fp_latency.py -q
```

Result: **69 passed, 51 subtests passed**. The option tests exercise real timing
wrappers with fake search/model/client objects; no ML dependencies are imported.
They cover candidate truncation, fused order, device restoration/synchronization,
tenant refusal, reference labels, reversal/disjoint metrics, D selection/skipping,
identity drift, real SIGALRM expiry, SIGINT cleanup and checkpoint retention.
Independent review identified deadline/SIGINT interruption during CPU restoration
and stale COMPLETE Markdown; all were fixed with discriminating regression tests.
The reviewer independently reran all 69 tests, rechecked the fixes (including a
custom SIGINT-handler probe) and found no outstanding material defects in scope.

`git diff --check`, the new CLI's `--help`, and
`git diff --quiet knowledge_base/` pass. All production files, existing latency
instruments and frozen data remain unchanged. Live speed/quality results remain
pending the coordinator's booked run; no synthetic receipt was placed in `data/bench`.
