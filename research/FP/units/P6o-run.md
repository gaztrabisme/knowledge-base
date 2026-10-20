# P6o — semantic review and C078 harness handoff

## P6s update — bounded schema repair and read-only resume (2026-10-21)

Owner: coordinator / Gary. Worktree: `unit/fp-P6g`. **No model call was made
in P6s. Changes remain uncommitted; the main checkout was not written.**
This section supersedes the historical stop-on-invalid and no-resume behavior
below. Independent model code review remains **DEFERRED** under the explicit
no-model-call constraint; fake reviewers and coordinator inspection do not
satisfy that judgment gate.

The preserved `data/fp/graph/P6r/review-spread-60-live` has five calls charged
at **121,705 tokens**, one rejected decision after unreconciled disagreement,
and 59 pending packets. Its fifth call is marked `invalid-review` with
`review evidence does not reopen exactly`; the answer also prefixes its
applicability with `unreviewed; source revision `. The old validator did not
enforce applicability provenance. The exact-evidence failure was independently
reproduced by validating that saved answer against its saved packet. Before
implementation the existing fake-schema regression reproduced the old immediate
`invalid-review-stop`; new regressions failed on missing repair/resume behavior
and acceptance of prefixed applicability.

Key decisions:

- Grounding: repository-wide KB/wiki search for semantic review, invalid-review,
  C078 and resume found `knowledge_base/graph/OPERATIONS.md`, the P6o/P6r records,
  and the actual runner/writer contracts. General-book cite: null for this local
  protocol. Pattern: intrinsic-artifact gate, implemented coordinator-direct;
  an agent chain would violate this unit's no-model-call instruction.
- A schema/evidence-invalid answer with known usage gets **exactly one repair**
  by the same reviewer. The repair prompt is the exact original prompt plus
  `validation_error`, without new peer information. Initial repairs stay blind;
  reconciliation repairs retain only the two initial verdicts already present
  in their original reconciliation prompt. Each repair consumes one call and
  its reported tokens under the same reservation/admission rules.
- Two invalid answers finalize that packet with `status: invalid-review`,
  `verdict: rejected`, and rejected/0 rationale; both raw answers, hashes, usage,
  validation errors and call ordinals remain recorded. Assertion review rows use
  valid rejection metadata rather than malformed reviewer fields. The next
  packet proceeds. C078 rejects this label and cannot publish fixtures.
- Applicability must equal a packet original's exact `source_revision`, or be
  an exact qualifier copied from its text. Instructions explicitly list both
  forms and examples and prohibit prefixes/commentary. Validation checks exact
  text provenance; whether a quoted qualifier is semantically narrower remains
  a reviewer judgment.
- Recovery invariant: a fresh `--output` is mandatory. `--resume-from` reads
  decisions, assertion rows, disputes and known call receipts without writing
  the previous run. Packet bindings, reviewer identity/command, raw hashes and
  usage accounting must match. Decided packets are skipped; known answers for
  an unfinished packet are reused, including call five as the input to its one
  repair. Prior calls/tokens carry forward, so resume cannot reset the budget.
  Reservations, unknown usage and failed/uncertain transport are refused rather
  than repeated. Proofs: `test_graph_review_resume_skips_decided_and_preserves_previous_run`,
  `test_graph_review_resume_reuses_fifth_invalid_answer_and_preserves_budget`,
  and `test_graph_review_resume_refuses_uncertain_call`.
- External-effect durability and measurement invariant: every new launch still
  has a durable call/token reservation before subprocess execution. Tests
  `test_graph_review_zero_budget_and_durable_admission`,
  `test_graph_review_repair_obeys_budget_and_leaves_undecided`, and
  `test_graph_review_transport_failure_stops_without_repair` verify that
  interrupted, exhausted or uncertain calls cannot finalize a packet.

Resume command, **prepared only; not executed live** (this makes model calls):

