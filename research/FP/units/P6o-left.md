# P6o — remaining work

Owner: coordinator / Gary. Date: 2026-10-20.

The two harnesses, fake-reviewer regression tests, hashed real dry-run packets
and [coordinator commands](P6o-run.md) are written and uncommitted. **P6o made no
model call and did not apply any graph review.** No main-checkout write occurred.

1. **Clear the full test gate outside this sandbox.** The required command
   `UV_CACHE_DIR=/private/tmp/p6o-uv-cache UV_OFFLINE=1 uv run pytest -q tests -k graph`
   produced **63 passed / 236 deselected / 8 setup errors**, exit 1. All eight
   errors are existing relay fixtures binding loopback with
   `PermissionError: [Errno 1] Operation not permitted`. All **19 new harness
   cases passed**. No assertion failed. [Complete output](P6o-graph-tests.txt).
   Rerun the same suite where loopback listening is allowed; this unit's
   all-green acceptance criterion remains unmet. No test was skipped/weakened.
2. **Run the actual independent semantic reviews later.** There are 498 hashed
   assertion packets, requiring 996 initial CLI invocations and at most 1,992
   with one reconciliation per disagreement. Defaults select Fable 5.1 and
   Codex GPT-6 Astra xhigh. Choose an explicit review spending budget, run the
   prepared command, inspect receipts, then apply `reviews.json` through
   `graph.cli review`. The current authoritative graph still has 0 reviews and
   0 trusted assertions. Actual default CLI/model output interoperability and
   model judgment are deliberately untested here because model calls were
   prohibited; fake processes prove the protocol and failure paths only.
3. **Resolve source/processing prerequisites before a real 36-case C078 gate.**
   Every one of the 631 units has preserved omissions; 196 units also have
   failed extraction states. There is no omission-free required scope. All 12
   proposed absence probes therefore return unknown. Semantic assertion
   reviews do not fix the original-asset/parse/truncation/modality omissions.
   Source repair and a separately recorded scope/generation decision are needed;
   do not clear omissions or rewrite the frozen scope to manufacture absence.
   The current dry run writes 12 provisional no-support and 12 incomplete
   packets; its 12 supported slots are explicitly missing until accepted
   assertions exist. It cannot honestly emit an acceptable production fixture.
4. **After those prerequisites, complete source labeling and acceptance.**
   Rerun C078 dry-run on the applicable graph/scope, obtain exactly 12/12/12
   independently accepted labels with hashed original_text_checks and
   independent_review_record, then run `accept-graph.sh`. A rejected label,
   unresolved disagreement, invalid output, unknown usage or exhausted budget
   does not produce a final fixture. Preserve all stopped/crashed run artifacts;
   no automatic retry or budget reset is implemented.

The sanitized [dry-run report](P6o-dry-run.json) records scope/graph hashes,
counts and estimates. [P6o-run.md](P6o-run.md) distinguishes commands executed
without models from the future coordinator commands. No production semantic
review, independent source label or graph acceptance is claimed.
