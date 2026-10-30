# P6h handoff — DuckDB dependency

Owner: coordinator / Gary. Updated 2026-10-19.
Status: dependency change verified; row-3 baseline gate blocked by existing Mac OS/kernel drift.
Changes are uncommitted in `unit/fp-P6g`, based on `f08ddb8`.

## Completed

- Added `duckdb==1.5.4` to the project dependencies, matching
  `knowledge_base/graph/requirements.txt` and the P6g test report.
- Ran `uv lock`: DuckDB is the only added package; no transitive additions,
  existing package changes, or unrelated manifest/lock changes. Confirmed by
  parsing both files and comparing their complete contents with HEAD after
  removing the exact DuckDB additions.
- Ran `uv sync` successfully, creating this worktree's own `.venv`.
  The writable uv cache is `/private/tmp/p6h-uv-cache`.
- Removed DuckDB's optional-dependency check and the import-error guard in
  graph acceptance. No graph test skips/import guards were present.
- Updated graph operations instructions to use the project environment.
- Regenerated the graph profile with the original pinned CLI 2.1.301 and
  M3 tokenizer using `scripts/fp/freeze_graph_profile.py`. Only the
  `accept.py` asset hash changed. Updated the pending scope's profile reference
  to `1e100512f4ee472a16fe17fb558c846060929cd0e4356e087eb4187c32cd3d38`.
  The scope remains pending selection; this is not an extraction approval.

Grounded: the P6g report, graph requirements, operations notes, and baseline
checker establish the existing version and amendment policy. No new graph
storage design or external research was needed.

## Verification

- `UV_CACHE_DIR=/private/tmp/p6h-uv-cache uv run pytest -q tests -k graph`:
  **23 passed, 236 deselected**, exit 0 (19.59 seconds).
- Profile/scope verification passes, with every original profile field unchanged
  except the modified acceptance file's hash.
- `git diff --check`: exit 0.
- Frozen `data/baseline/baseline.json` bytes match HEAD.
- `bash scripts/fp/check-baseline.sh`: exit **1**,
  `FAIL: changed baseline: Mac versions.kernel`.
  The initial and final baseline runs failed on the same host drift.
- No dependency amendment was needed: the checker observes only its explicitly
  listed serving packages, which exclude DuckDB. The pyproject drift message is
  informational. No baseline files or checker code were changed.
- `bash scripts/fp/accept-graph.sh` was **not run**. No extraction or model
  requests were made. No writes were made to the knowledge-base main checkout.

## Left for the coordinator

1. Resolve the unrelated Mac machine drift through a separately authorized
   amendment or the expected host environment. Frozen values are macOS 26.6.2 /
   kernel 25.6.0; the current host reports macOS 27.0.1 / kernel 27.0.0.
   This unit authorizes dependency additions only and explicitly excludes other
   baseline changes. An existing approved OS/kernel amendment was requested;
   none was available during this work.
2. Rerun `bash scripts/fp/check-baseline.sh` after resolving that drift; the
   checker stops before remote checks, so their current result is unverified.
3. Review and commit the uncommitted changes. Independent code review remains
   with the coordinator; local verification is not claimed as independent review.

Final test and baseline output are also available at
`/private/tmp/P6h-graph-tests.txt` and `/private/tmp/P6h-check-baseline.txt`.
