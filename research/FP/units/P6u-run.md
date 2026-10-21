# P6u — C078 evidence packets, prompt cap and read-only resume

Owner: Gary / coordinator. Checked: 2026-10-21. Worktree:
`/Users/GaryT/Documents/Work/tools/knowledge-base-wt/P6g`, branch `unit/fp-P6g`.
Changes are uncommitted. No model call, main-checkout write, graph/catalog write,
or change to `data/fp/graph/P6t/c078-live` was made.

## Result and gate rules

Supported cases now supply only the full original unit containing the accepted
assertion's exact evidence span, with its frozen scope notes. The assertion schema
has one `unit_id` / character span per assertion. Request scope membership,
processing certificate, omissions, conditions, endpoints and hashes are preserved.
No-support and incomplete packets still include every required original in full.
New absence selection prefers few required units, then few pending assertions;
resume retains eligible prior absence requests in their original order. All 12
prior no-support cases (one or two passages) and their incomplete twins are
unchanged, including their case IDs, requests and original-text checks.

This is permitted by the existing gate. `knowledge_base/graph/accept.py:c078`
requires `set(checks) <= set(cert['required_units'])`, and separately requires
`set(case['original_text_checks']) == set(cert['required_units'])` for no-support.
Known-present requires catalog evidence. `OPERATIONS.md`, “C078 source-label gate
and acceptance”, likewise says “No-support checks must cover every required
original, not merely graph output.” The gate, ontology, ledger and frozen scopes
are unchanged. The shared reviewer instructions now distinguish supported
evidence originals from whole-scope no-support/incomplete originals.

`--max-prompt-bytes` defaults to **120,000 UTF-8 bytes** of the actual serialized
JSON prompt, including instructions and schema. Selection records oversized
proposals as blocked with their request, case type, passage count and measured
bytes, then tries another eligible candidate of that type. A negative/incomplete
pair is selected only if both full-scope prompts fit; exhausted pools report
shortfalls. The runner also checks every actual initial, repair and reconciliation
prompt before reserving tokens or launching a subprocess. A follow-up that grows
past the cap stops with `prompt-size-stop`, remains undecided, and is never sent.

Each call reserves **ceil(prompt UTF-8 bytes / 2) + 12,000 CLI overhead + 64,000
output tokens**, or a larger explicit `--call-token-reserve` floor. Reservations
are durably recorded before invocation, including `prompt_bytes` and
`tokens_reserved`. Known usage replaces the reservation; unknown usage retains
it and stops. This is the requested conservative planning policy, not a provider
tokenizer or enforced upstream output envelope.

## Budget and recovery

The approved cap is **6,000,000 tokens**. Prerequisite review spent **568,020**;
the stopped C078 run spent **717,674** = **190,832** for calls 00000–00007 plus
**526,842** for call 00008. Total spent is **1,285,694**, leaving **4,714,306**.
The runner carries all prior C078 spending, so its cumulative `--max-tokens` must
be **5,431,980** = 6,000,000 − 568,020, rather than resetting its cap to the remaining
balance. It starts with 717,674 already charged.

The read-only resume verifies packet bindings, known usage and raw answer hashes.
It reuses the eight decided calls and the four accepted decisions byte-for-byte
except for resolving call artifact paths. The known-usage, reservation-exceeded
call for case 05 remains in the ledger with its full cost and `reusable: false`;
its old prompt/answer are never used to review the resized packet. Its historical
packet hash and raw usage remain verifiable even though the pending packet changed.
Unknown usage, uncertain calls and changed decided packets remain unresumable.
Subsequent output chains preserve this accounting. New live calls start at 00009.

## Real-graph dry run — no model call

Output: `data/fp/graph/P6u/c078-resume-dry-run-final/`.
The real graph, both frozen input scopes and the existing source catalog were
opened read-only. A subprocess guard raised on any attempted reviewer launch.
Result: **dry-run**, **zero new calls**, **8 reused calls**, **1 historical cost-only
call**, **4 inherited decisions**, **32 pending cases**, **12/12/12 selected**,
**zero size blocks**, and **zero pending assertion-review prerequisites**.
The dry-run ledger contains the nine historical calls; no new `calls/` directory
was created. Hashes confirm all prior-run files, the graph and catalog are unchanged.

