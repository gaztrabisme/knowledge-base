# G1 — prepare the P6y full rebuild

Owner: coordinator / Huy. Date: 2026-10-31. Branch: `unit/fp-G1`.
Status: prepared; 198 tests pass, eight relay setups are sandbox-blocked. No model or bppc calls, commit, merge or push.

The lost P6n/P6q run and graph cannot be replayed from their receipts alone.
P6y will freeze the complete ordered P6-selection-v3 membership under unchanged
quote-strict profile v5 and the already approved 6,141,862-token cap.
Historical scopes, approvals and receipts remain immutable.

Pattern: coordinator-direct with artifact checks; independent model review is
left to the coordinator under the explicit no-model constraint. Grounding:
OPERATIONS.md, scope/accept/cli, P6n/q/t/u/v/w/x handoffs, the row 11 receipt,
and pi-mind/wiki/decisions.md's 2026-10-20 graph/absence decision. Whole local
KB/wiki text search supplied these exact project contracts; general-book cite:
null for these repository-specific semantics. No new dependency is needed.

Key decisions: retain all units; preserve next-unit reservation and unknown-usage
stops; retain original-text hashes, exact build/receipt binding and all five tool
contracts. Review only accepted positive support and every assertion in selected
negative/incomplete required units; all other assertions remain untrusted.
New IDs require new graph-bound review. Reusable independent text labels require
unchanged source revisions, passage hashes, relation, membership and review proof.

Evidence availability: git retains aggregate usage (3,986,330 for 631 v3 units;
1,331,093 for 188 v5 retries), synthetic P6q sizing and review summaries. Real
per-unit usage and v3 execution timestamps have not been located in the tracked
files. A mean-based forecast will be explicitly distinguished from a replay of
missing per-unit measurements. The 36 real fixture JSON/independent review files
referenced by prior handoffs have not been found among tracked files here;
regenerating graph-dependent fixtures remains a coordinator task.

Final evidence, exact coordinator commands and test outcomes follow below.

## Frozen scope and sizing evidence

[P6y-scope.md](P6y-scope.md) SHA-256:
`614b5b57b87b82d50c72bbee908f1e432253c45894f62a057ab658b829b14d38`.
[P6y-selection.json](P6y-selection.json) preserves the ordered selection's 17
sources, revisions, 631 units, 65 subscopes and requirements. Reopening through
SQLite `mode=ro` reproduces the old frozen units exactly, including locators,
content hashes, omissions and 662,382 M3 source tokens. There is no `reextraction`
field and no dependency on the missing base run.

[P6y-approval.json](P6y-approval.json) records `approved_by` exactly
`coordinator on Huy's delegation (2026-10-31)` and explicitly states that the
original data was lost. Profile v5 remains byte-identical, SHA-256
`c374ca2bbbb267cf8c8064d1f205c1ea5a054d3053b99355469db0fca260c52b`.
The transport attestation cites the preserved P6q dispatch checks and original
subscription evidence; every new input admission was recomputed from catalog text.
No historical scope, selection, approval, profile or receipt was changed.

[P6y-sizing.json](P6y-sizing.json) records every reservation and the method.
The frozen order matters: admission needs **prior charged usage + the next
unit's reservation**, and known usage then releases unused reservation. It
never reserves the sum of all invocations at once.

| Scenario (ceil mean tokens assigned per unit) | Estimated charged | Smallest cap permitting all admissions and final usage |
| --- | ---: | ---: |
| v3: ceil(3,986,330 / 631) = 6,318 | 3,986,658 | 4,218,984 |
| v5 retries: ceil(1,331,093 / 188) = 7,081 | 4,468,111 | 4,699,674 |
| v5 mean plus 25%: 8,851 | 5,584,981 | 5,814,774 |
| Historical two-run total / 631: 8,427 | 5,317,437 | 5,547,654 |

All 631 individual reservations fit: **234,296–252,170** tokens. All four
forecast scenarios fit the already approved **6,141,862** cap. None drops units
or adds reserve to that cap. Real per-unit usage is not present in tracked files;
these are aggregate-derived per-unit forecasts, not reconstructed observations.
The retry subset was selected for quotation failure, so its mean is not an
unbiased sample of all units. This uncertainty is why the 25% scenario is shown.

