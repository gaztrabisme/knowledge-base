# Active Work

## FP G1 / P6y full graph rebuild (2026-10-31)

Owner: coordinator / Huy. Full original 17-source / 631-unit membership is frozen
under v5 with the 6,141,862-token cap and delegated exact-hash approval. Real
catalog dry run and synthetic run/audit make zero model calls. Final graph suite:
198 passed, eight unchanged relay setups blocked by sandbox loopback permissions.
Extraction/build
now refuse linked-worktree outputs unless the exact root is declared disposable.
Next: coordinator reviews the uncommitted changes, runs graph tests outside the
loopback-restricted sandbox, then uses the main-checkout extraction/build/review/
acceptance sequence. New graph IDs need scoped semantic review; source labels
can transfer only with surviving independent proof and unchanged originals.
[Findings and commands](../research/FP/units/G1-run.md).

## FP P1g6: reviewed merged-main baseline tools (2026-10-31)

Owner: Huy / coordinator. Exact, dated approvals cover the three P5Lg files
from `d2c2bf3` (merge `887b69b`) and P1g6's checker integration. Both P1g5
records and the frozen baseline/inventory remain unchanged. The real gate
passes all local source/release hashes (91 schemas, 32 tool pairs, 341 fixtures)
then stops at sandbox-denied local Qdrant access; SSH is also denied.
All 109 focused tests pass; [findings and rerun command](../research/FP/units/P1g6-run.md).
Next: coordinator runs the connected gate outside the sandbox with the pinned
Python/jsonschema runtime. Changes remain uncommitted; no model call.

## FP P5Fx: figure search excluded (2026-10-31)

Owner: Huy / coordinator. The dated, pinned exclusion preserves the unmet 20/24
trial rule and verifies that default MCP/search routing offers no figure search.
All 241 focused tests pass; no model call, bppc write or trial-directory change.
The shell check's text gate is blocked by localhost permissions; permanent storage
is pending, and the exhaustive occurrence audit was interrupted without a verdict.
Original locators, separate page-linked reads, frozen approval and CPU proof pass.
Main's merged file contents are prepared without conflicts, but the sandbox
blocks real Git metadata updates. A verified merge-only bundle and coordinator
commands are in [P5Fx findings](../research/FP/units/P5Fx-run.md).
Unit changes remain uncommitted. Next: coordinator finalizes the merge and runs
the still-required connected/representation stages; the original trial is unpassed.

## FP P5Lg: opt-in for idle KB servers (2026-10-31)

Owner: coordinator / Gary. Implemented in `unit/fp-P5Lg`, uncommitted.
`--allow-idle-kb-servers` allows only KB workers at or below the configured Python
RSS threshold. Default KB refusal and every other tenant rule remain intact;
health snapshots record the opt-in and allowed count without process arguments.
All 81 focused tests and 108 subtests pass using the requested main-checkout
interpreter. The shell wrapper already forwards arguments and is unchanged.
[Findings and coordinator command](../research/FP/units/P5Lg-run.md).
Next: coordinator runs the live latency check on a quiet Mac. No model call,
live check, main-checkout write, commit, merge, or push occurred in this unit.

## FP P1g5: exact reviewed baseline amendment (2026-10-30)

Owner: Huy / coordinator. The connected baseline gate passes using Python
3.11.5/jsonschema 4.23.0 in a temporary pinned runtime. The reviewed `.gitignore`
changes from `aec5a58` and `a88491a` and the necessary checker edit have separate
exact-hash approvals. Frozen baseline, inventory, release references and
reranker files are unchanged. All 97 distinct tests pass (17 new, 80 existing);
the final Mac/bppc gate exited 0. [Findings and commands](../research/FP/units/P1g5-run.md).
Changes remain uncommitted for coordinator review; no model call or
main-checkout write. Export the report's `FP_PYTHON` for a repeat connected run.

