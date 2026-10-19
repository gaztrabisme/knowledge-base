# P5F report

Owner: P5F (`unit/fp-P5F`). Status: implementation and locator verification complete; figure/trial acceptance is PENDING.

## Scope and constraints

Implement exact original-source locators, archive-contract figure occurrences and
page delivery, isolated opt-in image search, a frozen deep-learning trial packet,
and `scripts/fp/check-representation.sh`. Originals are read-only. No Docker,
GPU, text collection/alias changes, commits, merges, or pushes are authorized.
The coordinator owns the booked GPU run and Gary approves the frozen trial.

## Plan and evidence

1. Verify the merged Gemma prerequisite and read catalog, archive and M2 artifacts.
2. Build and verify a new exact-match locator generation and CPU figure extraction.
3. Implement evidence/page figure delivery and isolated resumable image jobs.
4. Prepare the trial with the specified reviewers before retrieval or figure search.
5. Run local checks and record pending external gates honestly.

## Key decisions

- Pattern: simulation or probe first; CPU probes establish correctness and runtime.
- The requested report is the durable engineering record; `wiki/` is out of scope.
- No in-place edits to the v10 locator map. Non-exact or non-unique matches stay not found.
- Restart recovery and privacy-scope blob identity require explicit verification.

## Results

- Branch prerequisite verified: `2b35da9` (Gemma switch) is an ancestor of
  `554fd26`, the starting commit of this worktree. The existing registration is
  extended with an explicit vision flag; ordinary text loading retains disabled
  vision/audio. No text search/index/config/MCP server edits.
- Main's `data/bench/gate-v11.json` records PASS for all three text conditions.
  The live alias probe is PENDING: the sandbox denies local Qdrant network access
  (`URLError: Operation not permitted`). No alias change was attempted.
- Trial protocol and original-source hashes written before original figure runs.
  The specified Fable command failed with `Not logged in · Please run /login`.
  Fresh labels, Astra every-label review, freeze and Gary approval remain pending.
  No original figure extraction, image embedding, retrieval or trial was run.
- Synthetic probes pass for exact/ambiguous matches, EPUB Unicode offsets and
  repeated image nodes, rotated PDF raster placements, scope isolation and blob
  corruption. A no-window embedding invocation refuses before creating state.
- Library-wide locator-only CPU construction completed in **892.054627 seconds**
  (14m 52s; Python `time.monotonic`, per-source durations in `P5F/locator-build.log`).
  It inspected **182 PDFs + 134 EPUBs**, 5,238,614,927 original bytes, and wrote the
  separate **217 MiB** `data/fp/p5f-locators-1.sqlite` sidecar.
  Every one of **425,307** frozen catalog chunks has a mapping row: **723 PDF page**
  and **4,691 EPUB resource/offset** exact matches (**5,414 total**, 165 sources);
  **419,893** remain not found. This conservative coverage is 1.27%; Markdown
  conversion/whitespace changes and page-crossing chunks are not fuzzy-matched.
  This is locator timing, **not a figure-extraction timing claim**.
- The sidecar hash is
  `d61cdc901926d63eaf76988474e9a3378ffed711d7e11aa40a18dd6f77bc4ab8`.
  Versioned hashes, inventory/counts and selected-generation pointer are under
  `data/catalog-fp/generations/p5f-locators-1.json` and `representation.json`.
  P2's original database still hashes to
  `128bebd4731169b35fd6974e2576cf99e66a345ff36f26961120b650dfd07d88`,
  matching `data/catalog-fp/storage.json` exactly.
- Coordinator commands, artifact shapes, storage transfer, booking and trial
  procedure are in `P5F/handoff.md`.

## Pending acceptance

- Gemma switch merge prerequisite: verified. Text gate record: PASS; live alias: pending sandbox network access.
- CPU locator generation and verification: PASS; all 316 asset hashes and all 5,414 exact locators reopen correctly.
  Original figure extraction and M2 CPU image proof: pending frozen packet;
  synthetic extraction/delivery checks pass.
- Fable question/label authorship and Astra verification: not yet run.
- Gary approval of frozen trial packet: pending.
- Coordinator's booked GPU collection build and blind trial: pending.

## Integrity and integration decisions

- Source identity: P2 revisions identify frozen indexed text. Original figure
  revisions identify exact PDF/EPUB bytes; the sidecar records the binding rather
  than rewriting the P2 registry. Filename matching is exact slug only; multiple
  original candidates leave page mapping not found.
- Exact means unchanged Unicode text, not whitespace folding or fuzzy overlap.
  PDFs spanning multiple pages or carrying converted Markdown may therefore remain
  not found. EPUB offsets count code points in bs4 text with script/style removed.
- Restart proving test: `test_new_generation_rolls_back_interrupted_asset_and_resumes`
  injects two failures, checks source transactions and immutable v10 bytes, then
  resumes. Blob tests prove scope identity, reuse and corruption detection.
