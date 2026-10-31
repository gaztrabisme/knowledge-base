# FP graph handoff

Current preparation: [G1-run.md](../../research/FP/units/G1-run.md) freezes the
complete original 17-source / 631-unit selection as
[P6y-scope.md](../../research/FP/units/P6y-scope.md), under unchanged quote-strict
profile v5, in one run capped at **6,141,862** tokens. P6y's delegated approval,
real-catalog dry run, reservation/usage forecasts and exact coordinator sequence
are in that handoff. Run it from the **main checkout**, writing under
`data/fp/graph/P6y/`; defaults now select that scope, its recorded approval, run,
graph and `c078-live/fixtures.json`. The old two-run result was lost with its
ignored worktree data. Historical scopes, approvals, profiles and the successful
2026-10-21 receipt remain unchanged; their paired-run acceptance path is retained.
The historical [P6q handoff](../../research/FP/units/P6q-run.md) documents the
188-unit retry, which cannot execute alone without the lost original run.

V5 reserves `2 * (unit_admitted_input_bound + 64,000)` per invocation. The bound
is canonical UTF-8 system/messages bytes plus 50,000 bytes (3,210 measured CLI
overhead + 46,790 margin), with one byte per token as the conservative policy.
The scope freezes every admission; execution reopens originals before output.
Every wire body, including continuations, must fit the same unit bound. P6y's
reservations are 234,296–252,170 tokens. Recorded-mean forecasts fit the approved
cap; they do not guarantee completion at worst-case usage. Stop on the next
reservation that cannot fit; never skip units or silently expand the cap.

Extraction and build reject output inside any linked Git worktree. An intentional
test/disposable output needs `--disposable-worktree /exact/linked/root`; no boolean
or ancestor override is accepted. Symlinks and build staging paths are checked.
`extract-graph.sh --dry-run` validates scope/approval/profile, every catalog original
and input admission, the output location and the CLI pin without output or model
calls. The currently installed CLI may have drifted; G1's live sequence selects
the preserved exact v5 binary rather than repinning it.

This optional package never imports search, embedding or configuration code.
DuckDB is authoritative; read handles use `read_only=True` and never create a
database. Run `uv sync` in the knowledge-base worktree to install the project's
dependencies, including DuckDB 1.5.4. Run the Python commands below with
`uv run python -B` and set `FP_GRAPH_PYTHON="$PWD/.venv/bin/python"` for the shell
entry points. The baseline checker uses its separately pinned Python runtime.

## Freeze an explicit curator selection

Do not run the answer-benefit experiment or choose its held-out sources here.
Provide a JSON selection with:

```json
{
  "scope_id": "fp-P6q/quote-strict-v5",
  "snapshot": "fp-P6q/v5",
  "profile_file": "profile-v5.json",
  "context": {"owner_scope":"gary","project_scope":"fp","privacy_scope":"owner-private"},
  "sources": [
    {"source_id":"book:EXACT-CATALOG-ID","source_revision":"sha256:EXACT-HASH","role":"answer-benefit"},
    {"source_id":"book:EXACT-TRIAL-ID","source_revision":"sha256:EXACT-HASH","role":"figure-trial"}
  ],
  "units": [
    {"unit_id":"stable-unit-id","source_id":"book:EXACT-CATALOG-ID","source_revision":"sha256:EXACT-HASH","medium":"book","locator":{"kind":"legacy-chunk","chunk_id":"EXACT-CHUNK","parent_id":"EXACT-PARENT","page_mapping":"not found"}}
  ],
  "subscopes": [{"scope_id":"case-01","required_units":["stable-unit-id"]}],
  "requirements": [{"set_id":"task-01","requirement_id":"application","topic":"EXPLICIT-ENTITY-ID-OR-UNAMBIGUOUS-ALIAS","predicate":"APPLIED_TO"}],
  "transport_bound_review": {"reviewer":"COORDINATOR","evidence_record":"PATH-AND-HASH-OF-BOUND-VERIFICATION","profile_sha256":"CURRENT-PROFILE-HASH","invocation_bound_verified":true,"max_dispatches_per_invocation":2,"per_unit_input_bound_verified":true}
}
```

This abbreviated shape is not a valid selection: the original full scope needs
14 answer-benefit works plus three distinct trial books; a quote retry needs
the exact 188 approved units and original-run provenance. Each needs exact
revisions and ordered units. Medium values are `book`, `course`, `paper`, `code`.
Optional `omissions` on each unit must describe material unavailable to extraction.
Do not label inaccessible units absent. The freezer fills content hashes and
source-token counts by opening original catalog evidence, then computes the cap.
The complete selected membership, rather than only positive spans, defines absence.