```sh
UV_CACHE_DIR=/private/tmp/p6r-uv-cache UV_OFFLINE=1 uv run python -B scripts/fp/graph_review.py \
  --database data/fp/graph/P6q-v5/graph.duckdb \
  --scope research/FP/units/P6-scope-v3-attested.md \
  --approved-scope bac9e15b66bb6500be3e8806657c619118dae720cd552741b383628aaef8fecf \
  --scope research/FP/units/P6q-scope-v5.md \
  --approved-scope fea96d9f4e0a13f0313ffaa0ec26b6fb0c5147b55f8f822724ed21bb0a5a70ed \
  --catalog /Users/GaryT/Documents/Work/tools/knowledge-base/data/fp/catalog.sqlite \
  --select 60 --strategy spread --seed 0 \
  --resume-from data/fp/graph/P6r/review-spread-60-live \
  --output data/fp/graph/P6s/review-spread-60-resume \
  --max-calls 240 --max-tokens 1700000 --call-token-reserve 64000 --timeout 600
```

The ceilings include the five historical calls and 121,705 tokens: admission
leaves at most **235 new calls / 1,578,295 accounted tokens**. Do not subtract
that spending again in the command. Packet two starts with a repair, not a
repeat of call five. Keep previous run directories: carried raw file references
and inherited decision evidence still point into them.

The exact CLI above was executed **offline only**, adding `--dry-run` and
using `--output /private/tmp/P6s-resume-dry-run`. It exited 0 with `dry-run`,
one skipped decision, five carried calls, 121,705 carried tokens and 59 pending
packets; **zero new reviewer subprocesses**. All 60 packet IDs/hashes matched
the live run. Fresh-run worst-case estimates now allow eight calls per packet
(two initial plus two reconciliation answers, each with one repair); the
59-packet estimate is **118 initial / 472 maximum calls**, approximately
**609,782 / 2,970,128 tokens**. These are byte-based scenarios, not bounds;
the configured 240-call / 1.7M-token ceiling still stops the run if reached.

Validation command:

```sh
UV_CACHE_DIR=/private/tmp/p6r-uv-cache UV_OFFLINE=1 uv run pytest -q tests -k graph
```

Final result: **115 passed / 236 deselected / 8 setup errors**, exit **1**,
in **124.68 seconds** (5 deprecation warnings). All **49 review-harness cases
passed**, including both schema/applicability repairs, twice-invalid rejection
with continued trust/C078 checks, reconciliation repair, budgets, unknown usage,
transport failure, immutable resume chains and reuse of the fifth answer.
The eight unchanged relay fixtures fail before test execution when
`ThreadingHTTPServer(('127.0.0.1', 0), Handler)` raises
`PermissionError: [Errno 1] Operation not permitted`. No tests were weakened,
skipped or replaced. **The requested all-green graph gate remains blocked by
the execution sandbox**; rerun that exact command in a loopback-capable
environment. This session cannot request a sandbox override. Sanitized result:
[P6s-graph-tests.txt](P6s-graph-tests.txt). `git diff --check` passes.

A final current-code dry run loaded all 60 real saved packets with
`subprocess.run` patched to raise if reached: one decision skipped, all five
calls / 121,705 tokens carried, 59 pending. SHA-256 of every previous-run file
matched before/after. The previous run and graph remain unmodified.

## P6r update — merged graph and bounded spread selection (2026-10-20)

Owner: coordinator / Gary. Worktree: `unit/fp-P6g`, base commit `df48733`.
This update supersedes the single-run review commands and estimates below.
**No model call was made. All changes are uncommitted; the main checkout was
not written.** Both harnesses opened the merged graph read-only.

Grounding: repository-wide KB/wiki search for multi-scope binding, merged graph,
round-robin selection, semantic review and C078; local contract found in
`knowledge_base/graph/OPERATIONS.md` and the actual `build_runs` implementation;
general-book citation: null for this exact local protocol. Pattern:
intrinsic-artifact gate, coordinator-direct. Independent model code review is
**DEFERRED** under the explicit no-model-call constraint; offline tests and
coordinator inspection do not claim to satisfy that independent judgment gate.

The original failure was reproduced by running `graph_review.py --dry-run`
against `data/fp/graph/P6q-v5/graph.duckdb` with only the attested v3 pair: exit 1,
`graph snapshot/profile/context differs from frozen scope`, before creating an
output directory. The corrected tools accept repeated `--scope` and
`--approved-scope` arguments, paired by position. Supplied hashes must match
exactly the graph's recorded `build_runs` set, with no missing, extra or duplicate
scope. Recorded build order restores the latest snapshot and unit profile
overlays, so reversing complete input pairs is harmless. Each scope's profile
must match its recorded build profile; registered profiles, graph context,
unit identities/locators, membership and all named scope memberships are checked.
The CLI verifies the approved file bytes and pinned profiles, including historical
archives. The pre-receipt single-scope fixture/legacy path remains supported.