## Project wiki corpus (2026-10-27)
**Status:** Implemented on `wiki-corpus`, uncommitted. All six independent-review findings fixed; offline wiki and edition checks pass (44 cases). Coordinator full suite: 247 passed, 75 known failures, 3 skipped. Live acceptance is blocked by denied localhost Qdrant connections.

**Next:** From an environment allowed to connect to host Qdrant, rerun the real index twice and confirm zero re-embedded files with reconciliation reported on the second pass, then check the three real queries. Both live index passes and all three queries were attempted here and blocked. Changes, per-finding tests, baseline comparison and evidence are in the [review fixes report](runs/2026-10-27-wiki-corpus-fixes.md); original configuration is in the [implementation report](runs/2026-10-27-wiki-corpus.md).

## Organized mind: research and design (run kbu-2026-10-07)
**Status:** Approved by Huy 2026-10-14 (decisions.md). The build is run by the pi-mind conductor session (phases 1-7); this run owns the embedding switch and the LFM2.5 graph test. Goal file: [2026-10-07-organized-mind](goals/2026-10-07-organized-mind.md); deliverables in `data/intake/kbu-2026-10-07/`.

**Embedding switch: DONE 2026-10-16.** Live `developer_knowledge` → `developer_knowledge_v11` (embeddinggemma-2, 768 dims); main at 6ebedf1, not pushed. Gate and latency in `data/bench/gate-v11.md`; decision and rollback in decisions.md. v10 kept for rollback. Running KB MCP servers needed a restart (the Mac restart on 2026-10-16) to load the new code.

**LFM2.5 graph test (M4), this run's part DONE 2026-10-15:** fits on the 5080 and is ~9x faster than Qwen, but 3/48 strict-valid vs 35/48 with the GGUF's embedded chat template, which Huy says is broken. P6 (pi-mind) reruns with the upstream template ([report](../data/intake/kbu-2026-10-07/reports/M4-REPORT.md)).

**Open:** Huy's choice 10 (evidence in gate-v11.md); push of KB main (not requested); LFM2.5 rerun with the fixed template (pi-mind P6).
## FP P6x: supported C078 review prerequisite

**Status (2026-10-21): implemented; 36 saved C078 fixtures pass read-only;
180 graph tests pass, eight relay setups blocked by sandbox loopback.**
Owner: coordinator / Gary.
[Implementation and evidence](../research/FP/units/P6x-run.md).
Gary clarified P6w's full-scope prerequisite: positives require trusted support
in their cited originals with accepted semantic review; neighbours may remain
pending. No-support/incomplete cases still require every assertion in required
units to be reviewed. The shared gate protects acceptance and fixture publication.
P6w's five-tool pending/rejected probes and review disposition output remain.

The saved 12/12/12 C078 gate now passes with the source graph still at 20 accepted,
14 rejected and 595 pending assertions. This resolves the positive-scope
discrepancy recorded in [P6w](../research/FP/units/P6w-run.md); no review was
fabricated or applied. Full suite: 180 passed, 236 deselected, five warnings,
eight setup errors, exit 1 in 464.55 seconds. All nine focused cases and all ten
five-tool leak injections pass; no test assertion failed or test was skipped.
All 1,655 checked source files retain their hashes. Loopback binding remains
denied by the sandbox. No model call or main-checkout write. Changes remain
uncommitted. Next: rerun the suite where loopback binding is permitted; full
acceptance and independent model review remain with the coordinator.

## FP P6v: merged two-run acceptance

