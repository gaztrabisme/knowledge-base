# P6q — per-unit reservations and C078 text absence

Owner: coordinator / Gary. Date: 2026-10-20. Workspace:
`/Users/GaryT/Documents/Work/tools/knowledge-base-wt/P6g`, branch `unit/fp-P6g`,
base commit `383646d`. Changes remain uncommitted. No cloud model request,
production re-extraction, production graph build or main-checkout write.

## Reservations and frozen job

The same **188 units / 10 books / 215,505 M3 source tokens** are refrozen under
v5, with the same **2,155,532** remaining provider-token cap. The quote-strict
prompt, model, CLI binary, tokenizer, timeout and transport environment remain
pinned. Historical v3/v4 profiles, scopes and approvals remain byte-preserved;
v4's exact package assets are archived for explicit historical audits.

For each unit, the admitted bound is canonical UTF-8 system/messages bytes plus
**50,000 bytes**: 3,210 bytes of measured CLI overhead + 46,790 bytes of margin.
The policy takes one byte per provider-token upper-bound unit; this is a
conservative byte policy, not a new measurement of Anthropic tokenization.

- Input bounds: **54,459–61,999**.
- Per-invocation reservation: `2 * (unit_bound + 64,000)`, **236,918–251,998** tokens.
- Frozen-order scenario at 6,400 actual tokens per unit: **188/188 fit**,
  **1,203,200 charged**, **952,332 remaining**. Maximum prior usage plus next
  reservation is **1,437,176**, below the cap. This is a forecast based on the
  observed average, not a promise that future requests will have that usage.

The scope records every unit's admission separately, without changing frozen
unit identities or omissions. Execution reopens every original and recomputes
those admissions before creating output. Each invocation durably reserves its
own bound before any effect. The relay applies the same bound to every full wire
body, including continuations, and admits at most two dispatches. A refusal
latches HTTP 400. The receipt auditor checks both dispatch bodies and input usage
against this unit's bound and verifies reservation/admission consistency.

Only recorded known usage releases unused reservation. Unknown usage retains the
entire unit reservation and stops. Transport/guard errors make partial usage
unknown. A crash retains the durable reservation and blocks automatic retry.
The job stops when the remainder cannot cover the **next unit's** reservation;
it does not skip ahead. An incomplete retry cannot be built.

The offline sizing proof runs the actual `run` and `audit_run` functions with the
real frozen originals and a no-I/O fake executor returning exactly 6,400 tokens
per unit. It is not production extraction. [P6q-sizing.json](P6q-sizing.json)
records the result and each unit's reservation.

## Approved C078 absence rule

Authority: Gary's 2026-10-20 “Graph review, absence rule, re-extraction” decision
in `pi-mind/wiki/decisions.md` (read from the source of record) and the Unit P6q
instruction. A no-support label requires independent review of the text of
**every required passage**, exact content hashes and distinct checker identity.
A graph miss or string search alone supplies no label.

`accept.C078_STANDING_GAPS` enumerates the six exact standing omission strings:
image/audio/video unavailable; archive/parse completeness not found; preserved
chunking defects; historical truncation extent/exact-quote checks not found.
They are copied into `case_result.stated_limits` while the full processing
certificate remains intact. The final gate recomputes the case result and refuses
missing/changed limits. Extra omissions, processing errors, profile mismatches,
pending semantic review and missing/locked/failed/skipped/truncated/pending units
still make absence unknown. Incomplete cases still use in-memory
`ledger_overrides`; stored ledger states are unchanged.

This rule is implemented in the C078 original-text review path shared by
`accept.py` and `graph_c078.py`. General graph-tool coverage remains conservative;
the independent C078 text-review gate is the authority for these labels. Review
packets and final synthetic fixtures retain limits. No real source label or
production review was fabricated here.

## Verification and decisions

Pattern: coordinator-direct with artifact checks. The reservation/receipt/profile
changes share interfaces and do not benefit from concurrent writers. Grounding:
whole local knowledge-base/wiki text search found the P6 project records;
general-book cite is null for these exact accounting/approval semantics. Reused
`EvidenceReader`, pre-check, relay, durable receipt writer, auditor and C078
original-text review harness. No new dependency.

Applicable effect/crash invariants and proving tests:

- Scope identity: frozen hash/profile/admission equality before effects;
  `test_graph_v5_reopened_text_must_match_frozen_unit_bound_before_output`.