A completion guarantee at every unit's full two-dispatch envelope would require
**153,074,272 tokens**, the sum of its reservations. That is the smallest
worst-case cap; it is **not approved** or substituted for the current cap.
Observed-mean completion fits; guaranteed worst-case completion does not. The
live job must stop and be reconciled if actual spending prevents the next
reservation. No stopped/uncertain call may be silently repeated in a fresh run.

No v3 start/end execution timestamps or real per-unit usage files were found in
the tracked KB files or reachable Git path history. The dated receipt is not a
runtime measurement. A wall-clock forecast derived from that run cannot be
computed honestly. The unchanged 300-second invocation timeout gives only a
planning ceiling of 631 × 300 = 189,300 seconds (52 h 35 min), plus local overhead;
it is not a measured duration and timeout/unknown usage stops the job earlier.

The offline preparation ran the actual `run` and `audit_run` with all real
catalog originals and a strictly in-process fake executor at 7,081 tokens/unit:
631/631 complete, 4,468,111 synthetic charged tokens, zero model calls. Its
receipts were temporary, removed after auditing, and are not production data.
[G1-extract-dry-run.json](G1-extract-dry-run.json) additionally records the real
shell wrapper's `--dry-run` against the main-checkout output and real catalog:
approval/profile/631 originals/admissions/pinned CLI validated; no run/output
created. [G1-accept-dry-run.txt](G1-accept-dry-run.txt) exits 2 with the P6y
scope/recorded approval valid and extraction, graph, labels and real tests pending.
It does not claim acceptance.

## Output guard and immutable profile assets

`outputs.guard_output` resolves symlinks and `..`, inspects the package's Git
worktree inventory and the output directory's repository, and refuses any linked
worktree root or descendant. Git's first entry identifies the main checkout,
regardless of branch names. Unknown inventory for the package fails closed.
Both `extract.run` and `build_runs` call it before writes or model effects;
CLI and shell paths reach the same guard. Build also checks its `.building` path.
Only `--disposable-worktree /exact/linked/root` permits the exception; a parent,
child, unrelated path or bare boolean is refused. The regular rebuild commands
below use the permanent main checkout and need no exception.

The original v5 build/CLI/extract bytes are retained in the new
`profile-v5-output-assets.zip`, checked against their original profile pins.
`scope.py` pins the archive hash **and every current replacement**, including
`outputs.py`. This is an explicit safety/default/dry-run patch, not permission to
run arbitrary unpinned extraction code. Existing v5 audit archive and all v3/v4
archives are untouched; model, prompt, adapter, relay, schema, tools, tokenizer,
accounting, invocation bounds and historical audit behavior keep their pins.
Tampering with each new safety replacement is a tested failure. No profile
JSON was repinned.

The default installed Claude is now 2.1.311 and differs from the approved CLI.
The preserved `/Users/GaryT/.local/share/claude/versions/2.1.303` **does** match
`d2da3b003dc08b88b7230469014fe3e1dc6fe94bc8f648e89b34175d30269370`.
The live sequence copies those exact bytes into P6y's durable runtime directory.
The dry-run now refuses CLI drift too; it never launches the CLI.

## Semantic review and label reuse

The authority is `pi-mind/wiki/decisions.md`, Gary's 2026-10-20 graph review and
absence decision, the 2026-10-21 C078 check decision, and P6x's clarification.
Use the existing **Claude Fable 5.1** lane
(`claude -p --model claude-fable-5-1 --tools ""`) and **Codex Astra (GPT-6 Astra)**
lane (`codex exec -m gpt-6-astra -c model_reasoning_effort=xhigh -s read-only`).
`scripts/fp/graph_review.py` and `scripts/fp/graph_c078.py` supply blind initial
judgements, at most one schema repair per answer, one reconciliation round,
durable reservations, prompt caps and uncertain-call stops. No reviewer was
launched in G1. The extraction binary pin concerns Haiku; the review runners
keep their existing lane commands/protocols and do not turn reviewers into Haiku.

The exact selection is necessarily graph-dependent; an old ID list would be
wrong. The reproducible procedure is:

1. Seed positive support with `graph_review.py --select 25 --strategy spread
   --seed 0`. It freezes the new IDs in `selection.json` before any call, cycling
   books and predicates with hash-ranked ties. Run the dry form first. On a
   **complete** result, append genuine consensus `reviews.json` with `cli review`.
   This is a starting selection, not a promise of 25 accepted assertions or 12
   distinct positive cases. If fewer than 25 eligible assertions exist, the
   command refuses before calls; inspect the graph and report a real shortfall.