**Status (2026-10-21): implemented; 161 graph tests pass, eight relay setups
blocked by sandbox loopback permissions.**
Owner: coordinator / Gary. [Exact acceptance command and evidence](../research/FP/units/P6v-run.md).
Acceptance pairs repeated scope/approval/run flags, reuses the review/C078 binder,
requires exact recorded build receipts and all original/retry raw responses by
unit/profile, audits each run's cap, and enforces the combined 6,141,862 cap.
Historical approved, attested v3/v4 receipts can be audited; new extraction still
refuses those profiles. Frozen scope/profile identities are unchanged; original
v5 acceptance/verifier bytes are retained in a pinned audit utility archive.
The 12/12/12 C078 gate, original hashes, independent review records, standing-gap
limits, exact quotes and quarantine rules are unchanged. The real graph still
has 595 pending assertions. P6w/P6x supersede the global all-assertion review gate;
see the corrected positive prerequisite above. No model call, main-checkout write,
or real acceptance run.
Changes are uncommitted; the coordinator owns real acceptance and model review.
All 24 new acceptance regressions pass; the full command exits 1 with no test
assertion failures (236 deselected, five warnings, 274.24 seconds). No relay test
was skipped or weakened. All 1,649 checked graph/run/scope/profile/fixture input
files retain their hashes. P6x resolves P6w's review-boundary discrepancy.
Next: rerun tests with loopback access, then execute the handoff's real command.

## FP P6t: C078 absence candidates that can be certified

**Status (2026-10-21): implemented and dry-run verified; all-green graph gate
blocked by sandbox loopback binding.** Owner: coordinator / Gary.
[Handoff, chosen cases and exact future commands](../research/FP/units/P6t-run.md).
The real graph still has 25 review records / 16 trusted assertions. Selection
examines the whole frozen pool, rejects permanent certificate blockers and ranks
by pending assertions. Of 67 candidates, 26 lack structural/unmapped items and
18 could be certified after pending reviews; eight clean scopes fail processing.
Twelve absence cases and their incomplete twins were chosen with no shortfall.
They require nine distinct assertion reviews, estimated at 594,000 tokens for
18 initial calls. The scope-bound prerequisite manifest feeds `--assertions`;
that exact-list path retains the existing bounded two-reviewer protocol and
fresh append-only output directories. No certificate rule or omission changed.

Both real CLI dry runs recorded zero calls/tokens. The graph, frozen scopes and
P6s stopped C078 artifacts retain their hashes. Prepared future commands split
the approved 6,000,000 tokens into 1,000,000 for prerequisites and 5,000,000 for
C078, including an explicit review-history append between runs. No live review
or application was performed. Graph suite: **130 passed / 236 deselected /
8 setup errors**, exit 1; all 15 new tests pass. The eight unchanged relay
fixtures cannot bind loopback (`PermissionError: [Errno 1] Operation not
permitted`). No tests skipped or weakened. Independent model review deferred
under the no-model instruction. Changes remain uncommitted in `unit/fp-P6g`;
no main-checkout write or model call. Next: rerun the full gate where loopback
is permitted, then use the prepared review/application/C078 sequence.

## FP P6s: one invalid reviewer answer cannot end the review

**Status (2026-10-21): implemented; offline resume verified; full graph gate
blocked by sandbox loopback binding.** [Handoff](../research/FP/units/P6o-run.md).
Owner: coordinator / Gary. Every schema/evidence-invalid answer with known
usage gets one budgeted repair by the same reviewer. A second invalid answer
records rejected/0 with `status: invalid-review` and continues; it cannot grant
trust or pass C078. Applicability instructions and validation require the exact
source revision or a verbatim original qualifier.

`--resume-from` uses a fresh output directory, skips decided packets and reuses
known pending answers without altering the source run. Calls and tokens carry
forward; uncertain transport/usage/reservations remain blocked. The real offline
check retained all five calls / 121,705 tokens, skipped one decision, preserved
all previous file hashes, and left 59 packets pending. Call six will repair call
five; the handoff records the exact prepared live resume command. **No model
call was made.** Changes remain uncommitted in `unit/fp-P6g`; main untouched.
Independent model review remains deferred under the no-model instruction.
Final graph suite: **115 passed / 236 deselected / 8 setup errors**, exit 1;
all 49 review-harness cases pass. The eight unchanged relay fixtures cannot
bind loopback (`PermissionError: [Errno 1] Operation not permitted`). No tests
were skipped or weakened; rerun in a loopback-capable environment for acceptance.