- Effect durability and token units: fsynced per-unit reservation before dispatch,
  usage persisted before release;
  `test_graph_v5_reserves_each_admitted_unit_before_effect_and_releases_after_receipt`.
- Crash/unknown failure state: unresolved reservation cannot automatically retry;
  existing crash, unknown-usage and durable-dispatch tests now run under v5.
- Reachable next-unit guard:
  `test_graph_v5_cap_uses_the_next_unit_reservation_without_skipping_it`.
- Continuation byte guard: real pinned CLI / local fake-provider larger-body probe;
  equality and latching are also tested by the wire-level relay tests.

Test-first reproduction: new regressions observed the old 2,128,000 reserve
instead of 234,280 on the synthetic source; no unit limit was passed to the
relay; admission/wire/input-usage tampering passed the old audit. The new C078
standing-limit symbol/behavior was absent. Initial result: 7 failures / 1 pass.
Those regressions now pass. The first integrated run exposed ten retry-fixture
errors from v3's legacy prompt field; fixtures were updated with the historical
fallback and targeted retry/C078 tests passed (20).

Required command:

```sh
UV_CACHE_DIR=/private/tmp/p6q-uv-cache UV_OFFLINE=1 uv run pytest -q tests -k graph
```

Result: **93 passed / 236 deselected / 5 deprecation warnings**, exit **0**,
70.19 seconds. [Full test output](P6q-graph-tests.txt). The diff and intrinsic
checks were reviewed locally. Independent model-based code review was not run
under the no-cloud constraint; this is uncommitted internal preparation, not
production semantic acceptance. All fake reviewers in tests are local Python
processes. No cloud model request was made.

## Exact hashes and delegated approval

Approver: **coordinator on Gary's delegation**, recorded in [P6q-approval.json](P6q-approval.json). New approval supersedes the v4 scope for this prepared retry, without changing its membership or cap.

| Artifact | SHA-256 |
| --- | --- |
| Profile v5 | `c374ca2bbbb267cf8c8064d1f205c1ea5a054d3053b99355469db0fca260c52b` |
| Selection v5 | `0d57c80c7f9d7ed6f57329e9e43356d788a48e041f906f6e8decbf7c7e562117` |
| Scope v5 | `fea96d9f4e0a13f0313ffaa0ec26b6fb0c5147b55f8f822724ed21bb0a5a70ed` |
| Approval | `a00a7d3851f013e87da31d001764dc0ec4bf90047b708238cafaf1bcaf3262e7` |
| Dispatch checks | `4c935b5b3534d37ed8d310cf2886e9408e68e25ca273b2118ffc6b1f09ba7051` |
| V4 source archive | `6011d6b5ba39a4bab33582a306d2cf3c912a10e2874ac1bdd682082acbe9880f` |

The scope freezer exited 0, with no pending prerequisites. The same exact units, source identities, source revisions, locators, content hashes, source-token counts and omissions match v4. The v4 scope remains `c4b5db225a96b6eca1c3b0d53daf59b4680d171689c60e9662ac5620a39fa8c5`; the original v3 approval remains `bac9e15b66bb6500be3e8806657c619118dae720cd552741b383628aaef8fecf`.

## Ten-scenario fake-provider table, plus continuation probes

Pinned real CLI; local fake provider and local refusal-only proxies; no external forwarding. Auth shape is subscription bearer with no API-key header. No request bodies, authentication values or raw CLI logs are retained. Synthetic admitted bound: **53,182 bytes**, reserve **234,364 tokens**; the production scope has the larger per-unit range above.

| Original scenario | Provider dispatches | Relay attempts | Result |
| --- | ---: | ---: | --- |
| normal | 1 | 1 | success |
| 429 | 1 | 1 | rate_limited |
| 529 | 1 | 1 | transport_error |
| disconnect_before_headers | 1 | 1 | transport_error |
| disconnect_after_headers | 1 | 1 | transport_error |
| timeout | 1 | 1 | timeout |
| malformed_body | 1 | 1 | transport_error |
| max_tokens | 2 | 2 | success |
| thinking_only | 2 | 2 | success |
| over_bound_input | 0 | 0 | input_bound_rejected |

| Additional probe | Provider dispatches | Relay attempts | Result |
| --- | ---: | ---: | --- |
| repeated_output_limit | 2 | 3 | dispatch_limit_rejected |
| larger_continuation | 1 | 2 | input_bound_rejected |

