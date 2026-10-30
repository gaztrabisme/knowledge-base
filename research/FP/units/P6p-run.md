# P6p — frozen quote-strict retry and two-run build handoff

Owner: coordinator / Gary. Date: 2026-10-20. Workspace:
`/Users/GaryT/Documents/Work/tools/knowledge-base-wt/P6g`, branch `unit/fp-P6g`,
base commit `0a17a54`. **Prepared only. No cloud model request, production
extraction or production graph build was made in P6p. Changes are uncommitted.**

## Frozen job and delegated approval

Approver: **coordinator on Gary's delegation**. Authority: Gary's Unit P6p
instruction and `/Users/GaryT/Documents/Work/tools/pi-mind/wiki/decisions.md`,
2026-10-20, “Graph review, absence rule, re-extraction”.

- Selection: [P6p-selection-v4.json](P6p-selection-v4.json), SHA-256
  `7ce01a99ce507369dd1e9f087ee1c3bdb602e253f453f899eb12a0246179d74d`.
- Scope: [P6p-scope-v4.md](P6p-scope-v4.md), approved SHA-256
  `c4b5db225a96b6eca1c3b0d53daf59b4680d171689c60e9662ac5620a39fa8c5`.
- Profile: [profile-v4.json](../../../knowledge_base/graph/profile-v4.json), SHA-256
  `eb3a5c6d71e7678f1d3960fa9857b285a77d2e3f664942f31befcc9203a26086`.
- Machine-readable approval: [P6p-approval.json](P6p-approval.json).

The job contains **188 units / 10 books / 215,505 frozen M3 source tokens**.
The cap is fixed at **2,155,532 provider tokens**:
`6,141,862 - 3,986,330`. Input, cache input and output all count. The previous
job is complete with 631 returned units; its charged total is verified from its
audited receipts. The freezer exited **0**, printed the approved scope hash
above, and produced no pending prerequisites. Ready-scope/profile checks pass.

Selection uses exact error-array equality, rather than a substring search:

```sql
SELECT unit_id, errors
FROM extractions
WHERE status = 'quarantined';
-- Keep rows where json.loads(errors) == ['non-exact quotation'].
```

Exactly 188 rows have that sole reason. The other eight have unresolved endpoint
errors; four of those also contain a non-exact-quotation error and remain excluded.
All 188 IDs, locators, revisions, content hashes, source-token counts and omissions
are listed in the selection in original frozen-unit order. No neighboring units
or whole-book expansion is inferred. The selection also records hashes of the
base scope, run ledger and graph used to derive it:

| Base artifact | SHA-256 |
| --- | --- |
| `P6-scope-v3-attested.md` | `bac9e15b66bb6500be3e8806657c619118dae720cd552741b383628aaef8fecf` |
| `data/fp/graph/P6n-v3/run/run.json` | `6082fda28bfdf2ff7d3ddb495c9e5cb89409763852e5f2fb57f5d9e9feba86d6` |
| `data/fp/graph/P6n-v3/graph.duckdb` | `97a906dde118473d9c9d4650c6e84c1ce7d269b83a7104089bb87b6d0ba9d4b8` |

## Prompt and transport pins

[prompt-quote-strict.txt](../../../knowledge_base/graph/vendor/prompt-quote-strict.txt)
is **3,005 UTF-8 bytes**, SHA-256
`6d3c43e7ca301bea819d095b590d84fbe4022169ae998b1f2c7873fe5a1a31b7`.
It starts with every byte of the unchanged M3 `vendor/prompt.txt` and appends:

> Quote-strict rule: copy each evidence span character-for-character from the source.
> Never paraphrase, shorten, or fix it. If no exact span supports a relation, omit
> the relation.

V4 changes the prompt/version and pins the updated build/freezer code. Every
other v3 profile setting is identical, including model, CLI, adapter, validator,
tokenizer, calibration, timeout, environment controls, **at most two dispatches
per invocation**, **2,128,000 reservation**, and canonical UTF-8 input pre-check
with 50,000-byte CLI allowance. The unchanged relay checks every full wire body
against 1,000,000 bytes and every request's `max_tokens` against 64,000. These
byte bounds are not a new provider-tokenizer measurement. The coordinator
transport attestation is inherited from the same pinned v3 transport and CLI;
no fresh live attestation or quality claim is made for the new prompt.

