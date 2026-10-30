# P5Lf — MPS reranking and row-10 limit amendment

Owner: Gary / coordinator. Date: 2026-10-21. Worktree:
`/Users/GaryT/Documents/Work/tools/knowledge-base-wt/P5Lf`, branch
`unit/fp-P5Lf`, based on main `c848985146390dafc962815802b5c528801e50c4`.
Changes remain uncommitted. No writes to the main checkout.

## Delivered behavior

- `KB_RERANK_DEVICE` independently selects the technical reranker device.
  Default: `mps` when `torch.backends.mps.is_available()`, otherwise `cpu`.
  Embedding device selection and implementation are unchanged.
- MPS load/inference exceptions latch CPU for the process lifetime, log one
  warning, and retry the same query/documents on a CPU instance. Initialization
  and fallback use a reentrant lock; simultaneous failures share one CPU
  instance and one warning. Non-MPS errors retain their existing behavior.
- Ettin model, 50 candidates, document construction, scoring, adaptive cutoff,
  retrieval, returned fields and deduplication remain unchanged.
- `latency-limit-2026-10-21.json` prospectively supersedes the preserved
  2026-10-16 record: median limit **1,800 ms**, citing pi-mind's
  **2026-10-21 “Query speed, chosen (Gary)”** decision. The fixed 438-query
  workload is unchanged. P5Le's historical results are references, not a new
  acceptance receipt; the original 150 ms gate's failure is not relabeled.
- The checker selects the newest dated record. Embeddings remain explicitly
  CPU; configured and loaded rerankers may use CPU or MPS. Actual devices are
  recorded. A device change during sampling refuses a mixed-device receipt.
- The GPU-tenant guard continues to refuse loaded/loading oMLX, named model
  jobs and large unknown Python workers. Other KB servers now count as possible
  MPS tenants regardless of RSS; only this checker PID is exempt, so a second
  checker also refuses. These conservative refusals require a quiet booked slot.

## Prerequisite integration and scope

Main did not yet contain P5L's latency implementation. Copied only these
prerequisites from `unit/fp-P5L` at `68b85eb`, then updated the checker/tests:

- `data/bench/latency-limit-2026-10-16.json`
- `scripts/bench_latency.py`
- `scripts/fp/check-latency.sh`, `check_latency.py`, `latency_health.py`
- `tests/test_fp_latency.py`

No P5L receipts/options, unrelated branch changes, old lock, or old machine
amendments were imported. The only changed protected application files are
`knowledge_base/config.py` and `knowledge_base/search.py`. This unit report is
the durable build record; protected wiki pages were not edited.

## Row-3 amendment

`data/baseline/reranker-device-amendment-2026-10-21.json` records approval by
**coordinator on Gary's delegation (2026-10-21)**, the exact two-file inventory,
committed pre-change hashes at the base revision, current approved hashes,
and the exact device/fallback change with Ettin/50 candidates and embedding
placement preserved. Its validator checks scope, approver, date, canonical
approval binding, frozen baseline, pre-change Git blobs and current bytes.
Unlisted files, rebound policy changes, and edits to either accepted file fail.

Refreshed the contract lock as P1g4 did. All **221** inventory fingerprints
match; `tested-release-v10.json` changes only `contract_inventory`.
`baseline.json` is byte-identical to HEAD: **141,323 bytes**, SHA-256
`6074b5d0cb8a85fc57191aab83eacb12eeebce407ba205f6d8fcb0e9232ea879`.
The existing historical source verification policy remains intact.

## Verification

No model loading, GPU inference, timed live search, `check-latency.sh`, oMLX
model operations, commits, merges or pushes were performed.

```sh
PYTHONDONTWRITEBYTECODE=1 PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 \
  /Users/GaryT/Documents/Work/tools/knowledge-base/.venv/bin/python -m pytest \
  tests/test_reranker_device.py tests/test_fp_latency.py -q -p no:cacheprovider
```

**69 passed**: **16** device/config/search cases and **53** latency cases;
**54 subtests passed**. Covers device selection and independent overrides,
unchanged documents/scores and 50-candidate retrieval, MPS busy/unavailable/OOM
at load and inference, persistent CPU recovery, simultaneous failures,
new limit discovery and boundary, model device checks, mixed-device refusal,
oMLX/model workers, other KB processes and other benchmark processes.

```sh
PYTHONDONTWRITEBYTECODE=1 PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 \
  bash scripts/fp/run-python.sh -m pytest tests/test_fp_baseline.py \
  -q -p no:cacheprovider
```

**80 passed**, pinned Python 3.11.5/jsonschema 4.23.0. Includes seven new
amendment cases, with tampering, scope and input-preservation variants.

Broader regression run (the 69 cases plus `test_editions.py`,
`test_server_chapters.py`, `test_fp_catalog.py`): **115 passed, 2 skipped**,
54 subtests passed. The two chapter checks skip because ignored real-book
Markdown is absent in the worktree. An earlier optional run also included
`test_philosophy.py` and `test_merge_collection.py`: it exposed two unmodified
philosophy corpus tests requiring absent ignored chunk/Markdown fixtures and
three unavailable-Qdrant integration skips. Those external fixture/integration
checks remain outside this unit's passing test claim. Its latency fake-import
failures were fixed by patching the parent package attribute as well as
`sys.modules`; the final broader run verifies collection alongside real search
imports without loading models.

`git diff --check`, shell syntax, the 221-entry lock, release reference, frozen
baseline preservation and embedding-code preservation checks pass.

## Connected gates — coordinator rerun required

Both requested commands were attempted here, with exit **1** from the sandbox's
Qdrant network restriction:

- `bash scripts/fp/check-baseline.sh`: passed **91 schemas, 32 tool pairs,
  341 fixtures**, amendment and local source/release hashes, then
  `FAIL: <urlopen error [Errno 1] Operation not permitted>` at the Mac Qdrant read.
- `bash scripts/fp/check-catalog.sh`: passed map SHA/size, **338** source/catalog
  entries and every **425,307** child/parent locator and evidence hash, then the
  same Qdrant restriction. No connected PASS is claimed.

Run outside the sandbox from this worktree:

```sh
cd /Users/GaryT/Documents/Work/tools/knowledge-base-wt/P5Lf
bash scripts/fp/check-baseline.sh
bash scripts/fp/check-catalog.sh
```

The row-10 measurement remains for its separately booked quiet slot. No new
latency receipt was created.

## Decisions and independent review

Pattern: coordinator-direct for a cohesive extension of existing search and
amendment contracts, with independent read-only review. Grounded: whole-wiki
search for MPS/Metal/CPU fallback, local call sites and P5L/P1g4 records; Gary's
decision and the existing code determine the implementation. No model-backed
KB query was made, avoiding unbooked GPU acquisition. API references checked:
[PyTorch MPS](https://docs.pytorch.org/docs/2.14/notes/mps.html) and
[CrossEncoder](https://sbert.net/docs/package_reference/cross_encoder/model.html).
No new ML model/evaluation decision or external-effect boundary was introduced.

Review risks registered before independent review: accidental embedding/device
coupling, repeated/escaping CPU fallback, concurrent queries, overly broad
amendment acceptance and wrong-reason timing PASS.

Reviewer `p5lf_review` reproduced three issues with offline fake inputs:
concurrent in-flight MPS errors escaping after another query's fallback; the
old KB-server allowlist hiding an MPS worker; and the script-wide checker
exemption hiding another benchmark process. All three were fixed with
regression tests. Final independent verdict: **all findings closed, no new
findings; 149 offline device/latency/baseline tests passed; all 221 locked
artifacts match**. No connected gate or benchmark success was inferred.