## FP P6r: merged review binding and spread selection

**Status (2026-10-20): implemented; dry runs verified; full graph test gate
blocked by sandbox loopback binding.** Owner: coordinator / Gary.
The [P6r update in P6o-run.md](../research/FP/units/P6o-run.md) records the exact
two-scope commands against `data/fp/graph/P6q-v5/graph.duckdb` and replaces the
historical single-run review instructions. Both harnesses bind exactly the
recorded build scope/profile set. `--select 60 --strategy spread --seed 0`
produced 60 packets across 16 books / 7 predicates, with IDs saved before calls.
Estimated 120 initial / 240 maximum calls, 599,778 / 1,439,556 tokens.

Both real dry runs made **zero model calls** and charged **zero tokens**.
All 60 packet hashes reproduced from reopened originals and reversed scope-pair
order. C078 accepts the merged graph but has 0 supported cases until semantic
review. Graph remains read-only, with 629 assertions / 0 reviews / 0 trusted.
[Evidence](../research/FP/units/P6r-dry-run.json).

Required suite: **101 passed / 236 deselected / 8 setup errors**, exit 1;
all 16 P6r regressions passed. Unchanged relay fixtures cannot bind loopback
(`PermissionError: [Errno 1] Operation not permitted`). No tests were skipped or
weakened. Rerun in a loopback-capable environment to clear acceptance.
Independent model review remains deferred under the no-model instruction.
Changes are uncommitted in `unit/fp-P6g`; no main-checkout writes.

## FP P6q: per-unit v5 reservation and approved C078 absence rule

**Status (2026-10-20): implemented and locally verified; production retry/build
remain prepared only.** The [P6q handoff](../research/FP/units/P6q-run.md)
records the frozen 188-unit v5 scope, new hashes and coordinator approval on
Gary's delegation for scope SHA-256
`fea96d9f4e0a13f0313ffaa0ec26b6fb0c5147b55f8f822724ed21bb0a5a70ed`.
The same 2,155,532-token cap applies. Reservations are
236,918–251,998 tokens, each derived from its unit's admitted byte-token upper
bound including CLI overhead/margin. Every continuation must fit that same bound.
At 6,400 charged tokens per unit, all 188 fit (1,203,200 total); this forecast
is verified with the real job loop and offline fake executor.

C078 copies the six exact standing gaps into `case_result.stated_limits` and can
pass after independent review of every required text. Additional omissions or
incomplete processing/review still give unknown; incomplete probes still apply
`ledger_overrides` in memory. General graph-tool coverage remains conservative.
No actual source reviews or production labels were created.

Graph suite: **93 passed / 236 deselected**, exit 0. The pinned-CLI ten-scenario
fake-provider table plus repeated and oversized continuation probes are in
[P6q dispatch checks](../research/FP/units/P6q-dispatch-checks.json). Historical
v3/v4 bytes and accounting remain auditable through exact source archives.
No cloud model request, production extraction/build, main-checkout write or
commit. Owner: coordinator / Gary. Changes remain in `unit/fp-P6g`.

## FP P6p: frozen quote-strict retry (historical; superseded by P6q)

**Status (2026-10-20): preparation complete; no cloud request or production
retry/build.** [P6p-run.md](../research/FP/units/P6p-run.md) records exact commands,
outputs and stop rules. Coordinator approval on Gary's delegation binds scope
SHA-256 `c4b5db225a96b6eca1c3b0d53daf59b4680d171689c60e9662ac5620a39fa8c5`
to exactly 188 quote-only failures / 10 books / 215,505 source tokens, capped at
2,155,532 remaining provider tokens. The eight endpoint failures remain excluded,
including four mixed-error cases. V4 appends a strict quoting rule and preserves
every v3 transport setting; the offline freezer exited 0 with no pending items.