Packets record sorted `scope_sha256s`. A single scope retains its original
`scope_sha256`; multiple scopes use SHA-256 of the canonical compact JSON array
of sorted approval hashes. C078 uses that same binding throughout candidates,
review packets and final fixture checking. These changes stay outside the
pinned `knowledge_base/graph` package.

`--select N --strategy spread --seed 0` selects exactly N eligible assertions:
exact quotes, pending semantic review, active `ok` extractions, matching unit and
extraction profiles, and the current graph revision. Quarantined, superseded,
accepted and rejected assertions are excluded. Selection cycles books, then
predicates within each book. SHA-256 ranks of `[seed, value]` order books,
predicates and assertion IDs deterministically. Exhausted groups drop out;
requesting more than the eligible population fails before writing a run.
`selection.json` records seed, strategy, requested count and ordered IDs; it is
durably written before any reviewer launch and hashed in `run.json`. Existing
call/token admission and crash-stop rules still apply to selected runs.

The merged graph contains **631 units / 819 extractions / 629 assertions /
0 reviews / 0 trusted assertions**. Graph SHA-256:
`27d13dd4588225a4abe0a02ad83155fe6c3cc31a75d7b3b74472a70f925d99ae`.
The real offline results are:

- `data/fp/graph/P6r/review-spread-60/`: **60 packets**, covering all **16 books**
  with **3–4 assertions per book**, and **7 predicates** (including 18
  `APPLIED_TO`). Estimated **120 initial / 240 maximum calls** and
  **599,778 initial / 1,439,556 maximum-scenario tokens**. The byte-based method
  is unchanged; it excludes hidden CLI context/reasoning and is not a bound.
- `data/fp/graph/P6r/c078-dry-run/`: **24 provisional packets**, 0 supported,
  12 no-support proposals and 12 incomplete probes; **11 case blockers** remain.
  Estimated **48 initial / 96 maximum calls**, **245,886 / 587,772 tokens**.
  Supported-case shortfall remains 12 because no assertion has semantic review.
  No independent labels or `fixtures.json` were produced.

Both commands exited **0**, with `state: dry-run`, `calls: []` and
`tokens_charged: 0`. All 60 packets were reproduced by reopening their original
texts, including their packet/manifest file hashes. Reversing the scope-pair
order reproduced identical packets. Both real CLI entrypoints refused missing
or extra pairs before writing output. The graph hash was unchanged across
verification. Sanitized evidence: [P6r-dry-run.json](P6r-dry-run.json).

Exact commands executed from this worktree root (offline UV cache):

```sh
UV_CACHE_DIR=/private/tmp/p6r-uv-cache UV_OFFLINE=1 uv run python -B scripts/fp/graph_review.py \
  --database data/fp/graph/P6q-v5/graph.duckdb \
  --scope research/FP/units/P6-scope-v3-attested.md \
  --approved-scope bac9e15b66bb6500be3e8806657c619118dae720cd552741b383628aaef8fecf \
  --scope research/FP/units/P6q-scope-v5.md \
  --approved-scope fea96d9f4e0a13f0313ffaa0ec26b6fb0c5147b55f8f822724ed21bb0a5a70ed \
  --catalog /Users/GaryT/Documents/Work/tools/knowledge-base/data/fp/catalog.sqlite \
  --output data/fp/graph/P6r/review-spread-60 \
  --select 60 --strategy spread --seed 0 \
  --dry-run --max-calls 240 --max-tokens 1700000

UV_CACHE_DIR=/private/tmp/p6r-uv-cache UV_OFFLINE=1 uv run python -B scripts/fp/graph_c078.py \
  --database data/fp/graph/P6q-v5/graph.duckdb \
  --scope research/FP/units/P6-scope-v3-attested.md \
  --approved-scope bac9e15b66bb6500be3e8806657c619118dae720cd552741b383628aaef8fecf \
  --scope research/FP/units/P6q-scope-v5.md \
  --approved-scope fea96d9f4e0a13f0313ffaa0ec26b6fb0c5147b55f8f822724ed21bb0a5a70ed \
  --catalog /Users/GaryT/Documents/Work/tools/knowledge-base/data/fp/catalog.sqlite \
  --output data/fp/graph/P6r/c078-dry-run \
  --dry-run --max-calls 144 --max-tokens 1700000
```

