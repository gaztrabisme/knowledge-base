# P6t — C078 absence candidates and exact review prerequisites

Owner: coordinator / Gary. Last checked: 2026-10-21.
Worktree: `/Users/GaryT/Documents/Work/tools/knowledge-base-wt/P6g`, branch
`unit/fp-P6g`. Changes are uncommitted. No model call was made; the graph and
frozen scopes were opened read-only. No main-checkout write was performed.

## Result

The real graph has **25 review records / 16 trusted assertions**. The new
selector inspected **67 frozen scopes / 67 candidates**, found **26 without
structural or unmapped omissions**, and **18 certifiable after pending semantic
reviews**. Eight of the 26 still fail required processing. The selected population
is **12 known-present + 12 no-support + 12 corresponding incomplete probes**;
there is **no absence shortfall**. Four chosen absence requests currently meet the
text certificate; eight still return unknown because they await semantic review.
These remain candidate labels until independent original-text review passes.

The prerequisite file contains **9 distinct assertion IDs**, with **18 initial
reviewer calls × 33,000 measured tokens = 594,000 estimated tokens**. This is an
estimate, excludes repairs and reconciliation, and is not a provider bound. The
runner's older prompt-byte estimate in its dry-run summary excludes reasoning;
use the measured prerequisite estimate when planning this review.

[Selection and dry-run summary](P6t-dry-run.json),
[exact prerequisite IDs, units and case links](P6t-review-prerequisites.json),
[assertion-list CLI dry-run](P6t-review-dry-run.json),
[hash and no-call checks](P6t-checks.json).
The complete packets, certificates and discarded-candidate reasons are under
`data/fp/graph/P6t/c078-dry-run-final/`; that run has `calls: []` and
`tokens_charged: 0`. The assertion-list dry run under
`data/fp/graph/P6t/prerequisite-review-dry-run/` also has zero calls/tokens, and its
nine frozen packet IDs equal the prerequisite file exactly.

## Selection and certificate rules

Candidate definition remains one deterministic alias-absent topic / `APPLIED_TO`
request per registered frozen scope. Every required original is reopened and
hashed; scope membership is never shortened. Counts are scope candidates, not
all possible topic/scope combinations. A scope spanning several books counts
once in the global total and once in each constituent book's row.

Candidates with any non-standing omission other than the dynamic pending-review
count, incomplete processing, processing errors, or ineligible pending assertions
are excluded. Certificates and stored omissions remain intact. The six exact
standing gaps retain their existing treatment and stated limits. Nothing changes
`accept.py`, `GraphTools.complete`, the ontology, ledger, or frozen scope files.
Among eligible candidates, order is pending assertion count, required-unit count,
scope ID, then topic ID. If fewer than 12 qualify, the selector reports the actual
count and shortfall and creates only that many absence cases and incomplete twins;
it never fills the gap with uncertifiable cases. Live review stops before calls
while any prerequisite or population shortfall remains.

All rows below use predicate `APPLIED_TO`. “Clean” means no structural/unmapped
items; “after review” also requires all other certificate prerequisites.

| Book | Candidates | Clean | After review | Chosen |
| --- | ---: | ---: | ---: | ---: |
| ai-powered-search | 6 | 2 | 2 | 1 |
| build-reasoning-model | 6 | 2 | 2 | 2 |
| building-applications-ai-agents | 7 | 5 | 5 | 3 |
| building-reliable-ai-systems | 5 | 2 | 2 | 0 |
| designing-llm-applications | 6 | 1 | 1 | 0 |
| domain-specific-small-language-models | 7 | 5 | 2 | 2 |
| generative-ai-in-action | 6 | 0 | 0 | 0 |
| generative-deep-learning | 3 | 0 | 0 | 0 |
| hands-on-large-language-models | 5 | 0 | 0 | 0 |
| hands-on-rag-production | 7 | 1 | 0 | 0 |
| illustrated-guide-ai-agents | 5 | 1 | 1 | 1 |
| llmops | 6 | 2 | 0 | 0 |
| llms-in-production | 5 | 2 | 2 | 2 |
| natural-language-processing-transformers | 7 | 2 | 1 | 1 |
| strengthening-deep-neural-networks | 3 | 0 | 0 | 0 |
| transformers-in-action | 5 | 1 | 0 | 0 |
| understanding-deep-learning | 3 | 0 | 0 | 0 |

## The 12 chosen absence cases

All have zero structural/unmapped or other non-review blockers. The first four
win on zero pending assertions; the next seven have one pending assertion each;
the final case has two. Required-unit count and scope ID break ties. Full topic
IDs and each selection reason are in [the selection report](P6t-dry-run.json).
`incomplete-NN` uses exactly `no-support-NN`'s request and required originals,
with the existing six ledger-only failure states cycled twice.

