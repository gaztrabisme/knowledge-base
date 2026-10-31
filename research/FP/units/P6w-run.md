# P6w — scoped graph review and trust-boundary probes

P6x update (2026-10-21): Gary clarified the positive-case prerequisite;
[P6x](P6x-run.md) supersedes the literal full-scope check described below.
This record preserves P6w's original findings and verification.

Owner: coordinator / Gary. Date: 2026-10-21. Worktree: `unit/fp-P6g`,
based on P6v commit `b87e764`. Changes remain uncommitted. No model calls,
delegated sessions, main-checkout writes or real acceptance run.

The coordinator's real command remains [P6v's two-run command](P6v-run.md).
No approved scope, profile, run, graph or fixture is rewritten by this unit.

## Decision and implementation

Source opened read-only: `pi-mind/wiki/decisions.md`, Gary's 2026-10-20
“Graph review, absence rule, re-extraction” decision. Semantic review covers
what the graph check needs; other relations stay untrusted. The gate cites
that decision and reports current accepted/rejected/pending assertion counts,
their reviewed subtotal and total as a stated limit.

Acceptance replaces the global pending-assertion prerequisite with a C078
review prerequisite and a probe of all five unchanged v1 tools. It samples
up to 12 pending and 12 rejected assertions, round-robin by predicate then
stable assertion ID. Each sample generates ten calls: evidence by assertion
ID, evidence/subgraph/coverage/coverage-gaps at both endpoints, and who-tried
in both directions. Named one-unit scopes and actual requirement rows ensure
coverage-gaps exercises an existing requirement rather than a not-found error.

The probes use a disposable copy of the graph. Accepted assertions are made
pending only in that copy, so unrelated reviewed support at the same endpoint
or sharing identical catalog evidence cannot mask a leak. All assertions,
endpoints, extraction states, profiles and existing review records are retained.
The real tool code and original catalog reader execute every call. Responses
must omit evidence and relationships, preserve pending-review uncertainty and
retain the unsupported requirement in coverage-gaps. Errors, omitted results,
trusted evidence/support or a disappeared requirement fail the gate. The source
database remains read-only, and the temporary copy is removed.

Receipt membership, bindings, token caps, historical profile checks, trusted
quote reopening, contract checks, 12/12/12 C078 populations, independent source
labels, original hashes and standing-gap rules retain their existing gates.
No new dependency or schema/tool/profile change is needed.

## Read-only scope finding

The supplied graph has 629 assertions: 20 accepted, 14 rejected, 595 pending.
No-support and incomplete cases each require 14 distinct units containing 15
assertions, all reviewed. Known-present cases name 516 distinct scope units
containing 533 assertions, including 515 pending. Their 12 checked evidence
units contain 39 assertions, including 24 pending. Across all cases, the
required scope union is 525 units / 544 assertions / 515 pending.

Consequently, the request's assertion that every assertion in every case's
required scope is already reviewed does not hold for the known-present cases.
This discrepancy was raised for clarification; the implementation currently
enforces the literal full-scope prerequisite. No review was fabricated or state
changed in the supplied graph.

## Verification and key decisions

Applied dev skill, coordinator-direct with regression tests. Local repository
grounding: graph operations documentation, review/C078 prerequisites, prior P6v
handoff and the original dated decision. General-book cite: null for this
repository-specific policy change. Independent model review is deferred under
the explicit no-model instruction; no agent was launched.

Before implementation, the partial-review pass regression returned exit 2;
an unreviewed extra assertion in a positive's required unit was masked by its
accepted positive (pending returned 2; rejected without review returned 0).
The first focused run after implementation passed all 13 new regressions.
These cover partial-review PASS with counts and source-graph hash preservation,
pending/rejected leaks in each of five tools (ten injected failures), and both
pending and rejected-without-review assertions in C078 required units.

The required full command, with offline dependency resolution and a writable
cache, is:

```sh
UV_CACHE_DIR=/private/tmp/p6w-uv-cache UV_OFFLINE=1 uv run pytest -q tests -k graph
```

Full result: **174 passed / 236 deselected / 5 warnings / 8 setup errors**,
exit **1**, in **386.99 seconds**. All 13 new regressions pass; there are no
test assertion failures. [Captured output](P6w-graph-tests.txt).
The unchanged sandbox loopback restriction was independently reproduced with
`socket.bind(('127.0.0.1', 0))`: `PermissionError: [Errno 1] Operation not permitted`.
No relay test is skipped or weakened.

`git diff --check`, shell syntax and acceptance `--help` pass. SHA-256 comparison
confirms **1,651 input files unchanged**: both complete run directories, the
source graph, C078 fixtures, approved scopes and profile JSON files. AST
comparison with HEAD confirms `audit_run`, `audit_graph_runs`, `c078_result`
and `validate_live_contracts` are unchanged. Source quote checking and all five
tool implementations are unchanged files.

The requested all-green graph suite remains blocked by the sandbox's loopback
restriction. Real acceptance also remains blocked under the literal full-scope
review prerequisite: clarification is still pending for known-present cases.
The coordinator owns that clarification, independent model review and the real
check. This unit does not claim real acceptance PASS.