2. `graph_c078.py --dry-run --review-prerequisites PATH` selects 12 positives
   from accepted non-negated exact support and 12 certifiable absence requests
   plus their 12 incomplete twins. It reopens originals, keeps the 120,000-byte
   prompt cap, and emits the **new graph-bound exact prerequisite ID manifest**.
   Negatives retain one alias-absent candidate per frozen scope, sorted by few
   required passages, then few pending assertions, scope and topic. Aliases only
   propose candidates; they never label absence. Structural/unmapped omissions
   and incomplete/failed processing exclude candidates.
3. Review exactly that manifest using `graph_review.py --assertions PATH`.
   Every assertion in chosen negative/incomplete required units must receive a
   matching accepted/rejected semantic review. An empty manifest is valid and
   needs zero calls. Do not copy P6t's old nine IDs. Dry-run estimates and actual
   manifests determine the new count. Apply rows only after a complete run.
4. Re-run C078 selection. If reviewing those assertions reveals positive support,
   those scopes cease to be absence candidates: generate a fresh proposal and
   exact prerequisite manifest, and repeat step 3 with any newly selected units.
   Complete new absence prerequisites before any original-text fixture review.
   A population shortfall or persistent omission is a blocker, not permission
   to shrink scope, edit omissions or manufacture cases. A positive shortfall
   may require another explicitly recorded seed batch from remaining eligible
   pending assertions; carry all seed spending forward in the same budget.
5. When all populations are 12 and prerequisites are empty, `graph_c078.py`
   reviews/publishes 36 fixtures by the same original-text dual-review method as
   P6t/P6u. Positives include their one cited evidence original and scope notes;
   negatives/incomplete include **every required original in full**. Incomplete
   twins use identical base requests and cycle missing/locked/failed/skipped/
   truncated/pending as in-memory ledger overrides. No stored ledger is changed.
   Publication itself runs authoritative `accept.c078` and refuses any bad case.
6. Run the shell acceptance check. It requires scope approval, complete run
   membership, actual admission/usage/cap audit, exact `build_runs` receipt/raw/
   profile binding, all five live tool contracts, exactly 36 independently
   labelled cases, recorded scoped semantic reviews, trust-boundary probes and
   reopened trusted quotes. No count such as 20 accepted or 595 pending is assumed.

Only the positive support cited by the 12 fixtures must be accepted/reviewed;
other assertions even in those positive units may remain pending. For absence
and incomplete fixtures **every assertion in every required unit** must be
reviewed; rejected assertions retain their review history. All assertions outside
these selected obligations remain pending/untrusted. Quarantined responses never
supply trusted assertions. Acceptance reports actual reviewed/accepted/rejected/
pending counts and probes up to 12 pending + 12 rejected endpoints through all
five tools; it does not promote the rest of the graph.

The old 34 assertion judgements (20 accepted, 14 rejected) establish what was
checked on the old graph, not review of new IDs. The old 595 pending relations
were untrusted and confer no obligation to review the whole new graph. The old
source-text absence labels **remain valid independently of graph regeneration**
when the exact required passage set/content hashes, source revisions, topic
identity, predicate/conditions and retained independent review records match.
Standing text omissions still appear as stated limits; a graph miss alone does
not validate a label. Positives' source-text judgements may remain valid under
those same conditions, but each new graph assertion supporting them still needs
accepted semantic review. Incomplete fixture outputs and processing certificates
are graph-dependent and must be recomputed.

Evidence availability differs from the brief's premise: `git ls-files`, content
search for independent-checker/label records, and reachable `git rev-list
--objects --all` path inspection found **no real `P6u/c078-live/fixtures.json`,
case-review files, or actual assertion review rows** in KB Git. The pi-mind
tracked FP files also retain briefs and roll-ups rather than those artifacts.
The row-11 receipt and P6x record prove the previous 36 passed, but do not contain
the original independent decisions. P6t/P6u summaries preserve candidate details,
not transferable independent labels. If the coordinator supplies a separately
retained, verifiable label artifact, reuse its unchanged source judgement while
rebuilding all P6y graph bindings/certificates; otherwise regenerate labels with
the two lanes above. Do not create an attestation from a missing proof.