Historical v3 profile/scope bytes are preserved. All v3 pinned source assets
are retained in `knowledge_base/graph/profile-v3-assets.zip` (35,256 bytes,
SHA-256 `f7d13076afd52a1ec9853bc8c291993123438f9197d854fd9d1b115f6dd14366`).
Historical audits check each archived member against the original v3 manifest;
v4 verifies current package bytes separately. `verify_profile(..., historical=True)`
and `audit_run(..., historical=True)` are explicit offline paths. New extraction
under v3 is refused by this updated runtime; the complete historical job needs
no further requests.

## Offline preparation performed

From the workspace root, these commands created the final artifacts. Each
freezer refuses an existing output; preserve the frozen files and their hashes.

```sh
UV_CACHE_DIR=/private/tmp/p6p-uv-cache UV_OFFLINE=1 uv run python -B scripts/fp/freeze_graph_profile.py \
  --cli /Users/GaryT/.local/bin/claude \
  --tokenizer /Users/GaryT/Documents/Work/tools/kbu-2026-10-07/M3/tokenizer/tokenizer.json

UV_CACHE_DIR=/private/tmp/p6p-uv-cache UV_OFFLINE=1 uv run python -B -m knowledge_base.graph.retry \
  --database data/fp/graph/P6n-v3/graph.duckdb \
  --scope research/FP/units/P6-scope-v3-attested.md \
  --approved-scope bac9e15b66bb6500be3e8806657c619118dae720cd552741b383628aaef8fecf \
  --run data/fp/graph/P6n-v3/run \
  --output research/FP/units/P6p-selection-v4.json

UV_CACHE_DIR=/private/tmp/p6p-uv-cache UV_OFFLINE=1 uv run python -B -m knowledge_base.graph.scope \
  --selection research/FP/units/P6p-selection-v4.json \
  --output research/FP/units/P6p-scope-v4.md \
  --tokenizer /Users/GaryT/Documents/Work/tools/kbu-2026-10-07/M3/tokenizer/tokenizer.json \
  --catalog /Users/GaryT/Documents/Work/tools/knowledge-base/data/fp/catalog.sqlite \
  --profile profile-v4.json
```

All three commands exited 0. Profile and selection hashes are recorded above;
the scope command printed:

```text
c4b5db225a96b6eca1c3b0d53daf59b4680d171689c60e9662ac5620a39fa8c5
```

The calibration forecasts 725,764 input + 595,896 output tokens, with a
3,780,075-token recommendation including headroom/reservation. That forecast
does not enlarge the fixed approval. Only **27,532 tokens** may already be
charged when admitting another full invocation:
`2,155,532 - 2,128,000`. Consequently this job will likely stop well before all
188 units return, even if actual aggregate usage could otherwise fit the cap.
The prepared job promises the frozen membership and guard, not completion of
all units under that reservation policy.

## Exact extraction command — prepared, not run

```sh
cd /Users/GaryT/Documents/Work/tools/knowledge-base-wt/P6g
FP_GRAPH_PYTHON="$PWD/.venv/bin/python" bash scripts/fp/extract-graph.sh \
  --scope research/FP/units/P6p-scope-v4.md \
  --approved-scope c4b5db225a96b6eca1c3b0d53daf59b4680d171689c60e9662ac5620a39fa8c5 \
  --catalog /Users/GaryT/Documents/Work/tools/knowledge-base/data/fp/catalog.sqlite \
  --output "$PWD/data/fp/graph/P6p-v4/run"
```

Outputs: private `run.json`, `raw-N.txt`, `usage-N.json` and `.lock` under that
new run directory. The ledger binds the exact approval/profile, raw and usage
hashes, charged tokens, reservations and relay dispatch records. Production
`data/fp/graph/P6p-v4/` does not exist at preparation completion.

## Exact two-run build command — prepared, not run

Run only after the retry exits 0 with `state: complete` and both runs pass audit.
Repeat the three flags in matching original-then-retry order:

```sh
cd /Users/GaryT/Documents/Work/tools/knowledge-base-wt/P6g
UV_CACHE_DIR=/private/tmp/p6p-uv-cache UV_OFFLINE=1 uv run python -B -m knowledge_base.graph.cli \
  --catalog /Users/GaryT/Documents/Work/tools/knowledge-base/data/fp/catalog.sqlite \
  build \
  --scope research/FP/units/P6-scope-v3-attested.md \
  --approved-scope bac9e15b66bb6500be3e8806657c619118dae720cd552741b383628aaef8fecf \
  --run "$PWD/data/fp/graph/P6n-v3/run" \
  --scope research/FP/units/P6p-scope-v4.md \
  --approved-scope c4b5db225a96b6eca1c3b0d53daf59b4680d171689c60e9662ac5620a39fa8c5 \
  --run "$PWD/data/fp/graph/P6p-v4/run" \
  --database "$PWD/data/fp/graph/P6p-v4/graph.duckdb"
```

