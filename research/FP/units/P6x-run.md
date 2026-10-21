# P6x — supported C078 cases need reviewed support

Owner: coordinator / Gary. Date: 2026-10-21. Worktree: `unit/fp-P6g`.
P6w changes are retained; all changes remain uncommitted. No model call,
delegated session or main-checkout write.

## Corrected prerequisite

Gary's P6x instruction clarifies P6w's literal full-scope rule. A supported case
needs accepted semantic review of its supporting assertion(s), while neighbours
may remain pending. No-support and incomplete cases still require review of
every assertion in their required units: a pending assertion could contain the
relation whose absence is claimed. The five-tool pending/rejected leak probe
from P6w is preserved.

Fixtures cite original units through `original_text_checks`, rather than storing
assertion IDs. The positive gate therefore requires trusted, non-negated support
for the requested topic/predicate in a cited original, and recorded accepted
review for that support. Trusted evidence elsewhere in a broad positive scope
cannot substitute for the cited original. Pending/rejected neighbours never
supply support. Original hashes, source reopening, independent labels, standing
limits and the 12/12/12 populations keep their existing checks.

`accept.c078` is also the authoritative gate called by `graph_c078.run_fixtures`
before publication. Proposal generation already selects `trusted_assertions`;
the absence prerequisite manifest already selects pending assertions only from
the chosen no-support/incomplete units. No separate tooling policy is needed.

## Key decisions and verification

Pattern: coordinator-direct for this focused correction with deterministic
regressions. Grounded: whole-repository text search for C078, semantic review
and prerequisites found `OPERATIONS.md`, the P6w/P6u/P6t handoffs, the shared
gate and the real saved fixtures. General-book cite: null for this local policy.
Independent model review is deferred under the explicit no-model instruction.
This local, reversible gate change introduces no new external effects,
multi-tenant authorization or recovery behavior.

Rejected: reviewing all assertions in positive required scopes, or even every
assertion in a positive's cited unit. Both would reject valid supported cases
with pending neighbours. Also rejected: accepting any trusted support anywhere
in the scope without checking the cited originals and accepted review history.

Before the production change, the focused regression command returned six
failures and two passes: positive neighbours were rejected, pending/rejected or
unreviewed cited support failed the old full-scope check, and an unrelated cited
original was accepted. After the correction, the focused command (including
broad-scope partial review and source-hash preservation) passes **9 tests**:

```sh
UV_CACHE_DIR=/private/tmp/p6x-uv-cache UV_OFFLINE=1 uv run pytest -q tests/test_fp_graph_accept.py -k 'supported_case or absence_cases or partial_review'
```

The saved `P6u/c078-live/fixtures.json` also passes **36/36** through `c078` using
the real `GraphTools`, source graph and catalog, both opened read-only. Assertion
counts remain **20 accepted / 14 rejected / 595 pending**. This is the C078 gate
only; no full real acceptance command was run.

AST comparison against P6w confirms `audit_review_boundary`, `c078_result`,
`audit_run`, `audit_graph_runs` and `validate_live_contracts` are unchanged.
`git diff --check`, updated test syntax and acceptance `--help` pass.

Required full-suite command:

```sh
UV_CACHE_DIR=/private/tmp/p6x-uv-cache UV_OFFLINE=1 uv run pytest -q tests -k graph
```

Full result: **180 passed / 236 deselected / 5 warnings / 8 setup errors**,
exit **1**, in **464.55 seconds**. All nine focused cases and all ten existing
five-tool pending/rejected leak injections pass. No test assertion failed.
[Captured output](P6x-graph-tests.txt) shows every error is an unchanged relay
fixture failing to bind `127.0.0.1`; no test was skipped or weakened.

SHA-256 comparison confirms **1,655 source input files unchanged**, including
the source graph, both full run directories, C078 fixtures, scope files and
profile JSON files. The main catalog was opened with SQLite `mode=ro`.

The sandbox's existing loopback restriction was reproduced before edits:
`socket.bind(('127.0.0.1', 0))` raises
`PermissionError: [Errno 1] Operation not permitted`.

The all-green graph acceptance criterion remains blocked by that environment
restriction. Next: rerun the same full command where loopback binding is
permitted. Full real acceptance and independent model review remain with the
coordinator. The known-present semantic-review prerequisite is corrected;
no source state or scope was changed to obtain the 36-case C078 pass.