Validation command (result recorded in [P6r-graph-tests.txt](P6r-graph-tests.txt)):

```sh
UV_CACHE_DIR=/private/tmp/p6r-uv-cache UV_OFFLINE=1 uv run pytest -q tests -k graph
```

Result: **101 passed / 236 deselected / 8 setup errors**, exit **1**, in
121.71 seconds. All **16 new P6r cases passed**. The eight errors are in the
unchanged `tests/test_fp_graph_relay.py` fixture, before test execution:
`ThreadingHTTPServer(('127.0.0.1', 0), Handler)` raises
`PermissionError: [Errno 1] Operation not permitted`. This is the same loopback
restriction recorded in the historical P6o baseline below. No test was weakened,
skipped or replaced. **The requested all-green graph gate remains blocked by
the execution sandbox**; rerun the exact command in a loopback-capable environment.
This session cannot request a sandbox override. `git diff --check` passes.

The new regressions exercise the actual two-run builder with local fake receipts:
exact/reversed sets, missing/extra/duplicate/wrong hashes, profile/snapshot/context/
locator/membership drift, deterministic book/predicate spread, exact counts and
shortfalls, ineligible extractions/reviews, and IDs saved before a budget-limited
fake reviewer invocation. No actual reviewer/model was invoked by these tests.

## Historical P6o record

Owner: coordinator / Gary. Date: 2026-10-20. Worktree: `unit/fp-P6g`.
Implementation and offline dry runs are complete; **no model call was made in
P6o**. Changes are uncommitted. Neither the production graph nor the
knowledge-base main checkout was written. The full graph test gate remains
blocked by sandbox loopback permissions; see validation below.

## Grounding and decisions

Read [OPERATIONS.md](../../../knowledge_base/graph/OPERATIONS.md), especially
“Coordinator execution, build and semantic review” and “C078 source-label gate
and acceptance”; inspected `EvidenceReader`, `GraphStore.review`, `GraphTools`
and `accept.c078`. A repository-wide KB/wiki text search for semantic review,
C078 and append-only review found that operational contract; general-book KB
cite: null for these exact local CLI protocols. CLI flags were checked through
local `claude --help` and `codex exec --help`, without invoking either model.
Gary's model-reviewer rule was read directly in
`/Users/GaryT/Documents/Work/tools/pi-mind/wiki/decisions.md`, 2026-10-15 and
2026-10-16: Fable 5.1 curates/judges, Codex Astra checks independently, and a
remaining disagreement after one re-grade is rejected/0.

Pattern: intrinsic-artifact gate, implemented coordinator-direct. The user's
explicit no-model-call instruction excludes agent/model review in this unit.
The dev skill's independent model judgment gate is **DEFERRED**, not satisfied
by these fake processes or by the coordinator's inspection. No source labels or
production semantic verdicts are claimed. Review weaknesses checked mechanically:
quote drift, accidental dry-run execution, peer-result leakage in initial
prompts, incomplete reviewer pairs, unresolved disagreements, schema errors,
unknown usage, budget exhaustion and manufacturing labels from graph misses.

The implementation lives outside the pinned graph package. The extraction
profile, frozen scope, graph schema and acceptance rules are unchanged.

## Implementation contracts

- [graph_review.py](../../../scripts/fp/graph_review.py) opens DuckDB read-only
  and reopens each assertion's source through EvidenceReader. Every packet
  includes typed endpoints, the assertion's exact quote/offsets, the full frozen
  original unit, source limitations and applicable scope notes. Packet hashes
  use canonical UTF-8 JSON; file references separately hash the actual pretty
  JSON bytes. Ephemeral read IDs are excluded. All 498 packet hashes were
  reproduced by independently reopening the originals.