Two audited runs can now build a new graph generation with all 631 units / 819
extraction records; superseded raw outputs remain recorded. V3 artifacts and the
P6n graph/run are preserved. With a 2,128,000 reservation, the next invocation
cannot start after charged usage exceeds 27,532, so this job likely stops before
all 188 units return; an incomplete run cannot be built. Graph suite: **83 passed,
236 deselected**, exit 0, including loopback wire tests and 12 new retry cases.
Owner: coordinator / Gary. Changes uncommitted in `unit/fp-P6g`.

## FP P6o: semantic review and C078 harnesses

**Status (2026-10-20): implementation and real dry runs complete; full graph
acceptance remains blocked.** The [run handoff](../research/FP/units/P6o-run.md)
records exact future coordinator commands and the
[remaining prerequisites](../research/FP/units/P6o-left.md). No model call, graph
review application, main-checkout write or commit occurred in P6o.

The built P6n graph has 631 units / 1,672 nodes / 498 assertions, with 0 trusted
and 0 reviews. New harnesses prepare hashed full-original review packets for
Fable 5.1 and Codex GPT-6 Astra, with one reconciliation and unresolved
rejection/0. The semantic dry run wrote 498 packets: 996 initial / at most
1,992 CLI invocations, estimated 6,180,542 / 14,353,084 tokens. These byte-based
estimates exclude hidden context and reasoning; recorded actual calls/tokens
are zero. Packet hash stability and the unchanged extraction profile passed.

C078's dry run honestly reports 0 supported candidates and 12 provisional
absence + 12 incomplete packets. At the P6o dry run, all real units carried source
omissions that blocked absence under its then-current contract; no final fixture
was manufactured. P6q now applies Gary's approved standing-limit rule in C078;
actual source reviews and a complete fixture remain outstanding. A clean synthetic 36-case fixture passes the actual
C078 gate with fake reviewer processes. Full graph suite: **63 passed, 236
deselected, 8 setup errors** (loopback binding denied); all 19 new harness cases
passed. [Test output](../research/FP/units/P6o-graph-tests.txt),
[sanitized dry-run evidence](../research/FP/units/P6o-dry-run.json).
Owner: coordinator / Gary. Changes remain uncommitted in `unit/fp-P6g`.

## FP P6n: attested v3 scope and extraction handoff (historical)

**Historical P6n status (2026-10-20): offline freeze and command preparation complete; graph
suite blocked by sandbox loopback permission.** Coordinator approval on Gary's
delegation is recorded for the new exact scope SHA-256
`bac9e15b66bb6500be3e8806657c619118dae720cd552741b383628aaef8fecf` in
[P6n-approval.json](../research/FP/units/P6n-approval.json). The
[run handoff](../research/FP/units/P6n-run.md) supplies the exact extraction/build
commands, private output paths, stop states and safe-resume limits.

The coordinator's [live attestation](../research/FP/units/P6m-live-attestation.json)
reports one synthetic Haiku request / one relay dispatch. V3 verifies the
approved **two-dispatch per-invocation bound**, retaining the legacy
single-request flag as false. All **17 sources / 631 units / 662,382 M3 source
tokens / 6,141,862 total cap** are unchanged; the **2,128,000** reservation is
drawn from that total. The previous pending v3 scope and all pinned graph code
and profiles are preserved. New scope readiness/profile verification passes.

Graph suite: **44 passed, 236 deselected, 8 setup errors**, exit 1; all eight are
`PermissionError` binding `127.0.0.1` under this sandbox. The required graph test
gate remains unmet; rerun in an environment permitting loopback listening.
[P6n test output](../research/FP/units/P6n-graph-tests.txt).
No P6n cloud model request, extraction, production DuckDB build, main-checkout
write or commit. Owner: coordinator / Gary. Next: clear the test gate before
executing the prepared command. Semantic review and C078 acceptance remain later
work. Historical relay implementation evidence:
[P6m report](../research/FP/units/P6m-dispatch.md),
[review](../research/FP/units/P6m-review.md).

## FP P6l: graph transport v2 candidate

