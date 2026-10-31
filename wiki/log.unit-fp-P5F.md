# FP P5F branch log

## [2026-10-31] P5Fx | Record figure search as excluded

Owner: Huy / coordinator. Implemented the dated exclusion with fixed approval
binding and count-only trial evidence. Main retains a required fail-closed
exclusion stage; text, occurrence/index, locator and page-read stages remain
required. All 241 focused cases pass; the default MCP/hybrid probe passes for
the worktree and live checkout code. Trial status remains unpassed/unscored.
The shell check's text live gate is blocked by sandbox localhost permissions;
permanent storage is pending, and its exhaustive occurrence audit was interrupted
without a verdict. Original locators pass; separate real-input page reads,
frozen approval and CPU proof also pass. Real-branch merge metadata is blocked; a verified
merge-only bundle contains the conflict-free three-way merge. All unit edits
remain uncommitted; no model call, bppc write, push or trial-directory edit.
[Findings and coordinator commands](../research/FP/units/P5Fx-run.md).