- Each initial reviewer receives identical facts/schema/instructions, without
  its peer's response. Each CLI invocation uses a fresh temporary working
  directory and a new session. Reconciliation receives both initial verdicts,
  once per reviewer. Different accepted conditions, negation or applicability
  also count as disagreement. Remaining disagreement produces rejection/0.
- `reviews.json` is directly consumable by `graph.cli review`. It contains one
  final policy result per completed assertion, with both reviewer names and
  the individual original/reconciliation verdicts and evidence in its rationale.
  This prevents applying a lone accepted vote before a disagreeing final result.
  Raw responses, usage, hashes, individual verdicts and disagreements remain
  in the private run artifacts. The graph writer appends these final records;
  the harness itself never applies them or updates DuckDB.
- A new output directory is mandatory. Reservations are atomically written and
  fsynced before subprocess launch. A stopped/crashed run is never automatically
  resumed or repeated. Interrupted pairs yield no final graph review. Re-entry
  refuses existing directories; preserve and reconcile their receipts first.
- `--max-calls` counts CLI invocations, including reconciliation. `--max-tokens`
  admits a call only when the remaining accounted budget covers
  `--call-token-reserve` (default 64,000). Known usage replaces that reservation;
  unknown usage retains it and stops. An invocation exceeding its reservation
  stops immediately on return. These are CLI accounting controls, **not a hard
  transport/provider token bound**; hidden retries or a single oversized call
  cannot be prevented by this offline harness. Claude cache creation/read input
  is included; Codex cached input is already part of input_tokens.
- Defaults select `claude -p --model claude-fable-5-1 --tools ""` and
  `codex exec -m gpt-6-astra -c model_reasoning_effort=xhigh -s read-only`, plus
  structured-output, usage and fresh-session flags. `commands.json` records
  exact argv, stdin paths and shell renderings. `--fable-command` and
  `--astra-command` accept shell-quoted argv, executed without a shell.
  Overrides default to the custom protocol; use `--fable-protocol claude` or
  `--astra-protocol codex` when overriding a native CLI command.
- Custom commands read one JSON prompt from stdin and emit
  `{"review": VERDICT, "usage": {"input_tokens": N, "output_tokens": N}}`.
  `verdict-schema.json` is the fixed verdict contract, including packet ID/hash,
  accepted/rejected, rationale, conditions, boolean negation, applicability and
  exact evidence spans for every required original. Missing or invalid usage
  stops the run; schema-invalid output is retained and cannot accept a claim.
- [graph_c078.py](../../../scripts/fp/graph_c078.py) selects supported proposals
  only from trusted, accepted, exact, non-negated assertions. It proposes
  no-support cases by checking aliases across **all required original texts**
  in an existing frozen subscope, then supplies every complete original to both
  reviewers. String absence only selects candidates; it does not establish a
  semantic absence label. Twelve incomplete cases retain their corresponding
  no-support request and inject each of the six incomplete ledger states twice.
- C078 writes `candidates.json` and per-case packets. Only 36 accepted dual
  judgments, with 12/12/12 and no prerequisite failures, can produce
  `fixtures.json`. Each original_text_checks/review_record and
  independent_review_record points to a hashed per-case dual-review artifact.
  The unchanged `accept.c078` gate checks a staged fixture before publication.
  Reviewer identity remains an external attestation, as the existing contract
  requires. Non-dry execution stops before spending calls on known prerequisites.

## Real offline results

Scope: [P6-scope-v3-attested.md](P6-scope-v3-attested.md), SHA-256
`bac9e15b66bb6500be3e8806657c619118dae720cd552741b383628aaef8fecf`.
Graph: `data/fp/graph/P6n-v3/graph.duckdb`, SHA-256
`97a906dde118473d9c9d4650c6e84c1ce7d269b83a7104089bb87b6d0ba9d4b8`.
Read-only checks still show **631 units / 1,672 nodes / 498 assertions /
0 trusted / 0 reviews**. Extraction profile verification passes.

The final dry-run artifacts are in:

- `data/fp/graph/P6o/review-dry-run-v2/`: **498 packets**, **996 initial reviewer
  invocations**, maximum **1,992** with one reconciliation round on every item.
  Estimated tokens: **6,180,542 initially**, **14,353,084 maximum scenario**.