**Historical P6l status (2026-10-20): v2 hard two-request bound FAILED.**
Current v3 attestation and remaining P6n test gate are recorded above.
The v2 candidate adds P6k's nonessential-traffic/nonstreaming-fallback controls,
a canonical UTF-8 input pre-check with 50,000-byte CLI allowance, and a durable
2,128,000-token invocation reservation. All transport errors now retain that
entire reservation, including partial usage with a reported model. The receipt
records CLI turns with their explicit counting limitation and fails counts above
two. Repeated output-limit replies still cause **four provider requests**, even
with explicit `--max-turns 1`; detection is retrospective and does not enforce
the target. [Report](../research/FP/units/P6-transport-bound-v2.md),
[remaining work](../research/FP/units/P6l-left.md).

V1 profile/scope are unchanged. The candidate
[v2 scope](../research/FP/units/P6-scope-v2.md) preserves all 17 books / 631 units
and 662,382 M3 source tokens. Its unchanged forecast-plus-headroom formula gives
**7,205,862 tokens**, up 1,064,000 from v1's 6,141,862 due to the doubled reserve.
Coordinator attestation stays false; no extraction approval or running job is
transferred. Graph tests: **41 passed, 236 deselected**. The final-pin original
ten-scenario harness passes its count checks: 11 provider requests total, every
admitted case ≤2, oversized input 0. Repeated-limit counterexamples still fail
the universal bound (four requests each).

No cloud model request, selected-source extraction, `accept-graph.sh`,
main-checkout write or commit. Owner: coordinator / Gary. Next: a shared hard
dispatch guard and a bound on every continuation's input, then version/refreeze,
retest, coordinator attestation and Gary's exact scope-hash approval.
Historical evidence: [P6i](../research/FP/units/P6i-report.md),
[P6j](../research/FP/units/P6j-dispatch.md),
[P6k](../research/FP/units/P6k-dispatch.md).
## FP AB6 checker schema compatibility

**Status 2026-10-21:** Implemented in the AB1 worktree; uncommitted. Codex
checker/recheck evidence now selects passage/quote/offset hints; the harness
fills and audits unit/source/revision/locator/hash. A strict schema guard runs
at every native Codex argv boundary. Claude contracts remain unchanged.
Guarded real dry runs make zero attempted subprocess/model calls; all 74 real
pairs and both task sets match AB5 byte-for-byte, and all 1,128 files in the
read-only AB2/AB4/AB5 directories remain unchanged. New schema hash and receipts
are bound in the freeze draft; live commands now target fresh AB6 folders.
See [AB6-run.md](../research/FP/answer-benefit/AB6-run.md). Next: separately
authorized remaining authoring and checker budget decision, followed by
dependency closure and final freeze. Owner: Gary; reviewed 2026-10-21.

## FP AB5 question/reference harness

**Status 2026-10-21:** Implemented in the AB1 worktree; uncommitted. The guarded
real dry run made zero subprocess/model calls. Re-derived exact/whitespace-only
source spans recover 8 distinct missing items (6 relational, 2 coverage), keeping
all 66 previously accepted pairs unchanged: **74/96 retained**, with only 22
gap-review questions missing. Both saved task sets are reused. The two atomic
witness failures were a harness mismatch for negated bounded absence claims;
positive answer witnesses and full-scope absence checks stay strict.

Reservations are author/reconcile 120,000, tasks 200,000 and check 3,000,000,
the last from the maximum saved AB1/P5F Astra total. A reservation overrun keeps
valid output and continues unless cumulative actual charge exceeds the cap.
Resume retains **2,062,116** prior tokens against **4,000,000**, leaving
**1,937,884**. The 11 author + 10 task calls have a mean estimate of 1,508,776
tokens, leaving 429,108 for checking; their max-observed scenario exceeds the
balance. The historical tool-using Astra proxy for 48 checks does not fit, and
the measured checker reservation prevents even its first call at this balance.
No comparable tool-free checking rate is known. The cap remains unchanged.