The largest selected prompt is **42,662 bytes**, below 120,000. Case 05 fell from
188 passages to one, and is **41,090 UTF-8 bytes**. The stopped prompt currently
on disk measures **1,317,488 UTF-8 bytes** (reported incident size: 1,230,941);
this record uses `len(path.read_bytes())` for the cap instrument. The original
code also proposed 276 and 182 passages for cases 09 and 10; both now contain one.

Planning with the requested **8,000 input + 4,000 output = 12,000 tokens per
small-packet call**: **32 cases × 2 reviewers = 64 initial calls**, approximately
**768,000 tokens**. The bounded repair/reconciliation policy permits up to
**256 further calls**, approximately **3,072,000 tokens** at that same assumption.
These estimates exclude extra CLI context/reasoning and larger follow-up prompts;
they are not bounds. Admission always uses actual prompt bytes and the remaining
approved token budget. Initial planning total including past spending is
**2,053,694 tokens**.

[Dry-run measurements and estimate](P6u-dry-run.json) ·
[Hash and packet checks](P6u-checks.json).

| Case | Passages | Initial prompt UTF-8 bytes | State |
| --- | ---: | ---: | --- |
| known-present-01 | 1 | 17,956 | reused |
| known-present-02 | 1 | 16,446 | reused |
| known-present-03 | 1 | 18,293 | reused |
| known-present-04 | 1 | 20,232 | reused |
| known-present-05 | 1 | 41,090 | pending |
| known-present-06 | 1 | 16,466 | pending |
| known-present-07 | 1 | 17,262 | pending |
| known-present-08 | 1 | 17,896 | pending |
| known-present-09 | 1 | 42,662 | pending |
| known-present-10 | 1 | 30,694 | pending |
| known-present-11 | 1 | 17,744 | pending |
| known-present-12 | 1 | 19,257 | pending |
| no-support-01 | 1 | 14,872 | pending |
| no-support-02 | 1 | 17,140 | pending |
| no-support-03 | 1 | 16,322 | pending |
| no-support-04 | 1 | 15,568 | pending |
| no-support-05 | 1 | 14,747 | pending |
| no-support-06 | 1 | 14,693 | pending |
| no-support-07 | 1 | 17,375 | pending |
| no-support-08 | 1 | 14,903 | pending |
| no-support-09 | 1 | 15,715 | pending |
| no-support-10 | 1 | 15,698 | pending |
| no-support-11 | 2 | 21,331 | pending |
| no-support-12 | 2 | 25,242 | pending |
| incomplete-01 | 1 | 14,970 | pending |
| incomplete-02 | 1 | 17,217 | pending |
| incomplete-03 | 1 | 16,399 | pending |
| incomplete-04 | 1 | 15,664 | pending |
| incomplete-05 | 1 | 14,847 | pending |
| incomplete-06 | 1 | 14,769 | pending |
| incomplete-07 | 1 | 17,464 | pending |
| incomplete-08 | 1 | 14,986 | pending |
| incomplete-09 | 1 | 15,789 | pending |
| incomplete-10 | 1 | 15,775 | pending |
| incomplete-11 | 2 | 21,424 | pending |
| incomplete-12 | 2 | 25,332 | pending |

The bytes above describe the current generated initial prompts. The first four
cases use their original reviewed packets and inherited decisions; no new prompts
are dispatched for them. Every supported packet has just its accepted assertion's
evidence unit; both other populations preserve their full required-unit sets.

## Exact resume command — prepared, not executed live

Run from this worktree. The output must be fresh. This command would invoke
reviewers; only its `--dry-run` form was exercised for this unit.