- `data/fp/graph/P6o/c078-dry-run-v2/`: **24 provisional packets** (12 proposed
  no-support, 12 incomplete), **0 supported proposals** because there are no
  accepted assertions. Estimated calls: **48 initial / 96 maximum**. Estimated
  tokens: **237,684 initial / 571,368 maximum scenario**. These are draft
  candidates; no independent labels or final fixture were produced.

Method: sum `ceil(UTF-8 bytes of the exact serialized initial prompt / 4)` plus
1,000 output tokens per invocation, for both reviewers. The maximum scenario
adds two re-grades per packet with both 1,000-token first verdicts repeated in
each prompt. This is an estimate, not a tokenizer measurement or spending
approval. It excludes hidden CLI system context and reasoning tokens, which may
be substantial at Astra xhigh. Re-estimate C078 after semantic review; a complete
36-case fixture requires **72 initial / at most 144** reviewer invocations.

Both final dry runs exited **0** with `state: dry-run`, `calls: []` and
`tokens_charged: 0`. Dry-run never launches a reviewer, including a configured
custom command. Packet hashes and manifest file hashes were checked, and all
498 semantic packet hashes reproduced on a second evidence opening. The
sanitized [P6o-dry-run.json](P6o-dry-run.json) records counts, estimates and
artifact hashes. Earlier dry-run directories are preserved as superseded;
`*-dry-run-v2` is the final evidence.

Every real unit has preserved omissions (including unknown original-asset/parse
completeness, historical truncation defects and unavailable modalities). Unit
states are 176 valid-empty / 196 failed / 259 completed. Accordingly, all 12
proposed no-support probes return **unknown**, not no-indexed-evidence-in-scope.
Semantic assertion review cannot remove those source/processing omissions.
The harness preserves these blockers, publishes no production fixture and does
not change the acceptance baseline. See [P6o-left.md](P6o-left.md).

## Exact dry-run commands executed

From this worktree root (UV cache redirected to a writable path, offline):

```sh
UV_CACHE_DIR=/private/tmp/p6o-uv-cache UV_OFFLINE=1 uv run python -B scripts/fp/graph_review.py \
  --database data/fp/graph/P6n-v3/graph.duckdb \
  --scope research/FP/units/P6-scope-v3-attested.md \
  --approved-scope bac9e15b66bb6500be3e8806657c619118dae720cd552741b383628aaef8fecf \
  --catalog /Users/GaryT/Documents/Work/tools/knowledge-base/data/fp/catalog.sqlite \
  --output data/fp/graph/P6o/review-dry-run-v2 \
  --dry-run --max-calls 1992 --max-tokens 16000000

UV_CACHE_DIR=/private/tmp/p6o-uv-cache UV_OFFLINE=1 uv run python -B scripts/fp/graph_c078.py \
  --database data/fp/graph/P6n-v3/graph.duckdb \
  --scope research/FP/units/P6-scope-v3-attested.md \
  --approved-scope bac9e15b66bb6500be3e8806657c619118dae720cd552741b383628aaef8fecf \
  --catalog /Users/GaryT/Documents/Work/tools/knowledge-base/data/fp/catalog.sqlite \
  --output data/fp/graph/P6o/c078-dry-run-v2 \
  --dry-run --max-calls 144 --max-tokens 2000000
```

## Coordinator execution — prepared only, not run

Run from `/Users/GaryT/Documents/Work/tools/knowledge-base-wt/P6g` after the
remaining test gate is cleared and the coordinator has selected the review
spending budget. The example token ceilings below are explicit proposed review
budgets, separate from extraction's approved cap. The 16M ceiling exceeds the
byte estimate, but cannot guarantee completion given unmeasured reasoning.
Stop states exit **2**, successful review/dry-run exits **0**, input errors are
nonzero. Inspect `run.json` state before applying any reviews. Only completed
packet results appear in reviews.json; pending IDs remain explicit.

First perform semantic model review (this command makes model calls):