[Findings, estimates, verification and exact live commands](../research/FP/answer-benefit/AB5-run.md).
Verification: **165 pytest tests**, **66 manifest self-checks**, Ruff and
whitespace checks pass. All real dry-run source hashes and freeze bindings pass.
Next: separately authorized remaining authoring, and a defensible checker
budget decision based on comparable usage evidence; then dependency closure,
calibration inventory and final freeze. Model-backed review was omitted under
Gary's explicit no-model-call instruction. Owner: Gary; last reviewed 2026-10-21.

## Philosophy phase B: rest of the Falun Dafa archive
**Status:** Built and gated 2026-10-01. **Not promoted:** the gate failed conditions (b), (c) and (f) ([gate report](../data/bench/gate-philosophy-b.md)). The decision is Gary's. Goal file: [2026-09-30-philosophy-phase-b](goals/2026-09-30-philosophy-phase-b.md).

**State:**
- Live `philosophy`: unchanged, 8,432 points. Candidate `philosophy_b`: 52,122 points on the Mac's Qdrant (phase A + 43,690 phase B chunks from 117 works).
- Registry `data/philosophy/works.json` lists the phase B works (319 included, 30 derived, 57 skipped language records); chunks and markdown under `data/{chunks,markdown}/philosophy/`; vector cache `data/philosophy-vectors/` (not tracked).
- No `data-v9.1` release; the installer still defaults to `data-v9`.

**Rows:** done: 1 (Hồng Ngâm), 2 (registry), 3 (match review), 4 (phase A untouched), 5 (ingest), 6 (alignment sample), 7 (reviewed test set), 8 (candidate), 9 (gate report), 10 (fail branch: live unchanged, failure reported), 11 (fail branch: no release), 12 (technical untouched), 13 (tests), 14 (docs, wiki, push).

**Open:**
- Gary's call on `philosophy_b`: promote anyway, keep separate or behind a default filter, or improve retrieval first.
- Missing editions: Hồng Ngâm (Hong Yin) I, II, IV, V in Simplified Chinese and I in Traditional (failed the text check); `hong-yin-iii.zh-Hans` garbled; 52 Vietnamese writings are web shells in the archive; 13 Vietnamese lectures are chapters of collected volumes and are not aligned to them.
- `knowledge_base/chunk.py` drops a section's short final paragraph group (technical and phase A).
- bppc's `~/kb-work/phase-b/` can be deleted once the candidate is decided.

## v9 review fixes
**Status:** Done 2026-09-30. All 15 goal rows pass; Gary then promoted v9 (below). Goal file: [2026-09-30-v9-review-fixes](goals/2026-09-30-v9-review-fixes.md).