The offline builder audits both runs before staging and recomputes the exact
quote-only membership from the original raw outputs and catalog text. It checks
unchanged unit/source identities, parent approval/run provenance and remaining
budget. It stages at `graph.duckdb.building` and exclusively publishes a new
`graph.duckdb`; an existing output or staging database is refused. It never opens
the P6n database for writing and rebuilds from the two run directories.

Expected result after a complete retry: **631 units / 819 extraction records**,
with 188 original records linked through `extractions.superseded_by` to their
replacement records. Old raw outputs, IDs, profiles, quarantine status and
errors remain recorded. The other 443 units retain their original extractions,
including all eight endpoint failures. A new failure replaces the old failure
and remains quarantined; it cannot fall back to an old answer. Current unit state,
errors and profile describe the replacement. `graph_meta.build_runs` binds both
approvals, profiles, ledger hashes and charged totals; `graph_meta.profiles`
registers both extraction profiles without relabeling v3 outputs as v4.

The graph generation uses the new snapshot/profile while each extraction and
assertion keeps its actual profile. Original full-scope/subscope membership and
the retry scope are registered. Mixed-profile quote checks and coverage account
for both registered profiles. All newly built assertions start pending review;
no semantic reviews are copied or manufactured. Successful build stdout remains:

```text
Graph built; semantic review remains separate. No pending assertion is trusted.
```

## Stop and recovery rules

| Condition | Observable result / action |
| --- | --- |
| Every selected unit returned with known usage and valid transport | `state: complete`, exit 0; audit before offline build. This does not imply semantic acceptance or a valid extraction from every response. |
| Charged total plus 2,128,000 exceeds 2,155,532 | `state: token-cap-stop`, exit 2; no next invocation. Unattempted IDs remain pending. The two-run builder refuses this incomplete run. |
| Unknown usage, unexpected model, wire/input guard error, transport error, unknown/zero/over-two dispatch count, envelope breach | `state: usage-or-transport-stop`, exit 2; preserve all receipts. Unknown usage and transport/guard errors retain the reservation. |
| Crash after reservation or dispatch admission | Durable reserved/unknown row; re-entry refuses with `unresolved request reservation; coordinator reconciliation required, no automatic retry`. |
| Changed approval, scope, code/profile, catalog content, tampered receipt, or mismatched base provenance | Nonzero error; no automatic approval transfer or graph publication. |
| Existing output or `.building` database | Refuse; inspect it before any coordinator cleanup. No database overwrite. |

Resume only the identical command/output directory while the ledger is `running`
and every recorded unit is returned with known usage and passes audit. A complete
run is re-audited and returns without more requests. Never erase receipts, switch
directories, automatically retry an uncertain invocation, reduce the reservation
or raise the cap to continue. A stopped job needs separate coordinator
reconciliation and an explicitly frozen/approved remaining scope and budget.
This unit authorizes no additional reservation allowance outside the total.

## Verification and decisions

Pattern: coordinator-direct with intrinsic artifact checks. Grounding: the local
P6n/P6o records, Gary's dated decision, frozen profiles, read-only graph and audited
receipts. General-book KB cite: null for these exact project-specific profile,
receipt and quarantine semantics; no KB model inference was used. The existing
reader, validator, relay, reservation loop and receipt auditor are reused.

New tests use a fake provider or fake receipts only. They cover the 188/8 split
(including mixed errors), exact command flag ordering, both profiles, all old raw
outputs, failed replacement, single-run compatibility, input/provenance tampering,
incomplete-run refusal, fixed cap, quote-strict prompt dispatch and cap-stop
admission. Existing crash/resume and live loopback wire tests exercise the
unchanged transport. No additional model-based review was requested under the
no-cloud constraint; the source diff and output invariants were checked locally.

```sh
UV_CACHE_DIR=/private/tmp/p6p-uv-cache UV_OFFLINE=1 uv run pytest -q tests -k graph
```

Result: **83 passed / 236 deselected / 5 deprecation warnings**, exit **0**,
64.93 seconds. Full output is recorded in [P6p-graph-tests.txt](P6p-graph-tests.txt). Final
preparation checks also verify approval/scope/profile/prompt hashes, all 188 IDs
against the real graph, unchanged v3 artifacts and base graph/run, command syntax,
no production P6p output, and `git diff --check`.
