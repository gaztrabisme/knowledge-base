# P6o — semantic review and C078 harness handoff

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
