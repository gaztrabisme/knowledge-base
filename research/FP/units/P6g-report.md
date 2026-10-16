# P6g — graph store, tools and bounded cloud extraction

Status: implementation locally verified; FP row 11 remains **PENDING**. Owner: P6g implementation agent; extraction approval and execution: coordinator / Gary. Updated 2026-10-17.

## Authorized scope

Implement a self-contained graph package in knowledge-base, the v1 graph and coverage tools, C078 integrity fixtures, a frozen extraction scope and token cap, and `scripts/fp/accept-graph.sh`. Copy useful LitGraph and M6C code with provenance notices. The 2026-10-16 P6g decisions supersede P6's LFM2.5, GPU and template-rerun requirements.

No model requests are authorized for this unit. The coordinator must obtain Gary's approval of the frozen scope and run extraction with its SHA-256. Haiku via the frozen M6C adapter is the main lane; Luna is a second check only, Qwen is fallback. No GPU, Docker, bppc, commit, merge or push.

## Key decisions

- Grounded: main-checkout `data/intake/kbu-2026-10-07/design-spec.md`, “Knowledge graph and coverage”, “Agent tools for every harness”, migration row and C037/C038/C078; this worktree's answer-benefit PLAN/AB0, P1/P1g/P2 reports, catalog, evidence reader and v1 contracts; M3 validator/prompt and M6C adapter/48-unit receipts; LitGraph schema/tools/resolve. Applied the design's separation of exact quotes, semantic support and coverage. No retrieval/model-backed KB search was run under the no-model-request constraint.
- Authoritative storage: DuckDB; invalid raw responses remain quarantined. Exact quotation and semantic review remain separate checks.
- Acceptance must report pending approval/extraction honestly; local fixtures cannot stand in for a production extraction run.
- Recovery invariant: reserve and fsync the indivisible request budget before the external effect; unknown usage or a crash blocks automatic retry. Proved by `test_crash_reservation_survives_and_blocks_automatic_retry` and token/receipt tampering tests. Measurement unit is provider input plus output tokens, including cache writes/reads, not source tokens or currency.
- Context invariant: graph owner/project/privacy must match each request; catalog identity/revision/text hashes must match every evidence read. Proved by contract/context tests and the real-catalog revision/locator test. This is a hosting boundary, not an authentication service.
- P2's exact tier certifies frozen indexed text, often derived text. It does not establish original-edition identity or physical pages; returned derivation and locator limitations remain visible. Graph quote checks retain this boundary.
- M3 permits types/predicates absent from v1. Preserve raw bytes and mark omissions rather than invent mappings or change the frozen prompt. Model-derived structural edges need parser witnesses; ambiguous Module/BlogPost types remain outside trusted assertions. These omissions prevent negative coverage conclusions.
- User instructions supersede skill approval/wiki/reviewer workflows: the implementation request authorizes these reversible edits, wiki edits are prohibited, and no model requests/subagents were used. This requested report is the durable work record. Independent code review is deferred to the coordinator; self-checks are not claimed as independent review.

## Work and evidence

Report created before implementation, as requested.

## Delivered implementation

- `knowledge_base/graph/`: isolated versioned SQL schema, explicit writer/read-only DuckDB reader, immutable raw extractions and mentions, source/version identities, bounded candidate lookup, reviewed merge/split history, assertion quote offsets, conditions/negation/applicability and append-only semantic reviews. No search/embedder/index/config changes.
- Five library/JSON CLI operations: `graph_evidence`, `graph_subgraph`, `graph_who_tried`, `coverage`, `coverage_gaps`. They open catalog evidence, honor typed predicates/direction, check revisions/context and expose omissions. Cursors bind the query, graph generation and current result contents, so review changes invalidate stale cursors. Unknown identifiers and incomplete required units cannot establish absence. Arbitrary requirement entailment and historical applicability filtering are not implemented; the tools expose predicate-linked support and disclose those limits.
- `knowledge_base/graph/vendor/`: byte-identical M6C adapter and M3 prompt; verbatim M3 validator/constants with request code removed. NOTICE includes LitGraph MIT attribution, source path and commit `1820290682cf1e4f424deea2ba2843b51a84d772`. M6C has no HEAD commit; provenance records the unborn HEAD and actual copied byte hashes instead of inventing a commit.
- `knowledge_base/graph/profile.json`: frozen prompt/model/adapter/implementation/CLI/tokenizer pins. Final SHA-256: `c1d794f62a882960da4bcd771e149504d09b64e00ca5b1875c0b06d7c8ff5542`. Profile versioning is reproducible with `scripts/fp/freeze_graph_profile.py`.
- `research/FP/units/P6-scope.md`: honest pending selection, exact candidate trial source IDs/revisions, measured source-token counts, M6C calibration and cap formula, approval/transport gates and stop rule. It is deliberately **not** a frozen approval packet while the curator selection is absent.
- `scripts/fp/extract-graph.sh`: coordinator-only Haiku job; no invocation was made. It requires the matching frozen scope hash, checked original evidence and a transport-bound verification record. It preserves raw outputs and provider accounting, admits one durable reservation at a time, blocks retries on unknown external state and audits resume receipts.
- `knowledge_base.graph.cli`: offline build into a new staged generation, explicit review import and tool dispatch. It never publishes a partial build at the final database path.
- `scripts/fp/accept-graph.sh`: pins/provenance, approval/profile/cap, complete run membership, raw/usage hashes, provider token totals, graph membership, every trusted exact quote, semantic review, actual v1 tool/assertion values, quarantine regression tests and independently labeled C078 source cases. Exit 2 means pending, exit 1 failure, exit 0 all gates passed.
- `knowledge_base/graph/OPERATIONS.md`: explicit coordinator freeze/run/build/review/fixture instructions and supported boundaries.

