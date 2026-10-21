# P6v — acceptance of the merged two-run graph

Owner: coordinator / Gary. Date: 2026-10-21.

Implementation and regression work is confined to worktree `unit/fp-P6g`, based
on `38345b6`. Changes remain uncommitted. No model call or main-checkout write.
The coordinator runs the real acceptance command below; it was not executed here.

## Exact coordinator command

Run from this worktree. `FP_GRAPH_PYTHON` selects the prepared local environment;
the source catalog is opened read-only in the main checkout.

```sh
FP_GRAPH_PYTHON="$PWD/.venv/bin/python" bash scripts/fp/accept-graph.sh \
  --scope research/FP/units/P6-scope-v3-attested.md \
  --approved-scope bac9e15b66bb6500be3e8806657c619118dae720cd552741b383628aaef8fecf \
  --run data/fp/graph/P6n-v3/run \
  --scope research/FP/units/P6q-scope-v5.md \
  --approved-scope fea96d9f4e0a13f0313ffaa0ec26b6fb0c5147b55f8f822724ed21bb0a5a70ed \
  --run data/fp/graph/P6q-v5/run \
  --database data/fp/graph/P6q-v5/graph.duckdb \
  --c078-fixtures data/fp/graph/P6u/c078-live/fixtures.json \
  --catalog /Users/GaryT/Documents/Work/tools/knowledge-base/data/fp/catalog.sqlite
```

The existing receipts report **3,986,330** tokens for v3 and **1,331,093** for v5:
**5,317,423 / 6,141,862** combined. Their per-run caps remain **6,141,862** and
**2,155,532**, respectively. These are read-only receipt observations, not a real
acceptance verdict. Scope-set C078 identity is
`bc2805a2871fe69a8afd4bac1d31081efd4502194a663f57aef974118dad6e74`.

A read-only count finds **595 pending / 20 accepted / 14 rejected assertions**
(34 applied review records). Acceptance retains its existing all-assertion
semantic-review prerequisite, so the real command will still report that
prerequisite as PENDING while those assertions remain pending, even if receipt,
build, quote and C078 checks pass. This unit does not approve or bypass them.

## Change and preserved gates

Repeated flags are paired by position. `accept.py` reuses
`scripts/fp/graph_review.py:bind_scope`, also used by C078, to require the exact
build scope set and restore build order. It additionally matches each run's
receipt SHA-256, profile and charged total against `graph_meta.build_runs`.
Missing, extra, duplicate or mispaired inputs fail. Stored extractions are checked
as the complete unit/profile membership, retaining both original and replacement
raw responses even when a response is quarantined or superseded. Reservation,
wire-envelope, provider accounting, raw/provider hashes and completion checks run
independently under each scope's profile and cap; a separate combined cap applies.

Historical v3/v4 validation is for receipt auditing. `extract.run` still calls
`verify_profile` without historical permission before any output or executor
call; new freezes still require v5. Acceptance still requires the exact approved
scope and its transport attestation, and reports each profile version.

No change to `c078`, `c078_result`, the six standing omissions allowed by the
2026-10-20 absence rule, exact quote checks, semantic review, original-text hashes
or the 12/12/12 case populations. Synthetic review strings in the new tests are
test labels only; they do not supply or alter any real independent review record.

## Frozen v5 utility provenance

The v5 profile pins `accept.py` and `scope.py` themselves. Updating either while
checking only the current bytes would invalidate the already approved scope.
`knowledge_base/graph/profile-v5-audit-assets.zip` preserves those two original
files, each checked against its original v5 file hash. The archive SHA-256 is
`d5b1ddcb5d82d628a52866c2a74b46595929c457c05f8b10c4448748551aeb5e`,
pinned in the evolved verifier. The two current offline utilities are reviewed
as this change; all other package assets still require their current-file hashes.
No approved profile or frozen scope is rewritten, and no profile asset pin is
silently dropped. Archive bytes are data for verification and are not executed.

## Verification and key decisions

Applied the dev skill. Pattern: coordinator-direct with regression tests, because
the scope is one acceptance path and the user prohibits model calls. Independent
model review is deferred to the coordinator; no delegated session was launched.
Grounded: local KB/wiki search for merged scope binding, C078, historical profiles
and acceptance found `OPERATIONS.md`, P6q/P6o/P6u records and the shared binder.
General-book cite: null for this repository-specific defect. Reused the existing
auditor, binder, reader and contract validator; no new dependency. This offline,
read-only change introduces no external effect or crash-recovery mechanism.

Before implementation, synthetic two-run acceptance failed in both argument
orders: latest-only membership in one order, historical-profile rejection in the
other. The new pass tests exercise both orders through real receipt, graph,
quote, contract and 36-case C078 gates. Only recursive pytest launching and the
source catalog are replaced in the test harness; the outer suite is the software
instrument and the catalog fake implements the evidence contract.

Regression checks also cover missing/extra runs and triples, wrong pairing,
byte-changed receipt hashes, build token totals, superseded raw tampering,
extra extraction rows, missing build metadata, combined cap overflow, per-run
cap/completion/attestation, C078 scope binding/original hashes/review records,
diagnostic-only pending status, historical v3/v4 receipt auditing with refusal of
new extraction, and changed runtime/archive hashes.

An AST comparison against the pinned pre-change utility confirms that
`c078_result`, `c078` and `validate_live_contracts` are unchanged, as is the
`audit_run` checking body (only its historical-audit default and docstring evolve).

Required graph test command (cache kept inside the writable temporary root):

```sh
UV_CACHE_DIR=/private/tmp/p6v-uv-cache UV_OFFLINE=1 uv run pytest -q tests -k graph
```

Result: **161 passed / 236 deselected / 5 warnings / 8 setup errors**, exit **1**,
in **274.24 seconds**. All **24 new acceptance regressions pass**; no test
assertion failed. [Full output](P6v-graph-tests.txt).

The same eight relay setup errors are documented in the unchanged
[P6u baseline](P6u-run.md): `ThreadingHTTPServer(('127.0.0.1', 0), Handler)` cannot
bind in this sandbox (`PermissionError: [Errno 1] Operation not permitted`). No
relay test was skipped, changed or weakened. **The requested all-green graph
suite remains blocked by the environment.** Rerun the exact test command where
loopback binding is permitted. Independent model review remains deferred under
the no-model instruction.

`git diff --check`, `bash -n scripts/fp/accept-graph.sh`, and the wrapper's `--help`
pass. A before/after SHA-256 comparison confirms **1,649 input files unchanged**:
both complete source-run directories plus the graph, fixture file, approved
scopes and profile JSON files. The approved scopes and profile JSON files also
match their HEAD bytes. No real acceptance command or model subprocess was run.
