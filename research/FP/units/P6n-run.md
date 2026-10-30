# P6n — attested v3 scope and bounded-run handoff

Owner: coordinator / Gary. Date: 2026-10-20. Workspace: `unit/fp-P6g` at
`27feea6`, with the P6n changes uncommitted. Execution is prepared only:
P6n has made no cloud model request and has not started extraction or built a
production DuckDB.

## Exact scope approval

Approver: **coordinator on Gary's delegation**. The delegation is supplied by
Gary's Unit P6n instruction; the transport decision is recorded in
`/Users/GaryT/Documents/Work/tools/pi-mind/wiki/decisions.md`, 2026-10-20,
“Graph transport bound”. The coordinator approves these exact frozen bytes:

- Scope: [P6-scope-v3-attested.md](P6-scope-v3-attested.md)
- Approved scope SHA-256: `bac9e15b66bb6500be3e8806657c619118dae720cd552741b383628aaef8fecf`
- Profile: `knowledge_base/graph/profile-v3.json`, SHA-256 `f6d96d1afec5f75c7f54c07f9b76bc12b37ef2a4d7b18fbee68f5a6a2e94c3f7`
- Transport evidence: [P6m-live-attestation.json](P6m-live-attestation.json), SHA-256 `969cb92763acdee19ca6a064543a1117e78b15e878f4d4b0e5d27cb7f460e175`
- Machine-readable approval: [P6n-approval.json](P6n-approval.json). Its
  `approved_scope` is passed verbatim as the runner's `--approved-scope` argument
  below; its `approver` is `coordinator on Gary's delegation`.

The attestation reports one live Haiku request and one relay dispatch on a
synthetic source. The attested policy is **at most two provider dispatches per
invocation**, with a 2,128,000-token reservation drawn from the existing
**6,141,862-token total**. It does not establish a universal one-request policy.
`scope.review_verified()` checks `invocation_bound_verified` for v3 and requires
`max_dispatches_per_invocation == 2`. Accordingly the selection and new scope
set `invocation_bound_verified: true` and retain the legacy
`single_request_bound_verified: false`. No graph code or profile was changed.
The selection's stale `profile_file` was corrected from v2 to v3.

All sources, ordered units, revisions, locators, content hashes, omissions,
subscopes, requirements and context equal the previous pending v3 scope:
**17 books / 631 units / 662,382 M3 source tokens**. The forecast recommendation
remains 7,205,862; it does not enlarge the approved 6,141,862 cap. The wire-byte
gate remains a conservative byte policy, not an Anthropic tokenizer measurement.

## Offline freeze performed

Following [OPERATIONS.md](../../../knowledge_base/graph/OPERATIONS.md), the
existing pending scope was preserved and a new output path was used. The pinned
profile was verified rather than regenerated. From the workspace root:

```sh
UV_CACHE_DIR=/private/tmp/p6n-uv-cache UV_OFFLINE=1 uv run python -B -m knowledge_base.graph.scope \
  --selection research/FP/units/P6-selection-v3.json \
  --output research/FP/units/P6-scope-v3-attested.md \
  --tokenizer /Users/GaryT/Documents/Work/tools/kbu-2026-10-07/M3/tokenizer/tokenizer.json \
  --catalog /Users/GaryT/Documents/Work/tools/knowledge-base/data/fp/catalog.sqlite \
  --profile profile-v3.json
shasum -a 256 research/FP/units/P6-scope-v3-attested.md
```

Freezer exit: **0**, printing the approved hash above. `load_scope(path, hash)`
and `verify_profile(scope)` pass; `pending` is empty. The original pending
`P6-scope-v3.md` remains SHA-256
`6e8a6fdb5865f92cb10b7157734b369872058a60bb8cd996a3b1de3ddea3b19b`.
The new generated banner still says to obtain Gary's approval; the delegated
coordinator approval above and in `P6n-approval.json` satisfies that prerequisite
without editing the frozen output.

## Full bounded extraction command — prepared, not run

Run from the exact workspace below. This selects all 631 units, subject to the
approved stop rules; it does not promise all units fit before the cap stop.
The catalog is explicitly the existing read-only catalog. The installed `claude`
must still match the pinned CLI bytes; the runner checks that before dispatch.

```sh
cd /Users/GaryT/Documents/Work/tools/knowledge-base-wt/P6g
FP_GRAPH_PYTHON="$PWD/.venv/bin/python" bash scripts/fp/extract-graph.sh \
  --scope research/FP/units/P6-scope-v3-attested.md \
  --approved-scope bac9e15b66bb6500be3e8806657c619118dae720cd552741b383628aaef8fecf \
  --catalog /Users/GaryT/Documents/Work/tools/knowledge-base/data/fp/catalog.sqlite \
  --output "$PWD/data/fp/graph/P6n-v3/run"
```

Receipts land under this worktree's `data/fp/graph/P6n-v3/run/`:
`run.json` is the durable job ledger; `raw-N.txt` preserves each returned raw
response; `usage-N.json` preserves provider input/cache/output accounting and
relay dispatch metadata. The ledger hashes both files and records approval,
profile, charged/reserved tokens, transport status and dispatch counts. `.lock`
prevents concurrent writers. These private runtime files are under ignored
`data/fp/`; keep them together for audit and recovery.