- No live KB/retrieval query was used for implementation grounding: the user's
  pre-run freeze requirement takes precedence; repository contracts, M2 code and
  design-spec sections are the source of record.
- Gateway wiring is coordinator-owned. Evidence sidecar reads use a new v2 envelope
  carrying figures; frozen P2 reads remain v1. The callable is not registered on
  the existing MCP server. P4b must adapt its PDF-first response contract for EPUB.
- Main data/fp is outside this session's writable roots (approval policy: never).
  Generated data is staged under this worktree's gitignored data/fp; permanent
  placement and revalidation remain an explicit acceptance requirement.

## Verification and review

- Focused command: main checkout `.venv/bin/python -m pytest
  tests/test_fp_figures.py tests/test_fp_catalog.py -q`. Latest saved output:
  `P5F/tests.txt` (**27 passed**, 5 upstream PyMuPDF/SWIG deprecation warnings).
- Independent review findings and fixes are in `P5F/review.md`. This independent
  implementation review is not a substitute for the required Fable/Astra blind
  trial work. `git diff --check` and Python compilation pass.
- The image job refuses missing GPU-window IDs before opening vector state.
  CUDA loading rechecks a real Bob booking immediately before loading and before
  every image and upload batch. Figure query encoding is explicitly CPU.
- Resume identity includes model/checkpoint, dimensions, float32 normalization,
  generation, embedding code and package versions. Scoped image bytes are reused;
  occurrences are retained separately. Source transactions roll back on failure;
  receipt-first publication recovers without editing a completed generation.
- CPU timing ledger accounts for handled failures; a hard-killed job has unknown
  tail time and refuses automatic resume until the coordinator reconciles it.
- Required acceptance command **finished with exit 2 (PENDING), failed=[]**.
  Output: `P5F/check-representation.txt`. It confirms all 316 original asset hashes
  and every one of the 5,414 new page/resource locators against the original text.
  No missing external prerequisite is treated as PASS.

## Coordinator next steps

Authenticate the specified Fable CLI, finish original-based fresh questions and
Astra every-label review, freeze the packet, then complete CPU M2 proof and timed
library figure preservation. Move/rebuild the generation and blobs in main's
permanent data/fp and reverify hashes. Obtain Gary's exact-packet approval and
Bob's real GPU booking; run the resumable isolated image job and matched blind
trial. Finish the gateway/P4b adaptation in the coordinator's merge. Exact commands
and artifact formats are in `P5F/handoff.md`.

No commit, merge, push, Docker, GPU use, original edits, text collection/alias
writes or forbidden-directory edits were performed.

## Runtime note

The original locator run used main's `.venv/bin/python`: Python 3.11.5,
PyMuPDF 1.28.2, BeautifulSoup 4.15.0. The shell default has PyMuPDF 1.27.2.2 and
BeautifulSoup 4.14.3. `check-representation.sh` now selects main's environment by
default (override `FP_PYTHON` explicitly). Future generations record parser/runtime
versions in their manifest; this first run's measured versions are recorded here.

The verifier was narrowed to parse the 165 sources that actually have new locators,
while hashing all 316 assets. Two earlier broader invocations were intentionally
interrupted (exit 130): one used the shell parser runtime, and one unnecessarily
parsed unmapped sources. Their partial output is not acceptance evidence. The
final invocation uses the main environment and verifies all 5,414 new locators.

## Final acceptance record

`bash scripts/fp/check-representation.sh`: **PENDING (exit 2), no failed checks**.

| Check | Observed status |
|---|---|
| Original asset hashes | PASS, all 316 |
| New PDF/EPUB locators reopen with exact unique chunk text | PASS, all 5,414 |
| v11 text gate record | PASS in record; live alias probe PENDING (sandbox network denied) |
| Original figure occurrences, blob hashes and trial-subject page delivery | PENDING, frozen questions/labels missing |
| Permanent main-checkout generation/blob home | PENDING, worktree-only staging |
| Frozen Fable questions, Astra every-label review, Gary exact-packet approval | PENDING; Fable CLI not logged in |
| M2-four CPU image embedding correctness run | PENDING, frozen packet missing |
| Booked GPU collection and blind one-subject trial | PENDING, coordinator-owned |

Implementation and synthetic checks are available for review; this is not a claim
that row 9 or the figures half passed. The sparse exact page mapping is a material
limitation to inspect before approving the trial's page-access control. No original
figure-extraction runtime or trial answer benefit has been measured.

## P5Fb — extraction failures (2026-10-16)

Owner: P5F. Status: implementation and synthetic verification complete; the
coordinator owns the library rerun. This section updates earlier CPU proof statements using coordinator
evidence, without claiming library acceptance has passed.