Reviewer budgeting is separate from the 6,141,862 extraction cap. The commands
below use the recorded planning envelopes: up to 1.7M for initial scoped semantic
review and 6M for C078 work (1M prerequisite, 5M source cases). Seed 25 at the
recorded 33,000 tokens/call forecasts 1.65M initial tokens; the prerequisite
manifest forecasts 66,000 × its **new** assertion count; 36 source cases forecast
72 × 33,000 = 2.376M initial tokens. Repairs/reconciliation can exhaust caps.
These are planning allocations, not new approvals to expand or reset a stopped
budget. On a stop, preserve the run, reconcile usage and use `--resume-from` into
a fresh output with a **cumulative** cap, carrying all prior charged tokens.
Additional batches/changed proposals must share the original lane allocation;
never grant another 1.7M/1M/5M by changing output directories. Ask the coordinator
to reconcile/rescope if these envelopes cannot finish the new obligations.

## Exact coordinator live sequence (main checkout only)

After the coordinator has brought these uncommitted changes into main by their
normal review process, run the following **from knowledge-base main**, outside
the loopback-restricted sandbox. No live command below was run by G1. Use Bash
for the arrays/functions. Each output is exclusive; preserve prior attempts.
The script stops on a nonzero command or unmet prerequisite. For a prerequisite
reselection/shortfall, follow the review procedure above and carry spending
forward rather than blindly continuing the next block.