Extraction creates receipts only. After it exits 0 with `state: complete`, the
separate offline build command writes this worktree's
`data/fp/graph/P6n-v3/graph.duckdb`:

```sh
UV_CACHE_DIR=/private/tmp/p6n-uv-cache UV_OFFLINE=1 uv run python -B -m knowledge_base.graph.cli \
  --catalog /Users/GaryT/Documents/Work/tools/knowledge-base/data/fp/catalog.sqlite \
  build \
  --scope research/FP/units/P6-scope-v3-attested.md \
  --approved-scope bac9e15b66bb6500be3e8806657c619118dae720cd552741b383628aaef8fecf \
  --run "$PWD/data/fp/graph/P6n-v3/run" \
  --database "$PWD/data/fp/graph/P6n-v3/graph.duckdb"
```

Build audits every receipt first, refuses an incomplete/stopped run or an
existing database, stages at `graph.duckdb.building`, and publishes the final
path only after success. Its success output is
`Graph built; semantic review remains separate. No pending assertion is trusted.`
Semantic review and real-source/C078 acceptance remain separate work.

## Interruption and stop output

Re-run the **identical extraction command with the same output directory** to
resume only when `run.json` remains `running`, every recorded unit is returned
with known usage, and the existing run passes audit. Finished units are skipped
and their tokens remain charged. A complete run is re-audited and returned
without new requests.

A crash can leave a durable `status: reserved` row or `usage_unknown: true`.
Re-entry refuses it with
`unresolved request reservation; coordinator reconciliation required, no automatic retry`.
Preserve the ledger, raw/usage files and dispatch metadata for coordinator
reconciliation. There is no automatic retry or reconciliation command. Never
delete/reset receipts or switch output directories to repeat an uncertain call.
A stopped job requires a separately frozen and approved job with its remaining
scope and budget explicitly reconciled; this approval cannot silently reset the
total or add another reservation allowance.

The runner prints one final compact JSON object containing `state`,
`tokens_charged` and `token_cap`; it does not stream per-unit progress. Read
`run.json` during work for durable progress. Output/exit behavior is:

| Condition | Final stdout / exit | Receipt evidence |
|---|---|---|
| All 631 units returned within the envelope | `state: complete`, exit 0 | Every expected unit has a returned row; usage and hashes still require audit. |
| Charged total plus the next 2,128,000 reservation exceeds 6,141,862 | `state: token-cap-stop`, exit 2 | No next request is admitted. Unattempted scope IDs have no receipt row and remain pending. It can stop about 2.1M tokens short of the cap. |
| Unknown usage, guard/transport failure, unexpected model, dispatch count outside 1..2, or token-envelope breach | `state: usage-or-transport-stop`, exit 2 | Inspect the last row's `usage_unknown`, `transport_status`, model, counts and usage file. Transport/guard errors retain the full reservation. |
| Unsafe re-entry or changed scope/profile/evidence | Exception on stderr, nonzero exit | No successful final JSON is promised. An unresolved reservation gives the error above; a reconciled stopped run is also refused and cannot continue under this approval. |

For example, a cap stop prints
`{"state":"token-cap-stop","token_cap":6141862,"tokens_charged":ACTUAL_INTEGER}`
(the last value is the actual ledger total). A third relay attempt is refused
with HTTP 400 and recorded as `dispatch_limit_rejected`; only two upstream
dispatch slots exist. Every actual wire body is checked against 1,000,000 bytes
and each request's `max_tokens` against 64,000. Failed input admission can stop
the job with zero provider dispatches. The reservation is durably written before
launch and each dispatch record before its upstream effect.

## P6n verification

```sh
UV_CACHE_DIR=/private/tmp/p6n-uv-cache UV_OFFLINE=1 uv run pytest -q tests -k graph
```

**Test gate blocked in this sandbox:** exit 1, **44 passed / 236 deselected /
8 setup errors**. Every setup error is `PermissionError: [Errno 1] Operation not
permitted` when the relay fixture binds `127.0.0.1`; no assertion failed. The
full output is [P6n-graph-tests.txt](P6n-graph-tests.txt). The required suite must
be rerun in an execution environment that permits loopback listening. Tests were
not skipped, mocked further or weakened to manufacture a pass.

Pattern: coordinator-direct for a bounded configuration/record update. No new
runtime behavior was introduced, so verification uses the existing tests plus
the real offline freezer, ready-scope/profile validation and exact membership
comparison. Grounded: local wiki/research and the code's approval, reservation,
relay and resume paths; general-book KB cite: null for these exact pinned CLI
semantics (no KB model inference requested). Relevant existing proofs are
`test_approval_hash_and_pending_scope_precede_any_request`,
`test_graph_doubled_reservation_precedes_effect_and_release_follows_usage`, and
`test_graph_live_dispatch_receipt_is_durable_before_effect_and_survives_crash`.
Relay wire proofs remain blocked on the sandbox's socket permission.

Final offline checks also pass: both prepared command arguments match the
approval record, all shell blocks parse with `bash -n`, document links resolve,
the installed CLI matches its profile hash, historical scope bytes and pinned
graph code are unchanged, and the production run/database paths do not exist.
`git diff --check` passes.