- Grounded in the extractor, builder, archive schemas and consumers. The library
  log ends with `Decompressed data too large for PngImagePlugin.MAX_TEXT_CHUNK`
  and exit 2. The saved CPU receipt reports 743 occurrences / 720 unique vectors
  and 1,036.4809199590018 seconds. No original extraction or embedding is run here.
- Pattern: simulation or probe first, then direct implementation and independent
  code review. Concurrent implementation would share exception/record contracts.
  The earlier freeze restriction still excludes live KB retrieval; repository
  contracts and synthetic fixtures ground this fix. This requested report is the
  durable record; no wiki changes are needed.
- Decision: retain broad catches around native operations, replace silent mask
  loss and raster fallback with explicit located failures. Failed records have
  null blob fields and image asset IDs. Stable reasons aggregate separately from
  exception type/message. Asset failures use exact byte locators; narrower
  failures use known page, resource or figure locators. Pillow limits stay intact.
- Recovery invariant: database/blob-integrity errors, input hash conflicts and
  CPU-cap exceptions escape image handlers. Existing
  `test_new_generation_rolls_back_interrupted_asset_and_resumes` proves repeated
  rollback/resume. Synthetic generation tests will prove failures persist beside
  later healthy assets and manifest counts agree with records.
- Baseline: main's `.venv/bin/python -m pytest tests/test_fp_figure_failures.py -q`
  produced **18 failures** against the coordinator-patched code. Real compressed
  PNG text and bomb headers reproduce Pillow failures without changing limits;
  native-error injections reproduce both `FzErrorArgument` cases and render errors.

### P5Fb result and verification

- Replaced the two coordinator patches with per-operation failure records.
  Mask-combination failures retain no unmasked substitute; raster-decode/PNG
  failures retain no page-render substitute. Each failure keeps the best exact
  original address available: rectangle/page, EPUB parent/node/resource,
  PDF page/xref reference, or complete original byte bounds. The `failure`
  object carries stable `reason` and `stage`, plus exception type and message.
- EPUB image, SVG policy/parse/render, lazy Pillow decode/conversion, PNG save
  and derivative decode errors now continue to later occurrences. Local warning
  contexts turn Pillow decompression warnings into failed images. No Pillow
  decompression, text-chunk or text-memory threshold was raised or disabled.
- Source text parsing also tolerates page/resource errors during extraction.
  Malformed spine entries retain a resource locator and do not hide later
  chapters; malformed unused manifest entries do not prevent valid spine reads.
  Incomplete text parsing leaves chunk mapping not found, protecting uniqueness.
- Failed archive records have null `blob_path`, `blob_sha256` and
  `occurrence.image_asset_id`; no failed-image blob is written. Figure reads and
  page summaries return the failure. Embedding excludes failed records before
  opening image files. Archive schemas enforce the no-pixels failure shape.
- The generation manifest includes `failure_counts` by reason,
  `counts.failed_figures`, and `counts.figures_with_pixels`. `counts.figures`
  includes all successes and failures. Counts are recomputed from durable rows
  after resume. The synthetic six-asset integration build records **5 failures
  and 5 healthy figures**, with the exact expected per-reason totals; it verifies
  schema validation, source hashes, scoped reads and delivery as well as counts.
- Image handlers rethrow CPU-cap and SQLite errors. Blob/storage-integrity errors
  remain outside those handlers. Source hashes are checked before and after
  processing; a changed original stops and rolls back. Failed source-unit
  callbacks also check the cumulative CPU budget. Repeated interruption/resume
  tests retain completed failure rows without duplicated counts.
- Byte-identical copies are extracted once per source/member/scope, with both
  inventory paths retained and hash-checked. This closes a duplicate-figure-ID
  abort found during independent review. The verifier loads only needed PDF
  pages and nearby text, so a known failed page does not break unrelated figures.
- Final focused command: main's `.venv/bin/python -m pytest
  tests/test_fp_figure_failures.py tests/test_fp_figures.py tests/test_fp_catalog.py
  -q` through the dev test wrapper: **76 passed** (49 new failure tests),
  **5 upstream PyMuPDF/SWIG deprecation warnings**, **2.08 seconds** reported by
  pytest. Saved output: `P5F/p5fb-validation/tests.log`.
- All seven changed Python implementation/test files compile; all four archive
  JSON schemas validate; explicit whitespace checks cover the untracked P5F
  files, and `git diff --check` passes. Independent read-only review and its
  closed findings are recorded in `P5F/review.md`.
- Full-library acceptance is **PENDING, coordinator-owned**. The new-generation
  command (`p5fb-library-2`) and count/sample queries are at the top of
  `P5F/handoff.md`. Changed fingerprints deliberately refuse resuming the earlier
  `p5f-library-1` working database. No new original extraction, model loading,
  GPU/Docker/Qdrant use, main-checkout write, commit, merge or push occurred here.