Offline freezing also permits a pending transport review: set
`invocation_bound_verified` to `false` and `evidence_record` to
`PENDING coordinator`, with the current profile hash. The freezer validates and
hashes membership and computes the cap, while recording the pending review.
Extraction still refuses that scope, even when its SHA-256 is supplied.
After verification, freeze a new scope file with the evidence record and obtain
approval of its new hash; never edit an approved frozen file in place.

The profile contains byte pins for the unchanged M3 prompt and validator, copied
M6C adapter, graph code, CLI binary and M3 source tokenizer. M6C has an unborn
HEAD; its actual working-byte hashes are recorded instead of an invented commit.
If code/CLI/tokenizer changes, run the offline profile freezer, prepare a new
scope and obtain a new approval. Never repin the M3 prompt/validator/adapter without
a separately measured profile change; the verifier rejects those changes.

```sh
python3 -B scripts/fp/freeze_graph_profile.py --cli /path/to/claude --tokenizer /path/to/M3/tokenizer/tokenizer.json
python3 -B -m knowledge_base.graph.scope --selection /path/to/selection.json --output /path/to/frozen-P6-scope.md --tokenizer /path/to/M3/tokenizer/tokenizer.json
shasum -a 256 /path/to/frozen-P6-scope.md
```

V2 preserves the original `profile.json` and adds `profile-v2.json`. It disables
nonessential traffic and nonstreaming fallback, checks an allowance of two
CLI turns after completion, and durably reserves 2,128,000 tokens before launch.
Repeated output-limit replies still produce four provider requests; v2 remains
blocked pending a hard dispatch guard. The allowance check detects that breach
and cannot prevent it.
The adapter rejects canonical UTF-8 system/messages bytes + 50,000 bytes of CLI
overhead above 1,000,000 before starting the CLI. See the measurements, margin,
ten-scenario local fixture results and token-count caveat in
[P6-transport-bound-v2.md](../../research/FP/units/P6-transport-bound-v2.md).

CLI `num_turns` is retained with usage in each receipt, and values above two or
unknown fail acceptance. It is turn accounting, not an HTTP request counter;
the local fixture log independently counts actual dispatches. The CLI controls
and measured overhead premise are pinned, and the offline byte bound is not a
measurement of Anthropic tokens. The new frozen scope still awaits coordinator
transport attestation and Gary's approval; offline tests do not authorize an
extraction. The profile freezer refuses overwrite; later changes need another
versioned profile rather than replacing either frozen file.

## Coordinator execution, build and semantic review

Gary, or the coordinator acting on his recorded delegation, approves the final
scope's exact SHA-256 before **any** extraction. The historical v3 approval and exact
commands are in [P6n-run.md](../../research/FP/units/P6n-run.md), with a separate
attested scope that preserves the previous pending scope. The historical first job
completed at 3,986,330 charged tokens; its now-lost graph supplied the P6p
selection. The completed two-run result and its subsequent loss are documented
in G1. Use P6y for the new full rebuild.

```sh
bash scripts/fp/extract-graph.sh --scope /path/to/frozen-P6-scope.md --approved-scope APPROVED_SHA256 --output /path/to/private-run
python3 -B -m knowledge_base.graph.cli build --scope /path/to/frozen-P6-scope.md --approved-scope APPROVED_SHA256 --run /path/to/private-run --database /path/to/private-graph.duckdb
python3 -B -m knowledge_base.graph.cli review --database /path/to/private-graph.duckdb --reviews /path/to/reviews.json
```

Use the same Python with DuckDB for build, review and tools. Raw responses and
provider usage records are separate hashed files. Input/cache/output totals are
reconciled to each receipt. Before each invocation the job persists and fsyncs
the unit's doubled input/output reservation. If the remainder cannot cover the
next unit's reservation, the job stops without skipping that unit. Only recorded known usage releases its unused
portion. Unknown usage retains the full reservation and stops. A crash after
admission leaves a durable unresolved invocation;
the coordinator must reconcile it, never automatically repeat it. A stopped job
cannot silently resume with more budget. Every required unattempted unit remains
pending. Complete jobs are idempotent on re-entry and re-audited before reuse.