| Case | Frozen scope | Required originals | Pending |
| --- | --- | --- | ---: |
| no-support-01 | section-05 | natural-language-processing-transformers-p82 | 0 |
| no-support-02 | section-37 | illustrated-guide-ai-agents-p36 | 0 |
| no-support-03 | section-40 | llms-in-production-p56 | 0 |
| no-support-04 | section-34 | building-applications-ai-agents-p84, building-applications-ai-agents-p85 | 0 |
| no-support-05 | section-12 | build-reasoning-model-p65 | 1 |
| no-support-06 | section-16 | domain-specific-small-language-models-p109 | 1 |
| no-support-07 | section-17 | domain-specific-small-language-models-p127 | 1 |
| no-support-08 | section-24 | ai-powered-search-p155 | 1 |
| no-support-09 | section-33 | building-applications-ai-agents-p33 | 1 |
| no-support-10 | section-42 | llms-in-production-p159 | 1 |
| no-support-11 | section-36 | building-applications-ai-agents-p166, building-applications-ai-agents-p167 | 1 |
| no-support-12 | section-11 | build-reasoning-model-p38 | 2 |

## Exact dry-run commands executed

Run from this worktree root. Outputs are exclusive; use fresh paths for another
run. Both commands below exited 0 without launching reviewers. The final C078
command's prerequisite output is byte-identical to the retained file at
`research/FP/units/P6t-review-prerequisites.json`.

```sh
cd /Users/GaryT/Documents/Work/tools/knowledge-base-wt/P6g
UV_CACHE_DIR=/private/tmp/p6t-uv-cache UV_OFFLINE=1 uv run python -B scripts/fp/graph_c078.py \
  --database data/fp/graph/P6q-v5/graph.duckdb \
  --scope research/FP/units/P6-scope-v3-attested.md \
  --approved-scope bac9e15b66bb6500be3e8806657c619118dae720cd552741b383628aaef8fecf \
  --scope research/FP/units/P6q-scope-v5.md \
  --approved-scope fea96d9f4e0a13f0313ffaa0ec26b6fb0c5147b55f8f822724ed21bb0a5a70ed \
  --catalog /Users/GaryT/Documents/Work/tools/knowledge-base/data/fp/catalog.sqlite \
  --output data/fp/graph/P6t/c078-dry-run-final \
  --review-prerequisites data/fp/graph/P6t/c078-dry-run-final/review-prerequisites.json \
  --dry-run --max-calls 288 --max-tokens 6000000

UV_CACHE_DIR=/private/tmp/p6t-uv-cache UV_OFFLINE=1 uv run python -B scripts/fp/graph_review.py \
  --database data/fp/graph/P6q-v5/graph.duckdb \
  --scope research/FP/units/P6-scope-v3-attested.md \
  --approved-scope bac9e15b66bb6500be3e8806657c619118dae720cd552741b383628aaef8fecf \
  --scope research/FP/units/P6q-scope-v5.md \
  --approved-scope fea96d9f4e0a13f0313ffaa0ec26b6fb0c5147b55f8f822724ed21bb0a5a70ed \
  --catalog /Users/GaryT/Documents/Work/tools/knowledge-base/data/fp/catalog.sqlite \
  --assertions research/FP/units/P6t-review-prerequisites.json \
  --output data/fp/graph/P6t/prerequisite-review-dry-run \
  --dry-run --max-calls 72 --max-tokens 1000000
```

## Prepared review and C078 commands — not executed

The following split preserves the approved **6,000,000 reviewer-token total**:
1,000,000 for prerequisite reviews and 5,000,000 for C078. Calls use the existing
Fable + Astra defaults and blind two-reviewer protocol, one bounded schema repair,
one reconciliation round, durable reservations and stop rules. If a run stops,
reconcile its recorded spending before any resume; do not reset the cap with a
fresh invocation. These caps reserve room for repairs; the 594,000 estimate covers
initial prerequisite calls only.

First review exactly the nine listed assertions. `--assertions` accepts either
this scope-bound manifest or a JSON array of distinct IDs. It rejects unknown,
nonpending, quarantined, superseded or otherwise ineligible IDs before output or
calls, preserves list order, and is mutually exclusive with `--select`. Empty
lists stay empty. The runner reads the graph and writes a fresh review run; it
does not apply decisions to DuckDB.

```sh
cd /Users/GaryT/Documents/Work/tools/knowledge-base-wt/P6g
UV_CACHE_DIR=/private/tmp/p6t-uv-cache UV_OFFLINE=1 uv run python -B scripts/fp/graph_review.py \
  --database data/fp/graph/P6q-v5/graph.duckdb \
  --scope research/FP/units/P6-scope-v3-attested.md \
  --approved-scope bac9e15b66bb6500be3e8806657c619118dae720cd552741b383628aaef8fecf \
  --scope research/FP/units/P6q-scope-v5.md \
  --approved-scope fea96d9f4e0a13f0313ffaa0ec26b6fb0c5147b55f8f822724ed21bb0a5a70ed \
  --catalog /Users/GaryT/Documents/Work/tools/knowledge-base/data/fp/catalog.sqlite \
  --assertions research/FP/units/P6t-review-prerequisites.json \
  --output data/fp/graph/P6t/prerequisite-review-live \
  --max-calls 72 --max-tokens 1000000 --call-token-reserve 64000 --timeout 600
```