**PASS: all 12 probes, 14 total upstream dispatches.** Every admitted invocation has at most two dispatches. Oversized input launches no CLI and sends zero. The larger continuation is **65,960 bytes**, below the old 1M ceiling but above its **53,182-byte** unit bound; it is refused before forwarding. Repeated output limits reach two dispatches and the third attempt is refused. Both guards latch HTTP 400, the CLI exits 1 without retrying the refusal, and partial usage is marked unknown. Production timeout remains **300 seconds**; measured **300.906 seconds**, one dispatch.

The verifier was also exercised with deliberately false flat-reservation, under-bound continuation and missing-case metadata; all three were rejected. [Checks](P6q-dispatch-checks.json), [sanitized evidence](P6q-dispatch-evidence.json), [provider metadata log](P6q-dispatch-provider.jsonl).

## Reproduce the offline preparation

All outputs are exclusive: preserve the frozen artifacts; use a fresh workspace for a rerun.

```sh
UV_CACHE_DIR=/private/tmp/p6q-uv-cache UV_OFFLINE=1 uv run python -B scripts/fp/freeze_graph_profile.py \
  --cli /Users/GaryT/.local/bin/claude \
  --tokenizer /Users/GaryT/Documents/Work/tools/kbu-2026-10-07/M3/tokenizer/tokenizer.json

UV_CACHE_DIR=/private/tmp/p6q-uv-cache UV_OFFLINE=1 uv run python -B scripts/fp/probe_p6q_dispatch.py \
  --prefix research/FP/units/P6q-dispatch

UV_CACHE_DIR=/private/tmp/p6q-uv-cache UV_OFFLINE=1 uv run python -B scripts/fp/prepare_p6q_scope.py \
  --catalog /Users/GaryT/Documents/Work/tools/knowledge-base/data/fp/catalog.sqlite \
  --tokenizer /Users/GaryT/Documents/Work/tools/kbu-2026-10-07/M3/tokenizer/tokenizer.json
```

All exited 0. The preparation generator verifies the full dispatch table, freezes catalog admissions, runs/audits the fake sizing job, and then records the exact delegated approval.

## Future extraction and build commands — prepared, not run

```sh
cd /Users/GaryT/Documents/Work/tools/knowledge-base-wt/P6g
FP_GRAPH_PYTHON="$PWD/.venv/bin/python" bash scripts/fp/extract-graph.sh \
  --scope research/FP/units/P6q-scope-v5.md \
  --approved-scope fea96d9f4e0a13f0313ffaa0ec26b6fb0c5147b55f8f822724ed21bb0a5a70ed \
  --catalog /Users/GaryT/Documents/Work/tools/knowledge-base/data/fp/catalog.sqlite \
  --output "$PWD/data/fp/graph/P6q-v5/run"
```

Build only after this run is complete and audited. The original run remains read-only input; create a new graph generation.

```sh
UV_CACHE_DIR=/private/tmp/p6q-uv-cache UV_OFFLINE=1 uv run python -B -m knowledge_base.graph.cli \
  --catalog /Users/GaryT/Documents/Work/tools/knowledge-base/data/fp/catalog.sqlite \
  build \
  --scope research/FP/units/P6-scope-v3-attested.md \
  --approved-scope bac9e15b66bb6500be3e8806657c619118dae720cd552741b383628aaef8fecf \
  --run "$PWD/data/fp/graph/P6n-v3/run" \
  --scope research/FP/units/P6q-scope-v5.md \
  --approved-scope fea96d9f4e0a13f0313ffaa0ec26b6fb0c5147b55f8f822724ed21bb0a5a70ed \
  --run "$PWD/data/fp/graph/P6q-v5/run" \
  --database "$PWD/data/fp/graph/P6q-v5/graph.duckdb"
```

Expected complete two-run build: 631 units / 819 extraction records; 188 original records linked to replacements while preserving every old raw output. Assertions still need semantic review. Cap/unknown/transport stops require coordinator reconciliation and a separately frozen remaining job; no automatic retry or cap expansion.

Final verification: [P6q-final-checks.json](P6q-final-checks.json) records PASS for scope/profile/approval bindings, exact 188-unit preservation, all historical profile/scope/prompt bytes, unchanged base graph/run hashes, the original v3 run audit (3,986,330 charged), command syntax, and absent production output. [P6q-sha256.txt](P6q-sha256.txt) lists final artifact hashes. `git diff --check` passes.