```bash
cd /Users/GaryT/Documents/Work/tools/knowledge-base
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1
export FP_GRAPH_PYTHON="$PWD/.venv/bin/python"
PY="$FP_GRAPH_PYTHON"
SCOPE=research/FP/units/P6y-scope.md
APPROVED=614b5b57b87b82d50c72bbee908f1e432253c45894f62a057ab658b829b14d38
CATALOG="$PWD/data/fp/catalog.sqlite"
OUT="$PWD/data/fp/graph/P6y"

# Select exactly the CLI whose bytes were measured under profile v5.
mkdir -p "$OUT/runtime/bin"
if [ ! -e "$OUT/runtime/bin/claude" ]; then
  cp -p /Users/GaryT/.local/share/claude/versions/2.1.303 "$OUT/runtime/bin/claude"
fi
export PATH="$OUT/runtime/bin:$PATH"
"$PY" -B - <<'PY'
from pathlib import Path
from knowledge_base.graph.scope import sha
assert sha(Path('data/fp/graph/P6y/runtime/bin/claude')) == 'd2da3b003dc08b88b7230469014fe3e1dc6fe94bc8f648e89b34175d30269370'
PY

"$PY" -B -m pytest -q -p no:cacheprovider tests -k graph
bash scripts/fp/extract-graph.sh --scope "$SCOPE" --approved-scope "$APPROVED" \
  --catalog "$CATALOG" --output "$OUT/run" --dry-run
bash scripts/fp/extract-graph.sh --scope "$SCOPE" --approved-scope "$APPROVED" \
  --catalog "$CATALOG" --output "$OUT/run"

# Extraction exit 0 means complete; build independently audits every receipt.
"$PY" -B -m knowledge_base.graph.cli --catalog "$CATALOG" build \
  --scope "$SCOPE" --approved-scope "$APPROVED" --run "$OUT/run" \
  --database "$OUT/graph.duckdb"

COMMON=(--database "$OUT/graph.duckdb" --catalog "$CATALOG" \
  --scope "$SCOPE" --approved-scope "$APPROVED")
LIMITS=(--max-prompt-bytes 120000 --call-token-reserve 64000 --timeout 600)
# Extraction must use v5's pinned Haiku binary. Review retains the existing
# Fable and Astra commands; point Fable explicitly at the normal review CLI.
REVIEW_LANES=(--fable-command '/Users/GaryT/.local/bin/claude -p --model claude-fable-5-1 --tools ""' \
  --fable-protocol claude)
complete() {
  "$PY" -B - "$1" <<'PY'
import json,sys
from pathlib import Path
r=json.loads((Path(sys.argv[1])/'run.json').read_text())
assert r['state']=='complete' and not r.get('pending_packets'), r['state']
PY
}

# Positive-support seed. Dry selection and live selection use identical inputs.
"$PY" -B scripts/fp/graph_review.py "${COMMON[@]}" "${LIMITS[@]}" "${REVIEW_LANES[@]}" \
  --select 25 --strategy spread --seed 0 --max-calls 200 --max-tokens 1700000 \
  --output "$OUT/seed-dry" --dry-run
"$PY" -B scripts/fp/graph_review.py "${COMMON[@]}" "${LIMITS[@]}" "${REVIEW_LANES[@]}" \
  --select 25 --strategy spread --seed 0 --max-calls 200 --max-tokens 1700000 \
  --output "$OUT/seed-live"
complete "$OUT/seed-live"
"$PY" -B -m knowledge_base.graph.cli review --database "$OUT/graph.duckdb" \
  --reviews "$OUT/seed-live/reviews.json"

# Generate the new exact negative/incomplete prerequisite IDs; no reviewer calls.
"$PY" -B scripts/fp/graph_c078.py "${COMMON[@]}" "${LIMITS[@]}" "${REVIEW_LANES[@]}" \
  --max-calls 288 --max-tokens 5000000 --output "$OUT/c078-plan" \
  --review-prerequisites "$OUT/c078-plan/review-prerequisites.json" --dry-run
"$PY" -B - "$OUT/c078-plan/candidates.json" <<'PY'
import json,sys
p=json.load(open(sys.argv[1]))
assert p['counts']=={'known-present':12,'no-support':12,'incomplete':12}, p['shortfalls']
PY
PREREQS="$OUT/c078-plan/review-prerequisites.json"
PREREQ_CALLS="$("$PY" -B -c 'import json,sys; print(max(1,8*json.load(open(sys.argv[1]))["assertion_count"]))' "$PREREQS")"
"$PY" -B scripts/fp/graph_review.py "${COMMON[@]}" "${LIMITS[@]}" "${REVIEW_LANES[@]}" \
  --assertions "$PREREQS" --max-calls "$PREREQ_CALLS" --max-tokens 1000000 \
  --output "$OUT/prerequisite-dry" --dry-run
"$PY" -B scripts/fp/graph_review.py "${COMMON[@]}" "${LIMITS[@]}" "${REVIEW_LANES[@]}" \
  --assertions "$PREREQS" --max-calls "$PREREQ_CALLS" --max-tokens 1000000 \
  --output "$OUT/prerequisite-live"
complete "$OUT/prerequisite-live"
"$PY" -B -m knowledge_base.graph.cli review --database "$OUT/graph.duckdb" \
  --reviews "$OUT/prerequisite-live/reviews.json"

# Reselect after reviews; stop if support invalidated a negative or new IDs remain.
"$PY" -B scripts/fp/graph_c078.py "${COMMON[@]}" "${LIMITS[@]}" "${REVIEW_LANES[@]}" \
  --max-calls 288 --max-tokens 5000000 --output "$OUT/c078-ready" \
  --review-prerequisites "$OUT/c078-ready/review-prerequisites.json" --dry-run
"$PY" -B - "$OUT/c078-ready" <<'PY'
import json,sys
from pathlib import Path
p=Path(sys.argv[1]); c=json.loads((p/'candidates.json').read_text())
r=json.loads((p/'review-prerequisites.json').read_text())
assert c['ready'] and c['counts']=={'known-present':12,'no-support':12,'incomplete':12}, c['blockers']
assert r['assertion_ids']==[], r
PY

# Fresh dual original-text review and authoritative fixture publication.
"$PY" -B scripts/fp/graph_c078.py "${COMMON[@]}" "${LIMITS[@]}" "${REVIEW_LANES[@]}" \
  --max-calls 288 --max-tokens 5000000 --output "$OUT/c078-live" \
  --review-prerequisites "$OUT/c078-live/review-prerequisites.json"
complete "$OUT/c078-live"
bash scripts/fp/accept-graph.sh --scope "$SCOPE" --approved-scope "$APPROVED" \
  --run "$OUT/run" --database "$OUT/graph.duckdb" \
  --c078-fixtures "$OUT/c078-live/fixtures.json" --catalog "$CATALOG"
```

The equivalent final default check is `bash scripts/fp/accept-graph.sh` with
`FP_GRAPH_PYTHON` exported as above; it loads P6y's recorded approval rather than
inventing a digest. Explicit historical two-run triples remain supported.
Exit 0 alone means acceptance; exit 2 lists unmet prerequisites; exit 1 means a
failed invariant. `--skip-software-tests` is diagnosis only and always pending.
Save the new successful receipt under a **new** dated research filename. Preserve
all P6y run, graph, reviewer and fixture files together in main's durable data
location and include them in the coordinator's normal backup process.

Extraction resume uses the identical approved command and output only while the
run is safely resumable. Reserved/unknown-effect rows, transport stops and cap
stops require reconciliation; changing output to rerun them would lose spending
and uncertainty. Build refuses an existing graph or unfinished `.building` file;
review writes append-only records. No command deletes prior evidence.

## Verification status