After the review reaches `complete` with nine final decisions, append its genuine
consensus rows using the existing graph writer. This preserves prior review
history; rejected decisions remain rejected. No omissions are edited. Do not
apply partial rows and then restart the same pending-only assertion list.

```sh
UV_CACHE_DIR=/private/tmp/p6t-uv-cache UV_OFFLINE=1 uv run python -B -m knowledge_base.graph.cli review \
  --database data/fp/graph/P6q-v5/graph.duckdb \
  --reviews data/fp/graph/P6t/prerequisite-review-live/reviews.json
```

Then rerun selection and perform the original-text C078 check. It recomputes the
real certificates; unresolved prerequisites stop before model calls. Reaching
`fixtures.json` still requires all 36 dual-reviewed labels to be accepted and the
unchanged authoritative C078 gate to pass.

```sh
UV_CACHE_DIR=/private/tmp/p6t-uv-cache UV_OFFLINE=1 uv run python -B scripts/fp/graph_c078.py \
  --database data/fp/graph/P6q-v5/graph.duckdb \
  --scope research/FP/units/P6-scope-v3-attested.md \
  --approved-scope bac9e15b66bb6500be3e8806657c619118dae720cd552741b383628aaef8fecf \
  --scope research/FP/units/P6q-scope-v5.md \
  --approved-scope fea96d9f4e0a13f0313ffaa0ec26b6fb0c5147b55f8f822724ed21bb0a5a70ed \
  --catalog /Users/GaryT/Documents/Work/tools/knowledge-base/data/fp/catalog.sqlite \
  --output data/fp/graph/P6t/c078-live \
  --review-prerequisites data/fp/graph/P6t/c078-live/review-prerequisites.json \
  --max-calls 288 --max-tokens 5000000 --call-token-reserve 64000 --timeout 600
```

## Verification and decisions

Pattern: coordinator-direct, with test-first regressions and real-artifact checks;
no agent delegation or model-based review under the user's no-model instruction.
Grounding: whole local KB/wiki text search for C078, prerequisite, semantic review
and append-only review found `knowledge_base/graph/OPERATIONS.md` and the P6o/P6q
handoffs. General-book cite is null for this repository-specific contract. Reused
scope binding, original-text packets, eligible-assertion selection and the existing
bounded review runner; no new dependency. Independent model review remains deferred
under the no-model constraint; these are uncommitted internal changes, not real
source semantic acceptance.

Key decisions: reject persistent certificate blockers instead of ranking them into
a partial 12; preserve one candidate per frozen scope instead of manufacturing
multiple convenient requests from a small scope; retain explicit graph ingestion
instead of mixing the read-only review runner with database writes. The reviewer
external-effect and crash/resume invariants are unchanged and covered by existing
`test_graph_review_zero_budget_and_durable_admission`, repair-budget, uncertain-call
and read-only-resume tests. The new exact-list CLI tests prove only requested IDs
reach the same protocol and budgets, with no database review-history changes.

Test-first run: **14 failures**, confirming the missing selection report,
prerequisite API, exact-ID packet path and CLI option, and the old behavior of
filling absence populations with permanently blocked candidates. Added a further
11-of-12 shortfall regression. Existing standing-gap tests now explicitly verify
rejected scopes still return unknown with intact omissions and limits, while the
selector reports shortfall rather than choosing them.

Required acceptance command:

```sh
UV_CACHE_DIR=/private/tmp/p6t-uv-cache UV_OFFLINE=1 uv run pytest -q tests -k graph
```

Result: **130 passed / 236 deselected / 5 warnings / 8 setup errors**, exit **1**,
in 126.79 seconds. [Full output](P6t-graph-tests.txt). All **15 new P6t tests**
passed, including exact-list live-protocol tests using local Python fake reviewers.
The eight errors all occur before unchanged relay tests can run:
`ThreadingHTTPServer(('127.0.0.1', 0), Handler)` cannot bind under this sandbox
(`PermissionError: [Errno 1] Operation not permitted`). This matches P6s's
recorded baseline. No tests were skipped or weakened. **The requested all-green
acceptance gate remains blocked by the sandbox's loopback restriction** and must
be rerun where loopback binding is allowed. No application test failed.

SHA-256 checks confirm the graph, both frozen scope files and both prior
`P6s/c078-live` files are unchanged. The graph remains
`1fb3e4666ca077dc4d5ba59ff2dd26edbd55e1440944f9b01a7b81751470ce97`.
No review rows, trusted assertions, certificate omissions or production labels
were created by this work. `git diff --check` passes. No model call, main-checkout
write or commit.