Invalid JSON/schema/quote responses are immutable raw records with no assertions.
The M3 ontology includes relations beyond v1 (for example EVALUATED_ON); these
remain in raw responses and appear as ledger omissions. CONTAINS/IMPORTS/DEFINES
from model text also need a structural parser witness and are not trusted as
parsed relationships. Module may mean file, module or class in M3, so it requires
type review rather than automatic relabeling. BlogPost has no shared ontology
equivalent. These omissions force unknown for negative coverage conclusions.

An exact assertion is initially pending semantic review. Each review record has
`assertion_id`, `reviewer`, `verdict` (`accepted`/`rejected`), `rationale`,
`conditions` (possibly empty), `negated` (boolean), and `applicability` (nonempty).
Check both endpoints, predicate, direction, conditions, negation and applicability
against the source. Quote validity alone cannot accept a semantic assertion.
Reviews are append-only, including rejections and reversals. Conditions and
versions distinguish assertions; ingestion does not collapse them.

Entities match explicit identifiers within type, namespace and version first.
Otherwise mentions retain source-local identities. `candidates()` returns at most
12 same-type/name candidates in the chosen namespace; it never merges them.
`resolution()` needs an explicit reviewer and evidence for merge/split redirects;
the original mentions and prior decisions survive. There is no cosine merging.

## Five v1 tools

```sh
python3 -B -m knowledge_base.graph.cli tool --database /path/to/private-graph.duckdb --request /path/to/v1-request.json
```

Requests/responses follow `data/baseline/contracts/v1/`. Source IDs, immutable
revisions and locators enter through approved scope membership; graph tools take
the IDs and selectors in the frozen contracts (which do not add source selectors
to every request). Every returned evidence span reopens through `EvidenceReader`.
Exact verification refers to frozen catalog text. P2 preserves derived indexed
text; original-edition identity and physical-page mappings can remain unknown.
Evidence responses retain derivation and locator limitations.
Owner/project/privacy context must match the stored context. This equality check
does not authenticate callers: the hosting harness remains responsible for login.

`graph_subgraph` honors predicates/direction and query-bound cursors.
`graph_evidence` requires the exact graph revision. `graph_who_tried` takes resolved
Method/Problem IDs, direction, predicate and an explicit scope. Missing typed IDs
make absence unknown. Negative assertions do not establish positive support.
`coverage` resolves a unique topic identity and requires an explicit predicate to
establish support; an omitted predicate yields unknown. `requirement` names the
caller’s requested evidence criterion; this implementation proves predicate-linked
support only, not arbitrary natural-language requirement entailment. Historical
`as_of` filtering is unavailable and returns an explicit error. Certificates expose
all expected/attempted/completed units, omissions, pending review and profile.
Even a completed empty scope returns only no indexed evidence, never a confirmed
gap. `coverage_gaps` requires the named requirement set and returns unmatched
requirements qualified by their processing states.

All reads disclose omitted counts. The evidence/subgraph contracts support
cursors; the other contracts disclose truncation without inventing cursor input.
Long source evidence is returned intact rather than silently cutting characters.

## C078 source-label gate and acceptance

Synthetic regression cases test 12 present, 12 no-indexed-support and 12 incomplete
states, quarantine and paging. They are not independent source study labels.
Provide an external fixture JSON with `scope_sha256`, distinct `label_author` and
`independent_checker`, and exactly 36 distinct `cases`. Each case contains:

```json
{
  "case_id":"negative-01",
  "kind":"no-support",
  "expected":"no-indexed-evidence-in-scope",
  "request":{"schema_version":"mind-tool-request/v1","operation":"coverage","arguments":{"topic":"ENTITY-ID","requirement":"application","predicate":"APPLIED_TO","scope":"case-01","snapshot":"fp-P6g/v1"},"context":{"owner_scope":"gary","project_scope":"fp","privacy_scope":"owner-private"}},
  "original_text_checks":{"stable-unit-id":{"content_sha256":"HASH","review_record":"PATH-AND-HASH"}},
  "case_result":{"conclusion":"no-indexed-evidence-in-scope","stated_limits":["Unavailable to text extraction: image"]},
  "independent_review_record":"PATH-AND-HASH"
}
```

There must be 12 `known-present`/`supported`, 12 `no-support`/
`no-indexed-evidence-in-scope`, and 12 `incomplete`/`unknown`. No-support checks
must cover every required original, not merely graph output. Incomplete cases
reference a `base_case_id` from no-support, use the identical request and include
`ledger_overrides` mapping required unit IDs to missing/locked/failed/skipped/
truncated/pending. The gate applies these changes in memory without mutating the
authoritative graph. Keep the independent review artifacts with the fixture file.
Their identity/independence is an external attestation, not something code can
authenticate. No model reviewers or study answers were generated by P6g.