```sh
cd /Users/GaryT/Documents/Work/tools/knowledge-base-wt/P6g
UV_CACHE_DIR=/private/tmp/p6t-uv-cache UV_OFFLINE=1 uv run python -B scripts/fp/graph_c078.py \
  --database data/fp/graph/P6q-v5/graph.duckdb \
  --scope research/FP/units/P6-scope-v3-attested.md \
  --approved-scope bac9e15b66bb6500be3e8806657c619118dae720cd552741b383628aaef8fecf \
  --scope research/FP/units/P6q-scope-v5.md \
  --approved-scope fea96d9f4e0a13f0313ffaa0ec26b6fb0c5147b55f8f822724ed21bb0a5a70ed \
  --catalog /Users/GaryT/Documents/Work/tools/knowledge-base/data/fp/catalog.sqlite \
  --resume-from data/fp/graph/P6t/c078-live \
  --output data/fp/graph/P6u/c078-live \
  --review-prerequisites data/fp/graph/P6u/c078-live/review-prerequisites.json \
  --max-prompt-bytes 120000 --max-calls 288 --max-tokens 5431980 --timeout 600
```

To repeat the no-call check, add `--dry-run` and use a fresh output, for example
`data/fp/graph/P6u/c078-resume-dry-run-next`, with its prerequisite path under that
same directory. Defaults preserve the original Fable/Astra reviewer identities,
commands and blind two-reviewer protocol. Actual fixture publication still
requires all 36 accepted dual labels and the unchanged C078 gate.

## Verification and key decisions

Applied the dev skill. Pattern: probe first, then coordinator-direct. This is a
focused defect correction with explicit acceptance criteria; no delegation or
model-based independent review was used under the user's no-model instruction.
Independent semantic/model review is deferred; the local Python fake reviewers
are protocol test instruments and supply no real source labels.

Grounding: local KB/wiki text search for C078, originals, semantic review and
resume found `knowledge_base/graph/OPERATIONS.md`, `accept.py`, and the P6o/P6t
records. General-book cite is null for this repository-specific gate. Reused the
existing scope binder, original reader, graph coverage, packet hashing and runner;
no new dependency. Original-code reproduction showed 188/276/182-passage supported
packets. Four initial P6u tests then failed for the intended missing behaviors.

Seven new regression cases cover evidence-only originals with full scope notes,
UTF-8 size blocks and reselection, exact reserve sizing, initial and follow-up caps,
small-scope preference, retained absence selection, decided-call reuse, historical
known overspend and chained resume without mutating the source run. Existing tests
retain crash-after-reservation and unknown-usage stops, quote/hash validation,
blind repair and reconciliation, and changed-decided-packet refusal. The two-unit
C078 regression now sends evidence-only positive packets and full-scope negatives
through `run_fixtures` and the unchanged authoritative gate.

Key invariants: reviewer effects occur only after size/budget admission and durable
reservation (`test_graph_review_prompt_reservation_and_utf8_cap_never_launches`,
`test_graph_review_zero_budget_and_durable_admission`); crash/resume retains known
spending and never retries uncertain effects
(`test_graph_review_resume_reuses_decisions_accounts_changed_known_oversize_call`,
`test_graph_review_resume_refuses_uncertain_call`). Measurement units are UTF-8
bytes for admission and summed reported input/cache/output tokens for spending.

Required acceptance command:

```sh
UV_CACHE_DIR=/private/tmp/p6t-uv-cache UV_OFFLINE=1 uv run pytest -q tests -k graph
```

Final result: **137 passed / 236 deselected / 5 warnings / 8 setup errors**, exit
**1**, in **132.18 seconds**. [Full output](P6u-graph-tests.txt). All seven new
P6u regression cases and the extended two-unit authoritative-gate check passed.
No test assertion failed. The eight unchanged relay tests cannot start because
`ThreadingHTTPServer(('127.0.0.1', 0), Handler)` fails at `socket.bind` with
`PermissionError: [Errno 1] Operation not permitted`. The same eight errors are
recorded in `P6t-graph-tests.txt`; the relay implementation and tests are unchanged.
No tests were skipped, mocked around the bind restriction, or weakened.

**The requested all-green acceptance gate remains blocked by this sandbox's
loopback restriction.** Rerun the exact command above where loopback binding is
allowed. The final code and artifacts remain uncommitted. `git diff --check`
passes. The graph, source catalog and all **116 prior-run files** are unchanged;
the no-call resume and budget/packet checks pass. No live continuation or real
fixture publication was performed.