**Rows:**
- Done:
  - A1: blind review of the sanity queries;
  - A2: PMBOK diagnosis (the query's wording, not indexing);
  - A4: the rescore, 0.821 (23/28) beside the pre-set 0.793;
  - A7: the u5 worktree, its stash and `data/qdrant-v9-add` removed (the store is in the Trash);
  - B1: subagent-mcp loop fix `6ae599a`;
  - C1–C3: skill rules;
  - C4: skill ledger (`3e2d6db`, `635a4c7`);
  - D1: the Character line.
- A6 promotion: Gary promoted v9 after the goal closed (see [decisions](decisions.md)).
- A3: regression 15/15 byte-identical.
- A5: the `u6c.sh` failure was not reproduced in 13 runs (10 sequential, 3 concurrent), all exit 0 ([report](../data/intake/v9-u6c-flake.md)). Two possible causes remain:
  - the script's first Python block can exit 1 after printing only counts;
  - concurrent runs overwrite each other's shared `/tmp` diagnostic files.

  Neither script is fixed.
- Open, not in this goal:
  - the chunk heading paths repeat `(part 1) (part 1)`, from `knowledge_base/chunk.py`;
  - the four live books with no headings.

**Promoted 2026-09-30 on Gary's call.**
- `developer_knowledge` points to `developer_knowledge_v9`, and v8 is kept for rollback.
- Release [data-v9](https://github.com/gaztrabisme/knowledge-base/releases/tag/data-v9) is published; its four parts match the manifest's SHA-256.
- The installer defaults to data-v9, and main is pushed at `8f058d9`.

**Fixed after promotion (2026-09-30):**
- The installer deleted its extracted snapshot but not Qdrant's own copy of the upload (4.3 GB for full). Fixed 2026-09-30: it now deletes that copy after the point count checks out.

**Open:**
- The five sanity misses (Agentic Mesh, Head First PMP, Python for DevOps, Selling to Big Companies, Fieldbook Companion).
- The `(part 1) (part 1)` heading-path defect in `knowledge_base/chunk.py`.
- The four live books with no headings.
- bppc keeps the `developer_knowledge_v9` collection as the baseline for the next gate. Its build folder `~/kb-work/v9` was moved to bppc's trash on 2026-09-30. Still on bppc and not needed: the old 132,623-point `developer_knowledge` (v7.1), `developer_knowledge_v8`, and `~/kb-work/v8new` (2.6 GB).

## KB v9: 29 new books with heading repair
**Status:** Built and gated 2026-09-30. The gate failed one of its three pre-set conditions; Gary promoted it anyway the same day (see "v9 review fixes" above).

**State at the gate** (before promotion):
- `developer_knowledge_v9`: 286,723 points, which is v8's 266,647 plus 20,076 from 29 new books.
- Gate results ([gate-v9](../data/bench/gate-v9.md)):
  - hard NDCG@10 drop 0.0020 (limit 0.010, pass);
  - hard recall@10 drop 0 (limit 0.005, pass);
  - sanity recall@10 23/29 = 0.793 (threshold 0.80, **fail by one query**).
- Two new domains: `sales` (10 books) and `research-methods` (6). v9 also adds 3 books to `management` and 10 technical titles to existing domains.
- Heading repair is in the pipeline:
  - `knowledge_base/headings.py` checks heading quality and recovers headings. It runs only for books whose headings fail the check.
  - Heading maps for five books are in `data/intake/heading-maps/`.
- Four live books have no headings at all and are listed in `data/intake/heading-exceptions.json` as repair candidates: ai-modern-approach, microservices-design-to-deploy, refactoring, tdd-by-example.

## KB v8: technical shelf and philosophy collection
**Status:** Done 2026-09-28. The Character section is installed in the global CLAUDE.md.

**Current state:**
- `developer_knowledge` is an alias for `developer_knowledge_v8`: 291 books, 266,647 vectors. It was promoted on Gary's decision after failing the dilution rule, 22 of 40 against a limit of 20 ([gate report](../data/bench/gate-v8.md)).
- The `philosophy` collection is live with 8,432 vectors, covering the Original Library, the Tao Te Ching and Zhuan Falun, and is served through `search_philosophy` and `list_philosophy`.

**Next step:**
- Gary reviews the draft Character section: [character-draft.md](character-draft.md).
- Then either the Falun Dafa archive phase B, which ingests the other works into `philosophy`, or the reranker dilution recorded in the gate report.

## KB interface refinement, measured on small agents
**Status:** Done. Main serves the A1 interface (commit 33ff7ba); the LFM2.5 and `claude -p` checks are recorded in [interface-bench.md](interface-bench.md).

Details in [Agent Benchmark](agent-benchmark.md).

## Portable installer hardening — lane A round 2
**Status:** Done 2026-09-28. The scratch Qdrant below was gone by 2026-09-30: nothing listens on 6363, and the only Qdrant process is the live one.

- The lane A fix commit added edition-aware restore/update checks, resumable verified downloads, Qdrant version and process tracking, token scrubbing, proxy handling, and disk-space guards.
- `uvx pyflakes` passed; the full suite passed 58 tests; a local core release install restored 266,647 points and completed its smoke query.
- The scratch Qdrant on port 6363 was left running at the time, because the runner could not send process signals.