Gary's 2026-10-20 decision permits C078 no-support labels when independent
review of **every required passage's text** finds no relation. The six exact
standing omissions in `accept.C078_STANDING_GAPS` (image/audio/video unavailable,
archive/parse completeness not found, preserved chunking defects, historical
truncation/exact-quote extent not found) are copied to `case_result.stated_limits`.
The complete original certificate is preserved. The gate recomputes the result
and rejects missing or changed limits. The JSON example's one-element limit list
is illustrative; a real case must copy every standing gap present in its scope.

Any additional omission, processing error, profile mismatch, pending assertion
review, or missing/locked/failed/skipped/truncated/pending unit still yields
unknown. Incomplete cases continue to use `ledger_overrides`; no stored ledger
state is changed. This exception belongs to the independently reviewed C078
fixture gate and proposal packets. General graph-tool coverage keeps its existing
certificate behavior; the standing gaps remain visible there too. A proposal
alone supplies no independent label and never passes final acceptance.

```sh
bash scripts/fp/accept-graph.sh --scope /path/to/frozen-P6-scope.md --approved-scope APPROVED_SHA256 --run /path/to/private-run --database /path/to/private-graph.duckdb --c078-fixtures /path/to/independent-c078.json
```

For a merged graph, repeat `--scope`, `--approved-scope`, and `--run`, paired by
position. Supply every build input exactly once. The shared review/C078 binder
restores build order from `graph_meta.build_runs`, verifies the exact scope set,
profiles, context, snapshots, units and named memberships, and acceptance also
compares each recorded run receipt's SHA-256 and charged tokens. Every stored
response is matched by unit **and profile**, including superseded quarantined
responses. Each run retains its own reservation policy and cap; combined charged
tokens must not exceed **6,141,862**. C078 uses the same canonical approval-set
binding as `graph_c078.py`. See [P6v's exact two-run command](../../research/FP/units/P6v-run.md).

Semantic review follows Gary's 2026-10-20 “Graph review, absence rule,
re-extraction” decision in `pi-mind/wiki/decisions.md`, with the P6x clarification:
known-present/supported cases require trusted support matching the requested
topic and predicate in the originals cited by `original_text_checks`, with
recorded accepted semantic review. Other assertions in those units or elsewhere
in the positive scope may remain pending or rejected; they supply no trusted
support. No-support and incomplete cases require every assertion in their
required units to have a recorded review matching its current accepted/rejected
state. A pending assertion could contain the relation whose absence is claimed.
The shared `accept.c078` gate enforces this rule for acceptance and C078 fixture
publication. The gate also exercises all five v1 tools at up to 12
pending and 12 rejected assertion endpoints, requiring omission/uncertainty
instead of trusted evidence or support. A private graph copy suspends accepted
support during these probes so it cannot mask an untrusted assertion at a shared
endpoint; the input graph is never changed. The receipt cites the decision and
reports accepted, rejected, reviewed, pending and total counts as a stated limit.
Endpoint probes are a bounded sample. [P6x's handoff](../../research/FP/units/P6x-run.md)
records the corrected prerequisite; [P6w](../../research/FP/units/P6w-run.md)
preserves the original scope finding and probe design.

Historical v3/v4 profiles can audit completed receipts under their approved,
transport-attested scopes. The output names each profile version. New extraction
and new freezes still refuse v3/v4. Approved profiles and scopes remain immutable.
`profile-v5-audit-assets.zip` retains the original `accept.py` and `scope.py` bytes
under their existing v5 file pins, with an additional archive hash in the current
verifier. These two offline utilities can evolve. G1 also retains the original
build/CLI/extract bytes in `profile-v5-output-assets.zip`: the verifier checks those
against v5, pins that archive, and separately pins every current output-safety /
default / dry-run replacement plus `outputs.py`. All transport, schema, tool,
prompt, validator and adapter assets retain their original current-file pins.
Changing any safety replacement also requires its explicit verifier pin update;
this is not a general exception to extraction asset validation.

Exit 0 means all gates passed; exit 2 means specifically listed prerequisites are
pending; exit 1 means a checked invariant failed. A default invocation reports the
current approved P6y scope and missing execution/review artifacts. It does not treat
synthetic fixtures, a supplied digest or a planned extraction as Gary's approval.
No answer-benefit or answer-harm measurement belongs to this package.
