# P5F independent implementation review

Reviewer: `/root/p5f_review`, a separate Codex session; no edits made by reviewer.
Scope: original locators, figure extraction/delivery, GPU guards and acceptance
instruments. This is not Fable/Astra trial-label review or a trial result.

Pre-registered risks: false PASS from asserted receipts, old chunk IDs on changed
v11 text, privacy-scope leaks, expired bookings, restart publication gaps and
nearby-span verification. All were examined; reported defects were acted on.

| Finding | Resolution and proof |
|---|---|
| Ordinal chunk IDs could attach old pages to changed v11 text | Enrichment requires complete content SHA-256; evidence reads independently check it. Sidecar integration test rejects a changed hash. |
| Nearby PDF blocks differ from layout-preserving page text | Compare exact block rectangle and bytes to original block extraction. Multi-column proving case passes. |
| Query load could select CUDA | Figure-query encoding explicitly loads CPU; loader test preserves text-only default configuration and explicit vision behavior. |
| Window could expire during setup | Recheck immediately before CUDA load and before every encoding/upload batch. Synthetic expiry test proves no load occurs. |
| Publication crash after DB rename stranded results | Receipt precedes rename; recovery verifies the completed DB and republishes records without editing it. Injected-interruption/recovery tests pass. |
| CPU elapsed reset on resume | Separate cumulative timing ledger; handled failures settle elapsed time. A hard kill leaves timing unknown and requires coordinator reconciliation before automatic resume. |
| Portable GPU run reopened absolute Mac originals | GPU verifies approved packet bytes; freeze, CPU proof and final acceptance inspect originals on the Mac. |
| Claimed permanent home could hide an external DB | Database must be a simple relative child with no symlink escape; permanent check uses actual database parent. Path-escape test rejects it. |
| Receipt/score assertions could mask wrong snapshots, vectors or citations | Recompute text metrics; bind logged text/image hits to source hashes and live collection points; inspect CPU vector state; require source revision and overlap with labelled figures. |
| Timing/scoring could accept unrelated figures or negative latency | Finite nonnegative tool times and full booked-window answer timestamps; source-bound labelled-region citations; unresolved scores become zero. |
| Resume could reuse changed image preprocessing | Image job fingerprints code and package versions, model/checkpoint, dimensions, precision, collection and generation. |
| Label checker did not require every labelled page | Astra review page set must cover the question's answer and figure pages. |

The reviewer confirmed the core fixes and identified the final pre-CUDA expiry gap;
that gap is now fixed and covered by a proving test. Final focused regression output
is saved in `tests.txt`. Remaining original runs and human/model judgments remain
pending; no completion claim depends on this review alone.

Disclosure: reviewer accidentally saw three published-query snippets in an
overbroad read-only M2 script search. The reviewer did not author trial questions
or labels, did not review them, and ran no original figure/search/embedding job.
The required Fable/Astra trial reviewers must use separate fresh sessions.

## P5Fb review (2026-10-16)

Reviewer: `/root/p5fb_review`, an independent read-only agent session instructed
by the dev build review gate. Scope: current extractor/source readers, generation
storage/counts, archive schemas, figure reads, embedding selection and acceptance
checks. Expected risks from the pre-build P5Fb report: silent failure loss,
published pixels for a failed image, swallowed run-wide errors and incorrect
durable failure counts. This is implementation review, not trial-label review.

| Finding (all VERIFIED, P2) | Resolution and proving test |
|---|---|
| A malformed unused OPF manifest entry could abort before a valid spine chapter | Per-entry metadata handling; `test_unreferenced_bad_epub_manifest_entry_does_not_hide_valid_spine` and `test_bad_epub_spine_entry_records_failure_and_keeps_next_chapter`. |
| The figure verifier eagerly reread failed PDF pages/text blocks while checking healthy figures | Lazy per-page/per-span verification; `test_generation_verifier_does_not_reparse_failed_pdf_pages` covers page loading and text blocks. |
| Failed source units bypassed CPU checks until a later successful yield | Budget check in the source-error callback; `test_failed_source_units_check_cpu_budget_without_successful_yields` uses a fake monotonic clock. |
| Byte-identical originals with the same source/member generated duplicate figure IDs | Extract once per source/member/scope while retaining inventory paths; `test_identical_asset_copies_keep_inventory_without_duplicate_figure_ids` covers healthy and broken copies. |

The reviewer confirmed the first three fixes and independently reproduced the
final duplicate-member fix with temporary healthy and broken PDFs: one extraction
call, two inventory assets, one occurrence and correct failure counts. Final
review status: all findings closed. Reviewer rerun: **64 passed** across the two
figure test files; the root's broader figure/catalog run records **76 passed** in
`p5fb-validation/tests.log`. The reviewer also verified the post-extraction source
hash guard rejects a mutated synthetic original. Neither session performed a
library extraction, model load, GPU/Docker operation, Qdrant write or commit.