## Validation evidence

`P6g-acceptance.txt` records the final prepared-runtime invocation:

```sh
FP_GRAPH_PYTHON=/Users/GaryT/Documents/Work/products/litgraph/.venv/bin/python bash scripts/fp/accept-graph.sh
```

The **20 tests pass**; acceptance exits **2 (PENDING)** with no model requests.
The tests include 12 positive, 12 source-negative/empty and 12 incomplete synthetic
coverage probes, plus the source-fixture evaluator itself. These are software
fixtures, **not independent study labels**. All five v1 request/response pairs and
every stored test assertion validate against the unchanged schema pack. A real
frozen `book:lbdl` parent was reopened through the actual catalog and a stale
revision was rejected. Quote corruption, quarantine, pending semantic review,
fuzzy verification, omitted modalities, reversed directions, context denial,
identity ambiguity, explicit paging/stale cursors, wrong approvals, cap admission,
unknown/invalid usage, model/transport faults, interrupted requests and raw/provider
receipt tampering are covered. The token-bound tests use an injected fake
transport; they do not prove the cloud provider's limits.

Direct source comparison confirms byte-identical prompt/adapter and AST-identical
M3 validator/constants. Python AST parsing and whitespace checks pass. No existing
tracked file changed; all deliverables are new within the authorized paths.

Default `bash scripts/fp/accept-graph.sh` also reports missing DuckDB in the default
Python as pending. Local verification used existing DuckDB 1.5.4 / Python 3.14 from
LitGraph's environment without modifying it; JSON Schema checks ran in default
Python 3.11 with jsonschema 4.23.0. A package-install probe into `/private/tmp`
could not reach the package index; no install was made. Set `FP_GRAPH_PYTHON` to a
prepared runtime, and optionally `FP_CONTRACT_PYTHON` to the schema-check runtime.

## Scope and budget findings

The inspected answer-benefit plan delegates the 14-work selection to a later
curator. No frozen selection/units were found in this checkout or main's research
artifacts. The catalog contains 338 books, with no course/paper/repository entries;
it cannot silently satisfy the original 2-book/2-course/8-paper/2-repository target.
An optional clarification was sent; no selection was received during this work.

The candidate trial IDs are `book:d2l-en`, `book:lbdl`, and
`book:understanding-deep-learning`; confirmation is still needed. The full candidate
parent membership totals 1,596 units and 1,238,193 source tokens, counted with M3's
frozen tokenizer using `add_special_tokens=False`. The instrument reads catalog
parent rows per exact source/revision, reopens each with `EvidenceReader`, and sums
the token count; the freezer uses the same counter for the selected units. Exact
revisions, individual counts and tokenizer hash are retained in the scope/profile.

M6C's paired provider/source ratios imply 4,169,907 input and 3,423,745 output tokens
for those candidate parents. The recommendation adds 25% forecast margin plus a
1,064,000-token final-request reservation: **10,556,064 tokens for those candidates
only**. The final cap for the 17-work scope remains pending actual membership.
No new throughput, extraction quality, semantic recall or answer-benefit claim is
made from these extrapolations.

The original M6C CLI returns usage after completion. Offline inspection found CLI
context/output/turn/retry/compaction controls; their use is explicitly versioned in
the profile. That is not proof of a hard provider bound. The runner refuses a scope
without the coordinator's verification record for this exact profile. If a hard
bound cannot be established, the transport must change and a new profile/scope
must be approved before extraction. Post-hoc token accounting is not presented as
a guarantee against overspending.

## Pending coordinator actions

1. Supply the curated 14-work/revision/unit selection and confirm the trial books; resolve the common-text/diversity shortfall through the existing answer-benefit process. This unit did not choose or tune held-out test sources.
2. Verify the exact CLI/provider single-request token envelope, or arrange a proven bounded transport through a versioned change. Freeze the final scope and numeric cap, then put its exact hash before Gary.
3. After approval, run extraction, build a graph and record source-grounded semantic reviews. Obtain the independent 12 present/12 no-support C078 labels and derive 12 incomplete-state probes. The fixture gate checks original unit hashes and full required-unit review membership; reviewer identity/independence remains an external attestation.
4. Perform independent code review and run acceptance with the approved scope, receipt, database and C078 fixtures. Do not infer row 11 completion from the synthetic tests.

No model requests, GPU, Docker, bppc, oMLX, answer experiment, LitGraph edits,
commit, merge or push were performed. No keys were printed. `README*`, `wiki/`,
`Library/`, `.cache/`, and the protected search/embedder/index/config code were not
modified.