```sh
UV_CACHE_DIR=/private/tmp/p6o-uv-cache UV_OFFLINE=1 uv run python -B scripts/fp/graph_review.py \
  --database data/fp/graph/P6n-v3/graph.duckdb \
  --scope research/FP/units/P6-scope-v3-attested.md \
  --approved-scope bac9e15b66bb6500be3e8806657c619118dae720cd552741b383628aaef8fecf \
  --catalog /Users/GaryT/Documents/Work/tools/knowledge-base/data/fp/catalog.sqlite \
  --output data/fp/graph/P6o/review-v1 \
  --max-calls 1992 --max-tokens 16000000 --call-token-reserve 64000 --timeout 600
```

Then append the completed final policy reviews to this worktree's graph:

```sh
UV_CACHE_DIR=/private/tmp/p6o-uv-cache UV_OFFLINE=1 uv run python -B -m knowledge_base.graph.cli review \
  --database data/fp/graph/P6n-v3/graph.duckdb \
  --reviews data/fp/graph/P6o/review-v1/reviews.json
```

Next re-evaluate C078 prerequisites without model calls. Use a fresh output path:

```sh
UV_CACHE_DIR=/private/tmp/p6o-uv-cache UV_OFFLINE=1 uv run python -B scripts/fp/graph_c078.py \
  --database data/fp/graph/P6n-v3/graph.duckdb \
  --scope research/FP/units/P6-scope-v3-attested.md \
  --approved-scope bac9e15b66bb6500be3e8806657c619118dae720cd552741b383628aaef8fecf \
  --catalog /Users/GaryT/Documents/Work/tools/knowledge-base/data/fp/catalog.sqlite \
  --output data/fp/graph/P6o/c078-after-review-dry-run --dry-run \
  --max-calls 144 --max-tokens 2000000
```

**The current graph's preserved omissions still block C078.** The following
model-label command is prepared for a graph/scope whose source prerequisites
have been resolved through separately recorded work. With the current inputs it
returns `prerequisite-stop`/exit 2 without a model call. If that work produces a
new scope/generation, replace all database/scope/approved-hash arguments
consistently and rerun dry-run first; do not clear the current ledger to force a
pass.

```sh
UV_CACHE_DIR=/private/tmp/p6o-uv-cache UV_OFFLINE=1 uv run python -B scripts/fp/graph_c078.py \
  --database data/fp/graph/P6n-v3/graph.duckdb \
  --scope research/FP/units/P6-scope-v3-attested.md \
  --approved-scope bac9e15b66bb6500be3e8806657c619118dae720cd552741b383628aaef8fecf \
  --catalog /Users/GaryT/Documents/Work/tools/knowledge-base/data/fp/catalog.sqlite \
  --output data/fp/graph/P6o/c078-v1 \
  --max-calls 144 --max-tokens 2000000 --call-token-reserve 64000 --timeout 600
```

Only after `fixtures.json` is actually published and both review runs have
complete usable results, run the existing acceptance gate:

```sh
FP_GRAPH_PYTHON="$PWD/.venv/bin/python" bash scripts/fp/accept-graph.sh \
  --scope research/FP/units/P6-scope-v3-attested.md \
  --approved-scope bac9e15b66bb6500be3e8806657c619118dae720cd552741b383628aaef8fecf \
  --run data/fp/graph/P6n-v3/run \
  --database data/fp/graph/P6n-v3/graph.duckdb \
  --catalog /Users/GaryT/Documents/Work/tools/knowledge-base/data/fp/catalog.sqlite \
  --c078-fixtures data/fp/graph/P6o/c078-v1/fixtures.json
```

## Validation

```sh
UV_CACHE_DIR=/private/tmp/p6o-uv-cache UV_OFFLINE=1 uv run pytest -q tests -k graph
```

**63 passed / 236 deselected / 8 setup errors**, exit 1, in 38.59 seconds;
all **19 new harness test cases passed**. Final output is recorded in
[P6o-graph-tests.txt](P6o-graph-tests.txt). The new
review/fixture tests use local Python fake reviewers only; a clean synthetic
fixture graph passes 36 dual labels through the actual `accept.c078` gate and
reopens every hashed review record. The real graph remains unreviewed.
All eight relay setup errors are `PermissionError: [Errno 1] Operation not
permitted` binding loopback sockets. No tests were weakened, skipped or replaced
to claim a pass. This sandbox cannot supply the required all-green graph suite;
the coordinator must rerun the exact command in a loopback-capable environment.