- The two new regression modules pass **17 tests**: real Git worktree inventories
  (unborn orphan fixtures, no commits), main/external/sibling paths, exact
  disposable exceptions, symlink/`..` handling, refusal before extraction/build
  writes or effects, inventory failure, four current safety-code pins, stale CLI
  refusal, zero-output extraction dry run, real single-run acceptance with 36
  synthetic source labels/partial review, recorded default approval, and six
  invariant corruption cases. [Focused output](G1-rebuild-tests.txt).
- Exact real-catalog scope regeneration is byte-identical. The installed 2.1.303
  binary matches v5's CLI hash. The prepared Bash sequence and both shell wrappers
  parse; build/review/C078 CLI help validates the used arguments.
- AST comparison with HEAD confirms `audit_run`, `audit_graph_runs`, `c078`,
  `c078_result`, `audit_review_boundary` and `validate_live_contracts` are unchanged.
  The default software gate now runs **all graph test modules**, including the new
  path/guard regressions, instead of only the original four modules.
- Git diff confirms every historical scope, selection, approval, receipt and
  profile JSON is unchanged. Production P6y run/database paths remain absent in
  both this worktree and main. Source evidence is always opened read-only.
- `git diff --check` passes. `wiki lint wiki` exits 0 with seven existing findings:
  the shared log exceeds 400 lines, and six unrelated pages are undated. G1 uses
  a branch journal and does not rotate/rewrite the shared historical log.
  [Lint output](G1-wiki-lint.txt).

An early full integration run overlapped the final extraction dry-run/pin edits.
Its already-imported verifier retained the previous replacement hash and correctly
rejected the changed on-disk extraction code. It also exposed the old historical
v3 test's implicit use of `DEFAULT_SCOPE`; that test now explicitly selects the
historical v3 file, preserving its original 7,205,862 recommendation assertion.
The 32 failures / 42 setup errors in [that superseded run](G1-graph-tests.txt)
are retained for transparency; they include the eight known socket-bind errors.
The corrected historical/archive focused checks pass 3/3. The clean-process final
suite is recorded separately below; only that result judges the final code.

Final clean-process command (main-checkout interpreter, G1 working directory):

```sh
/Users/GaryT/Documents/Work/tools/knowledge-base/.venv/bin/python -B -m pytest \
  -vv --tb=short -p no:cacheprovider tests -k graph
```

**198 passed / 696 deselected / 5 warnings / 8 setup errors**, exit **1**,
**937.67 seconds**. There are **zero assertion failures**.
[Final full output](G1-final-graph-tests.txt). The last focused rerun of the two
new modules also passes **17/17**, including the portable linked-repository
fixture used when the coordinator tests from main.

All eight blocked cases are in `tests/test_fp_graph_relay.py`, failing before
execution when `ThreadingHTTPServer(('127.0.0.1', 0), Handler)` reaches
`socket.bind`: `PermissionError: [Errno 1] Operation not permitted`:

- `test_graph_relay_preserves_bytes_auth_and_atomically_caps_parallel_dispatches`
- `test_graph_relay_checks_full_wire_body_at_equality_and_latches_refusal`
- `test_graph_relay_refuses_redirects_that_could_escape_the_counting_path`
- `test_graph_relay_refuses_unbounded_output_and_invalid_json[{bad]`
- `test_graph_relay_refuses_unbounded_output_and_invalid_json[{"max_tokens":64001}]`
- `test_graph_relay_refuses_unbounded_output_and_invalid_json[{"max_tokens":true}]`
- `test_graph_relay_persistence_failure_prevents_upstream_effect`
- `test_graph_relay_exit_joins_handler_before_returning_final_receipt`

These are the same eight loopback prerequisites recorded by P6x. None was
skipped, weakened or replaced to obtain a pass. The coordinator must run the
full graph command outside this sandbox, then the live sequence and real
acceptance. Independent model/code review is also deferred to the coordinator
under G1's no-model constraint; synthetic test labels do not provide real
semantic review or independent source labels.

[G1-checks.json](G1-checks.json) records the exact scope/selection/profile hashes,
full original membership equality, 228 unchanged historical artifacts, unchanged
reservation/accounting/recovery AST, main/linked/disposable output probes, CLI
pin drift/recovery and absent production outputs. Preparation is complete;
production extraction/build/review/acceptance remain coordinator work. Changes
are uncommitted. No model or bppc call, production run or graph, main-checkout
write, commit, merge or push was made.
