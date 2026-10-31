# Technical Decisions

## Philosophy phase B: gate failed, not promoted (2026-10-01)
**Context:** Conditions set in the Plan Block of 2026-09-30, before any unit ran: (a) filtered 60-query eval, no group loses more than 1; (b) the same unfiltered, no group loses more than 2; (c) reviewed new-works test set ≥ 0.80 overall and ≥ 0.70 per language; (d) ≥ 36/40 aligned section pairs match in a blind review; (e) every included Chinese file passes the text check or is derived; (f) 50 technical queries give identical top-10 results.
**Result:** (a) PASS (no losses; cross +1). (b) FAIL: en 10→7, vi 10→8, zh 11→8, cross 12→11 of 15. (c) FAIL: 52/79 = 0.658 (en 0.750, vi 0.700, zh-Hans 0.526, zh-Hant 0.650). (d) PASS 40/40 (review run 4; runs 1–3 recorded: 26, 33 on a defective packet, 35). (e) PASS 187/187. (f) FAIL 45/50.
**Decision:** not promoted. `philosophy` stays at 8,432 points; the candidate `philosophy_b` (52,122) stays on the Qdrant server for Gary's call; no `data-v9.1` release; installer default unchanged.
**Options for Gary (not decided):** promote anyway (as v8 and v9 were); keep phase B as a separate collection or behind a default filter so unfiltered searches still reach the Original Library first; improve retrieval on the new works before promoting (zh-Hans at 0.526 is the weakest).
**Choices made in the run:**
- One edition per work per language; newest official translation; single-page layout preferred over 2-up and 4-up.
- Traditional Chinese that fails the text check is derived from Simplified with OpenCC and flagged.
- Sections aligned across languages only on evidence; 38 works are unaligned.
- Web-page shells (52 Vietnamese writings and one English) skipped with reasons, not indexed as titles.
- Collection name kept as `philosophy` for any promotion, so the installer needs no change.
**Rejected:** re-sampling the alignment review on the same pairs after a fix (run 4 used a new seed); counting run 2 (its packet was defective, recorded but not used); a fresh Codex session as the blind reviewer when Gemini hit its quota (waited instead); embedding 43k chunks on the Mac CPU beside another session's training (~16 h).
**Evidence:** `data/bench/gate-philosophy-b.md`, `data/bench/gate-philosophy-b/run-20260930T235222Z/`, `data/philosophy/phase-b/`.

## v9 review fixes: rescoring rule and promotion call (2026-09-30)
**Context:** The v9 gate failed sanity recall@10 at 0.793103 (23/29; 24 hits required). The run review asked whether the test queries or retrieval caused the misses.
**Decision:** The 29 sanity queries were reviewed against four written rules (on-topic, self-contained, label answers, label complete) by the Gemini lane. It was blind to the results, and its workspace held only the queries and the books' chunks. The reviewed score is reported beside the pre-set result in `data/bench/gate-v9.md` and never replaces it: v9 stays FAILED under the conditions set before the run.
**Result:** The review changed 4 rows (PMBOK query rewritten, 2 labels fixed, 1 fragment dropped). The reviewed set scores 0.821 (23/28) on the Mac, and the original set reproduces 23/29 there. Of the six original misses, only PMBOK was a bad query; the other five (Agentic Mesh, Head First PMP, Python for DevOps, Selling to Big Companies, Fieldbook Companion) are fair queries that v9 misses.
**Promotion call:** Gary promoted v9 on 2026-09-30, after seeing both numbers. As with v8, the promotion overrides a failed pre-set condition, and the failure stays on record in `data/bench/gate-v9.md`. `developer_knowledge_v8` stays on the server for rollback: point the alias back with `merge_collection.py promote --alias developer_knowledge --to developer_knowledge_v8`.
**Rejected:**
- Replacing the gate result with the reviewed score. The review came after the result was known, so it would move the goalposts.
- Telling the reviewer which queries missed.
- The coordinator's own post-result reading ("4 of 6 misses are label problems"). The blind review contradicted it.
**Evidence:** `data/bench/gate-v9/sanity-v9-reviewed.jsonl`, `sanity-review-report.md`, `pmbok-diagnosis.md`; goal file [2026-09-30-v9-review-fixes](goals/2026-09-30-v9-review-fixes.md).

## v9: gate verdict, not promoted (2026-09-30)
**Context:** The promotion conditions were fixed before the run:
- hard NDCG@10 drop ≤ 0.010;
- hard recall@10 drop ≤ 0.005;
- sanity recall@10 on the new books ≥ 0.80.

**Result:** 0.0020 and 0 pass. Sanity is 23/29 = 0.793, one query short.
**Decision:** v9 is not promoted, and the live alias stays on `developer_knowledge_v8`. Unlike v8, this failure was not overridden inside the run. The call is Gary's.
**Rejected:** promoting on the grounds that one query is noise. The v8 precedent had shown that a failed pre-set rule gets overridden silently, and the plan's decision 6 exists to stop that.
**Note for the decision:** the sanity set was written in one pass by the gate agent and never reviewed. At n = 29, each query is worth 0.034 of recall.

## v9 heading repair: rules first, maps for the rest (2026-09-29)
**Decision:** Heading quality is checked by measurable features, not keyword lists (`knowledge_base/headings.py`, calibrated on the 291 live books). Recovery (EPUB navigation, PDF contents pages and typography) runs only when a book's output fails that check, which keeps every existing book byte-identical by construction. Books the rules cannot fix get a heading map in `data/intake/heading-maps/`: verbatim titles, with anchors placed in the text. A map in the `replace_existing` form is authoritative for three things: the headings, where content starts, and optionally where back matter starts.
**Rejected:**
- Subagents repairing headings book by book with no rules. Nothing would carry over to the next batch.
- Loosening the check until the broken PDFs failed it. Its footnote threshold already sits just above the worst live book, 4.4% against 4.14%.
**Known limit:** the check passes books that still carry some junk headings. The four PDFs passed it while broken, and PMBOK kept only 23 of its 207 navigation entries. Reading the actual headings caught these; the check did not.
**Evidence:** `.claude/plan-goal/verify/u1.sh`, `u3.sh`, `u3_epub.sh`, `u4.sh`, `u6c.sh`; [v9 C2 report](../data/intake/v9-C2-report.md).

## v9 domains (2026-09-29)
**Decision:** Sales, presale, negotiation, consulting and business-writing books go in a new `sales` domain (10 books). Research-methods, privacy and journalism-ethics books go in `research-methods` (6), not in `sales`. The PMP books go in `management`. OCR scans and image-only books are skipped, with no OCR: 5 scans and The Pyramid Principle.

## v9 C2 recovered front matter and audit chapter starts (2026-09-30)
**Context:** EPUB heading recovery runs after the first front/back-matter cut and can restore navigation headings for front matter. Some recovered books have no explicit “Chapter 1” heading, so the ordinary fallback mistakes the book title for the first content section. The critical-thinking PDF opens with the numbered heading `## 1 Seeking Trustworthy Knowledge`; its copyright running header appears later at line 33, but the audit only recognized explicit Chapter/Part labels and H1 chapter starts.
**Decision:** Reapply `strip_front_back_matter` only when heading recovery changes the text. In that recovery-only pass, cut after the leading recognized front-matter headings when no explicit chapter opener exists and preserve the book-title H1. Make the audit use the same `_is_chapter_heading` rule as ingestion so numbered headings are the content boundary.
**Evidence:** Recovery tests cover changed and unchanged EPUB/PDF outputs; `u3.sh` passed with 15/15 existing-book regressions and no newly flagged clean sources. The v9 audit passed with one recorded `getting-to-yes` heading-count exception. Pre-existing data hash check passed 582/582; see [v9 C2 report](../data/intake/v9-C2-report.md).

## Portable installer Qdrant replacement safety (2026-09-28)
**Context:** An installer update may replace the Qdrant executable while a detached process started by an earlier install still has it loaded.
**Decision:** Stop only a process recorded by `qdrant_boot` with the same binary and storage path. If that recorded process will not stop, or the requested Qdrant port is still ready, fail before replacing the binary or writing its version marker. This keeps Windows from failing on a locked executable and prevents Unix installs from claiming a new version while an old process remains active.
**Evidence:** `tests/test_install.py::test_qdrant_binary_is_not_replaced_when_owned_process_fails_to_stop`; cold review found and closed the ignored-stop-result path.

## Laya fit check for search (2026-09-28)
**Context:** `convaiinnovations/laya` is a 421M-parameter English decision model; its multilingual checkpoint is 322M. The technical KB reranks 50 fused candidates with Ettin-150m, and philosophy reranks 30–40 with English Ettin or multilingual BGE. The current technical search gate is the live v8 collection, where hard-set recall@50 is 0.9749 and delivered recall@10 is 0.9521 (a 0.0228 reranker/cutoff gap). The v8 gate's 637 old-book queries cannot measure new-book gains; use its 60 new-book sanity questions and dilution cases too.

**Decision:** Do not replace the production rerankers on model-card evidence. If trialed, use Laya as an isolated reranker arm after the same frozen top-50 Qdrant fusion. Score each `(query, candidate child)` as a two-option relevance decision through `predict_batch`, then sort by the positive-option probability. The SDK supports batching states; a single 50-option `choice` is unsuitable because its option-token budget is shared across labels. Refit the adaptive cutoff because Ettin's score floor of 4.0 has no meaning on Laya probabilities. Keep philosophy separate and use the multilingual checkpoint for non-English queries.

**Fit check:** Volume: 438 old-book hard queries, 199 easy queries, 60 new-book sanity queries, and 40 judged dilution examples; pairwise relevance labels are incomplete, so an IR fine-tune would need new judgments. Latency: search is synchronous; the model must beat warmed end-to-end and rerank-only time on the same device. Breadth: the frozen 50 candidates can all be scored; changes outside top 50 remain unreachable. Budget: Laya is larger than Ettin; GPU and memory cost must be measured under the live stack. Failure: wrong rankings or overconfident thresholds can silently degrade answers. Stability: use the SDK's `predict_batch` and inspect token truncation and score distributions on real child passages before trusting a result.

**Alternatives:** Query-type routing is a possible classifier use, but the agent already chooses between semantic search and exact `grep_books`; the smaller-agent interface trials found added narrowing steps reduced found/cited rates. The philosophy language switch uses a cheap heuristic and has an evaluated Ettin/BGE route. Offline book-domain or intake triage may save curator time, but does not improve search latency. Laya's own card says base checkpoints are weak on a typed-decisions benchmark and require domain calibration; its published speed figures are not a comparison against this KB's rerankers.

**Trial gate:** Run a paired replay on identical fused candidates and parent-level labels; inspect NDCG@10, recall@10, the 40 v8 dilution cases, and warm p50/p95 latency (including model memory and cold load separately). Count query truncation and abstentions; report by old/new-book and query archetype. A reranker-only win cannot repair the v8 ceiling loss. No Laya inference or installation was run in this fit check.

**Grounding:** KB: searched "cross encoder reranking retrieval candidate generation relevance evaluation NDCG latency" → `AI-Powered Search`, ch. 13.8, describes scoring query-document pairs after top-50 retrieval; `Hands-On RAG for Production`, ch. 3, notes that reranking is bounded by first-stage recall. Model and SDK sources: https://huggingface.co/convaiinnovations/laya and https://github.com/NandhaKishorM/laya .

## v8 technical shelf: domain review (2026-09-28)
**Decision:** 166 of the 185 files in `~/Documents/books` are ingested. Of the rest, 2 are byte-identical `-1` copies, 11 are works already indexed, and 6 are philosophy files that go to the separate philosophy collection. Seven domains are new: `frontend`, `design`, `data-engineering`, `data-science`, `cpp`, `reverse-engineering`, `management`.
**Corrections made in review of C1's domain column:**
- `reverse-engineering-cybersecurity` moves from `security` to `reverse-engineering`, beside the other six reversing books.
- Four titles cut short during extraction are restored: `spark-definitive-guide`, `data-science-hard-parts`, `analytics-tools-optimizing-ux`, `reverse-engineering-cybersecurity`.

**Kept as assigned:**
- `fundamentals-computer-graphics` stays in `cpp`; no graphics domain exists and its code is C++.
- `storytelling-with-data` goes to `design`, not `applied-ml` as first proposed. It is a data-visualisation book and sits with the other visualisation titles.

**Evidence:** `data/intake/v8-manifest.json`, `data/intake/C1-report.md`. `scripts/check_intake.py` and `scripts/check_catalog.py` pass. The existing 126 catalog entries and 111 tags are unchanged.

## v8 technical shelf: ingest audit exceptions (2026-09-28)
**Decision:** 165 books are ingested and chunked. Tukey's *Exploratory Data Analysis* is dropped: it is a scanned 711-page PDF with no text layer, so PyMuPDF extracts 0 characters. It gets manifest action `skip-no-text` and would need OCR before indexing.

**Accepted:** the 15 remaining audit flags, all density-only. Each book yields fewer markdown characters per page than the calibrated floor, which is the 5th percentile of the existing books at 1,093 characters per page. For every one of them, the markdown still keeps 81–99% of the text PyMuPDF extracts. The low density comes from diagram-heavy or image-led pages (Refactoring UI, UI Design Principles) or sparse layouts, not from lost text. Per-book evidence is in `data/intake/audit-exceptions.json`.

**Ingest changes (C2):**
- Front- and back-matter rules in `ingest.py` were generalised: explicit chapter headings only, plus the lowercase word-numeral chapters Storytelling with Data uses.
- `chunk.py` now enforces the documented 250/1900-token caps, which it could exceed before.

**Regression guard:** 15 existing books re-ingest byte-identical under the new rules (`scripts/regression_ingest.py`). Existing chunk files were not regenerated, so the live index is untouched.

**Evidence:** `data/intake/C2-report.md`.

## v8 candidate collection merge (2026-09-28)
**Decision:** Build a separate candidate collection by copying the source's Qdrant vector/index/search settings, payload-index schema, and stored points, then merge the embedded candidate points; promote by atomically switching a Qdrant alias. Keep `COLLECTION_NAME` default unchanged and use the existing `KB_COLLECTION` override.
**Rationale:** This preserves stored vectors and payloads without loading models or rewriting the protected live collection. A single alias update then promotes a verified candidate without re-copying it.
**Evidence:** Scratch integration copied 50 source points and merged 20 additions, repaired two deliberately corrupted IDs on resume, exercised collision handling, verified samples, and created/switched/deleted a scratch alias. [C3-report.md](v8/C3-report.md).

## Pipeline

### markitdown over pandoc (v2)
**Context:** pandoc flattened EPUB heading hierarchy (all H1), producing tiny chunks (parent avg 295 tokens, child avg 35). markitdown preserves H1/H2/H3.
**Decision:** Switched to markitdown. Chunk quality jumped to parent avg 467, child avg 187 tokens.

### Custom chunker over Chonkie
**Context:** Evaluated `RecursiveChunker.from_recipe("markdown")`. It splits on heading boundaries but has no parent-child support.
**Decision:** Keep custom chunker. It does heading-aware splitting with parent-child linking, which is our core retrieval pattern.

### Single Qdrant collection over per-domain split
**Context:** Expanding from ML-only to 4 domains. Per-domain collections allow independent rebuild but complicate cross-domain search.
**Decision:** Single collection. Corpus is small (<20K vectors). Cross-domain results are valuable ("regularization" should hit both ML and security books). Domain filtering available via payload field if needed.

## Search Pipeline (v4)

### FastEmbed Qdrant/bm25 over custom regex tokenizer
**Context:** Custom tokenizer was `re.findall(r"[a-z0-9]+")` with hash-based indices. No stopwords, no stemming, hash collisions.
**Decision:** FastEmbed's `Qdrant/bm25` model. Proper tokenization, 29-language stopword lists, no collisions. Drop-in replacement for `text_to_sparse_vector()`.

### DBSF fusion over client-side RRF
**Context:** Had two separate `query_points` calls merged with custom RRF (k=60). Qdrant has built-in fusion via `prefetch` API.
**Decision:** Qdrant's DBSF fusion. Normalizes dense/sparse score distributions automatically. Single API call. Deleted `_rrf_fusion()` entirely.

### MiniLM-L-12 reranker over TinyBERT-L-2
**Context:** FlashRank default `Ranker()` loaded TinyBERT-L-2 (4MB, 2-layer) — weakest tier. Larger models (BGE 568M, Jina 278M) exceed 500ms latency on Apple Silicon.
**Decision:** `ms-marco-MiniLM-L-12-v2` (34MB, 12-layer). Best FlashRank English model. ~50-100ms for 50 candidates on CPU. One-line change.

### rank-T5-flan as future option
**Context:** As we expand beyond ML into security/databases, out-of-domain generalization matters more. `rank-T5-flan` (110MB) has better zero-shot performance.
**Decision:** Deferred. MiniLM-L-12 is good enough for now. Config makes it a one-line swap.

## Search Pipeline (v5)

### Ettin-150m over MiniLM-L-12 / Jina v3 / Qwen3-Reranker
**Context:** MiniLM-L-12 (34MB, FlashRank) was the v4 reranker. Researched modern alternatives: Jina v3 (278M, 0.5856 NDCG@10), Qwen3-Reranker-0.6B (0.5940), Ettin family (6 ModernBERT models, 17M-1B, Apache 2.0, distilled from mxbai-rerank-large-v2).
**Decision:** Ettin-150m (151M, 0.5994 NDCG@10). Beats Jina v3 at half the size. PyTorch at 0.17s/50-docs on Apple Silicon. sentence-transformers CrossEncoder replaces FlashRank (FlashRank has a fixed model list that can't load Ettin).

### Absolute score floor over gap-based cutoff
**Context:** Planned gap detection (1.5x median gap) for adaptive cutoff. Calibrated on 14 diverse queries with full 50-candidate score distributions.
**Decision:** Absolute floor (score >= 4.0) + min results (3). Gap detection triggers at position 1-2 for most queries because Ettin's smooth distributions put the largest gap between #1 and #2 — too aggressive. Score floor of 4.0 perfectly separates nonsense (max 3.68) from real queries (min top score 8.36).

### HyDE/multi-query as agent-provided parameters over local LLM
**Context:** HyDE traditionally requires a local LLM to generate hypothetical answers. Multi-query needs a model to reformulate queries.
**Decision:** Expose `hyde_passage` and `extra_queries` as MCP tool parameters. The calling agent (Claude) generates these directly — zero latency overhead, zero dependency on LM Studio or any inference server. BM25 leg still uses original query for keyword matching.

### ONNX acceleration deferred
**Context:** Ettin-150m (ModernBERT) on ONNX would give 2-3x speedup via `sentence-transformers[onnx]`.
**Decision:** Blocked. `optimum` requires `transformers<4.58`, ModernBERT needs `>=5.2.0`. Hard conflict, no compatible version exists (as of 2026-05-28). PyTorch at 0.17s is fast enough. Revisit when optimum supports transformers 5.x.

### Parent chunk overlap at H2 boundaries
**Context:** Cross-section answers (where the answer spans two consecutive H2 sections) get split across chunks, degrading retrieval for boundary content.
**Decision:** Copy last 2 sentences of each section into the start of the next section (within same chapter). +3.3% chunk count (19,103 → 19,728). PDF-sourced books with empty chapter metadata are skipped (can't determine section boundaries).

### Heading path in embeddings
**Context:** Section titles carry strong semantic signal ("MVCC and Transaction Isolation") but weren't included in the embedded text.
**Decision:** Prepend `heading_path` before `context_text` and `child_text` when constructing the embedding input. Both `index.py` and `remote_index.py` updated in sync.

## Pipeline (v6)

### tiktoken token counting + "Option 1" chunk sizing
**Context:** Chunk sizes were estimated by word count, which undercounted real tokens by ~1.65x — children drifted well past their nominal target. Calibration showed tiktoken `cl100k_base` matches the Jina v5 tokenizer within ~2%.
**Decision:** Count tokens with tiktoken `cl100k_base`. Re-tightened thresholds to **Option 1**: children to a true `CHILD_MAX_TOKENS=250` (sharper match units), `CHILD_MIN_TOKENS=75`; parents kept near their prior effective size at `PARENT_MAX_TOKENS=1900` to preserve returned context. Rationale: the **child is the match unit** (embedded/retrieved/reranked) so it should be tight and focused, while the **parent is the context unit** returned to the agent, so it stays large. Smaller children = more precise reranking without sacrificing the context the agent actually reads.

### PDF heading recovery via PyMuPDF TOC bookmarks
**Context:** v5's known limitation — markitdown extracts PDF body text but drops heading hierarchy, so PDF-sourced books had empty chapter/section metadata. Compared 4 approaches (markitdown-only, PyMuPDF TOC, Docling, heuristic font-size detection) across 3 books.
**Decision:** PyMuPDF `doc.get_toc()` two-pass reconstruction. Inject TOC bookmark headings at their page-start positions; neutralize any body line that already looks like a markdown heading (`^#{1,6}\s` → prefixed with a space) so code comments like `# init` can't masquerade as structure. Body text never contributes headings. Result: 100% TOC coverage on the production PDF set; postgres/dist-sys/owasp/crypto all gained clean chapter/section paths with zero code-comment false H1s. Docling rejected — crashes on macOS MPS backend.

### PostgreSQL Internals → markitdown fallback (CID-font garble guard)
**Context:** postgresql-14-internals embeds subset fonts with no ToUnicode CMap. PyMuPDF maps those glyphs into the Armenian/Hebrew/extended-Cyrillic ranges ("PostgreSQL" → "PostgreԯԭԨ", "2022" → "ҁѿҁ҂"), garbling ~0.3-0.9% of chars including the flagship keyword. v5/markitdown rendered this book cleanly but flat. It's the only book of 46 affected.
**Decision:** Auto-detect garble — if PyMuPDF text exceeds `_GARBLE_RATIO_THRESHOLD=0.002` suspicious glyphs, discard the TOC headings and fall back to markitdown (clean body, no headings). General, not a hardcoded book name, so any future CID-broken PDF self-heals. Trade-off accepted: clean searchable body + intact BM25 keyword match beats structured-but-garbled text, since the agent reads returned snippets directly. Chose clean text over headings for this one book.

### Front-matter strip: position guard on "Chapter N" heading
**Context:** `strip_front_back_matter` used a first-pass "bare Chapter N / numeric heading = first real chapter" heuristic. creativeprojectsforrustprogrammers names real chapters descriptively but reserves "# Chapter N" headings for a back-matter answer key — the heuristic matched that late appendix heading and discarded the entire 713KB book as front matter, leaving only the 23KB answer key (26 chunks).
**Decision:** Only trust a numeric/"Chapter N" heading if it appears within the first 40% of lines; otherwise fall through to the descriptive-heading fallback. Recovered the book to 873 children.

### Index back-matter narrowing + hard-split oversized chunks
**Context:** A book's "Index" back-matter (page-number noise) and monster paragraphs were producing children far over 250 tokens (16.6% over, one 37,249-token chunk — an "# Index" page).
**Decision:** (1) Narrow exact-match back-matter cut to `index`/`subject index`/`author index` only, so mid-book "Index Scans"/"Indexing" headings don't trigger it. (2) `_hard_split_block()` token-bounded splitting of oversized paragraphs — code blocks split by line and re-fenced, prose split by sentence with a word-level fallback for monster sentences. Result: max child 946, p99 255, 3.3% over 250.

### BM25 keyword parameter + metadata-enriched enrichment prompt
**Context:** Two smaller v6 search-quality items.
**Decision:** (1) Expose a BM25 keyword customization parameter on search. (2) Enrichment prompt now includes the chunk's metadata fields (book/chapter/section) so generated context is grounded in document structure.

### Rust corpus expansion (33 → 46 books)
**Context:** Acquired 13 Rust EPUBs (Humble Bundle Packt Rust bundle). Generalized the EPUB ingestion loop to scan all `SOURCE_DIRS` (added `rust/`) rather than only `applied-ml/`.
**Decision:** Folded all 13 into the v6 re-index. BOOKS entries added in sync to both `config.py` and `scripts/remote_index.py`. Corpus is now 46 books, 48,009 vectors.

### Index now, enrich later
**Context:** Re-chunking invalidates the v5 enrichment context_text, which forces re-enrichment of all 47.6K chunks — a 13-20h serial GPU pass that would block every structural v6 win.
**Decision:** Re-index immediately with `heading_path + child_text` (empty context_text), defer enrichment to a separate background pass (`remote_enrich.py`, then re-index enriched chunks). The embedding-text builder already drops empty context_text, so no code change was needed for the index-now path. Structural improvements (tiktoken sizing, PDF headings, Rust books, bug fixes) ship now; enrichment quality returns later without blocking.

## Enrichment / Eval Harness (v6.x — DSPy sprint)

### DeepSeek-v4-flash as the enrichment + DSPy LM (replaces local Qwen)
**Context:** The DSPy plan originally specced local Qwen3.6-27B via llama-server (free on owned GPU, but a ~13–20h serial enrichment pass for 48K chunks). DeepSeek V4 launched cheap with high concurrency.
**Decision:** Use `deepseek-v4-flash` (OpenAI-compatible, `base_url=https://api.deepseek.com`) for both DSPy optimization and the final enrichment. Pricing: input $0.14/M (cache miss), $0.0028/M (cache hit), output $0.28/M — the full 48K enrichment pass costs **under ~$15** and finishes in **~15–45 min** via async fan-out (concurrency cap is **2500** for flash, no RPM/TPM caps, 429 on overflow). This frees the GPU entirely and collapses the serial pass.
**Thinking control:** `extra_body={"thinking": {"type": "disabled"}}` — ⚠️ defaults to ENABLED, so non-thinking must be set explicitly. Task model (enrichment execution, many calls) runs thinking-OFF; MIPROv2 instruction-proposer (few calls) runs thinking-ON for better prompt candidates. `reasoning_effort` (high/max) only applies when thinking is on.
**Wiring:** DSPy→LiteLLM via the OpenAI passthrough (`dspy.LM("openai/deepseek-v4-flash", api_base=..., extra_body=...)`) rather than the native `deepseek/` provider, because the brand-new model ID may not be in LiteLLM's registry yet (would break cost-tracking / strip extra_body).
**Cache ordering:** order enrichment calls by parent so the stable prefix (instruction → metadata → parent_text) is prompt-cached across a parent's children — cache hit is 50× cheaper than miss.

### Extrinsic eval harness, scored at parent granularity
**Context:** Enrichment text is never read by anyone — it only shifts the child embedding. So the metric must be extrinsic (retrieval quality), and the golden set is `query → relevant-chunk` pairs, not `chunk → gold-summary`.
**Decision:** `scripts/eval_retrieval.py` runs the golden queries through the REAL `hybrid_search()` and scores **NDCG@10 / Recall@10 / MRR** plus a **Recall@50 ceiling** (fusion-only, no rerank). Matching is at **parent** granularity — the pipeline dedups by parent and the agent receives parent content, so parent-level is the meaningful unit. The ceiling-vs-delivered gap separates "never retrieved" (embedding/recall lever — enrichment's target) from "retrieved but reranked out" (reranker lever). Added `parent_id`/`child_id` to `SearchResult` (dataclass only; `to_dict` unchanged, so the MCP contract is untouched) so eval can match without re-querying internals.

### Vocab-gap hardening of the golden set (the harness's first real finding)
**Context:** The first golden set was LLM-generated FROM each chunk, so queries inherited the chunk's rare terms. Baseline came back near-ceiling — NDCG@10 0.931, Recall@10 0.975, **Recall@50 1.000**. That means retrieval already wins on chunk-vocabulary queries AND enrichment's lever (recall) is maxed, so the set literally **cannot measure enrichment**.
**Decision:** Build a second set (`golden_queries_hard.jsonl`) that paraphrases each query into developer problem/symptom framing, deliberately avoiding the chunk's signature terminology (`scripts/harden_golden_set.py`). Verified objectively: mean query→chunk content-word overlap dropped **52%** (0.649→0.313). The hard baseline exposes real headroom — **NDCG@10 0.791, Recall@10 0.925, Recall@50 0.960** — with the 15 misses splitting into **8 never-retrieved** (enrichment's target) + **7 reranked-out** (reranker's target).
**Use:** the **hard set is the gate** any enrichment/DSPy change must beat (NDCG 0.791 / MRR 0.747); the **easy set is a regression guard** (don't regress the already-solved case). Both baselines recorded under `data/golden/eval_runs/`.

### DSPy/MIPROv2 did NOT beat the hand-written prompt → ship a manual prompt (gate 2D)
**Context:** Phase 2 ran DSPy on a self-contained mini-retrieval metric: a **frozen distractor background** (~800 chunks, baseline-enriched, embedded once into an in-memory Qdrant with the production dense+BM25+DBSF+Ettin pipeline) plus a **freshly candidate-enriched positive** temp-inserted per query. This makes the global retrieval metric per-example so DSPy can average it, while embedding only one chunk per example. `scripts/dspy_enrich.py` (`--smoke`/`--build-bg`/`--bootstrap`/`--mipro`/`--manual`).
**Finding 1 — hard negatives are mandatory:** A flat random distractor pool scored a useless flat **1.0000** (the positive is the only on-topic chunk, wins trivially). Seeding the pool with each positive's same-book/same-chapter **siblings** (the real competitors) dropped the baseline off the ceiling and made the metric discriminate. Same "measure-the-wrong-thing" trap as the golden-set vocab bias, one level down.
**Finding 2 — DSPy lost:** On the hard pool (100-dev), MIPROv2 (`auto=light`, task-LM thinking-OFF, proposer thinking-ON) tied the incumbent exactly (0.9615 → 0.9615, **Δ +0.0000**). Two hand-written variants beat it: **problem-symptom 0.9678**, query-anticipation 0.9676, baseline 0.9615, entity-dense 0.9461 (the keyword-stuffing variant — worst). BootstrapFewShot also showed no durable gain.
**Decision:** Per the pre-registered gate 2D, **DSPy does not earn its place — ship a hand-written prompt.** The DSPy harness is kept as reusable infrastructure (re-runnable if the corpus/objective changes), but the v6.x enrichment prompt is manual.
**The meaningful signal is directional, not absolute:** the two **problem/query-vocabulary** framings both beat baseline and the keyword-stuffing one lost — 3/3 in the direction Phase-1 theory predicts (match the searcher's vocabulary, since that's how the golden set and real devs phrase queries). Each individual margin (~+0.006) is within the 100-query mini-harness noise, so the mini-harness can *rank* prompts but cannot *confirm* a sub-0.04 win. **The decisive test is the full 48K index** (Phase 3): enrich with the chosen problem-symptom framing, re-index, and require beating the no-enrichment hard baseline (NDCG 0.791) — else enrichment isn't worth shipping and we keep index-now-enrich-never.

### Phase 3 — enrichment LOST the full-index gate → REVERTED, ship no-enrichment (2026-05-30)
**Context:** Per the Phase-2 plan, all 48,009 chunks were enriched with the gate-winning **problem-symptom** prompt (run via the DSPy `Enricher`, Envelope A, on `deepseek-v4-flash` thinking-OFF; ~$13, two passes — the first stalled at 72% on an "Insufficient Balance" API error, resumed cleanly after top-up). Re-indexed on the RTX 5080 (fresh remote qdrant; `remote_index.py` builds `[heading_path, context_text, child_text]`). Then re-ran the eval harness against the no-enrichment baseline.
**Finding — enrichment made retrieval WORSE on the gate:** hard-set **NDCG 0.7907 → 0.7759 (−0.0148)**, **MRR 0.7468 → 0.7267 (−0.0201)**, Recall@10 unchanged (0.925), Recall@50 +0.005. Per-domain NDCG: ml +0.008 and distributed +0.044 (n=6, noise), but **databases −0.060, security −0.061, rust −0.018** — it regressed the largest-n domains. Critically, it *hurt the vocab-gap (hard) set* — the exact case enrichment was supposed to help most.
**Decision:** Per the pre-registered ship rule, **enrichment does not ship. Reverted to the no-enrichment index (NDCG 0.7907).** The repo stays **index-now-enrich-never** for this corpus. The enriched chunks are preserved at `data/chunks_enriched_rejected/` (gitignored) for any future revisit; canonical `data/chunks` were stripped back to `context_text=""` so disk ↔ shipped index stay consistent.
**Why it failed — the lesson:** the mini-harness (Phase 2) gave a **false positive**. An 800-chunk in-memory pool with a single freshly-enriched positive rewards any prompt that makes the positive *distinctive*; the full 48K index instead exposes the real cost — enriching **every** chunk with an LLM-written "problem/symptom" gloss adds correlated, model-voiced boilerplate that **blurs inter-chunk distinctions** and pulls the embedding toward the enrichment's vocabulary rather than the chunk's actual content. Heading-path + raw child text (already in the embed input since v5) carries the signal; the extra LLM sentence is net noise here. This is exactly why the full-index gate was reserved as decisive over the cheap proxy metric — and why the gate was pre-registered before seeing the result.

## Search Pipeline (v6.1 — search-path quality + PostgreSQL rescue, 2026-05-30)

Sprint after the enrichment revert closed that lever. An architecture review (diagram +
live-code read) surfaced five search-path hotspots; each was measured against the registered
golden gate (hard NDCG **0.7907**, easy **0.9311**) — nothing shipped that didn't clear it.
Search-path only, no corpus rebuild, no GPU.

### ⚡2 — long-lived Qdrant client singleton (the headline)
**Context:** `server.py` did `get_client()` … `client.close()` on every MCP search. Pre-flight
measured the real cost: opening a **48K-point file-based collection re-scans all segment
metadata ≈ 5.9 s**. So every search paid that twice (open+close) — reopen-per-call **~10.2 s**
vs reused client **~3.2 s** per query.
**Decision:** `search.py:get_client()` is now a module-level singleton; `server.py` drops the
per-call `close()`. **~3× latency cut, zero quality risk** (identical results — same client, same
data). The architecture review had filed this as a minor tidy-up; measurement made it the
single biggest win of the sprint. Realized when a server next restarts (running servers hold
old code). The file-based singleton holds the lock for the process lifetime — the server must
be down during any offline delete/index (already true).
**Latent follow-up:** the 5.9 s open is a local-mode symptom of >20K points; Qdrant-in-Docker
would make opens instant *and* speed queries — bigger than ⚡2 but more infra.

### ⚡4 — batch the query-variant embeds
**Decision:** `hybrid_search` embeds the primary query + all `extra_queries` in one
`embed_texts` batch instead of one call per variant. Zero risk on the gate/normal path (a
list of one → byte-identical). Batch-vs-single differs by ≤5e-3 only when `extra_queries` is
actually passed (attention masking under padding) — negligible, well below reranker score
gaps. Minor latency win, only on the rarely-used multi-query path.

### ⚡1 — reranker reads heading_path (SHIPPED, mixed per-domain)
**Context:** the dense embedding includes `heading_path`, but the Ettin cross-encoder reranked
**bare `child_text`** (`context_text` empty post-enrichment-revert) — blind to the section
breadcrumb. Fixed `_rerank` to build documents as `heading_path + context_text + child_text`,
mirroring `index.py`'s embed input.
**Result:** **hard NDCG 0.7887 → 0.7921 (+0.0034 over post-postgres, +0.0014 over the 0.7907
gate), MRR 0.7441 → 0.7504; easy 0.9311 → 0.9434 (+0.0123)**, easy databases perfect (1.0).
**Honest caveat — it's a mixed trade, not a uniform win.** On the hard set it helped where
headings are descriptive (rust 0.793→0.823) but *hurt* generic-heading domains (databases
0.848→0.809, security 0.773→0.742, +1 miss). Aggregate clears the gate on both sets, which is
the ship criterion. The dip suggests the `(part N)` suffixes in heading_paths are partly
fighting the reranker — cleaning that noise before reranking is a candidate follow-up.

### ⚡3 — candidate depth 50→75→100 (REJECTED, keep 50)
**Context:** hard fusion ceiling is 0.96–0.97 at k=50, so ~3–4% of positives never reach the
reranker. A cheap no-rerank headroom probe showed real headroom: ceiling @50=0.97, **@75=0.98**,
@100=0.98 (75→100 adds nothing).
**Finding:** the headroom does **not** convert. Full hard eval at candidates=75: **NDCG 0.7921 →
0.7778 (−0.0143)**, Recall@10 0.92→0.905. Feeding the cross-encoder 25 extra candidates adds
more distractors than true positives it surfaces — the reranker gets noisier and pushes
positives out of the top-10.
**Decision:** **Keep candidates=50.** Ceiling recall ≠ delivered NDCG; the reranker is the
binding constraint, not retrieval depth. Added a `--candidates` arg to `eval_retrieval.py` so
the sweep is re-runnable (default 50, pipeline unchanged).

### PostgreSQL 14 Internals — heading rescue + full re-chunk (the one CID-font book)
**Context:** postgres fell back to markitdown (CID-font garble guard, v6) → clean body but
**zero headings**, so its 1,113 chunks carried `heading_path=" (part N)"` / `chapter="0"`, and
`get_chapter`/`list_books` were empty for it — the corpus's worst-indexed book. Pre-flight
showed only **4 of 200** golden queries touch postgres and databases was already at ceiling 1.0,
so this is a **regression-guard + navigation fix, not a metric win**.
**Decisions:**
- **Full path over minimal.** Stripped the 682-line front matter (title page + two TOCs, pure
  navigation noise) and restored structure by promoting the 29 chapter titles — which exist in
  the body as bare `N Title` lines — to markdown headings (a regex pass located all 29 uniquely
  in book order; manual sign-off gate before editing). No OCR: zero content pages were lost, the
  garble is ~0.9% digit glyphs that don't affect search.
- **H1 chapters, not H1-book + H2-chapters.** H1+H2 gives a richer `heading_path`
  ("PostgreSQL 14 Internals > 2 Isolation") but `list_books`/`get_chapter` match `^#\s+` (H1
  only), so H2 chapters wouldn't surface — and widening that regex regresses `get_chapter` for
  every multi-H2 book. Chose **all-H1 chapters** (matches the working database-design book);
  `get_chapter`/`list_books` now work, heading_path = "2 Isolation". The retrieval difference is
  unmeasurable here (4 queries, domain at ceiling).
- **Chunker bug found:** restoring headings alone wasn't enough — `split_large_section` →
  `_force_split` set `heading_path = f"{heading} (part N)"`, but oversized headingless chapters
  had empty `heading`, yielding `" (part N)"`. With headings restored, paths are now informative
  (`"2 Isolation (part 3)"`). (The underlying force-split-clobbers-heading behavior is a known
  limitation for any heading-sparse oversized chapter; postgres now carries the chapter name.)
- **Golden re-anchor.** Re-chunking shifts every parent boundary, so the 4 postgres golden
  `positive_child_ids` (in both sets) dangled; `eval_retrieval.py` *silently skips* queries whose
  positives aren't in the chunk map (would drop databases n=13→9). Re-anchored all 4 by
  `source_text` match — one needed care (the answer passage straddled a chunk boundary; matched
  on the distinctive `cost=21.03..21.04` line + answer prose).
**Result:** re-chunked 135→**143 parents / 1,113→1,160 children**; index 48,009→**48,056**;
`get_chapter`/`list_books` restored (30 entries). **Retrieval-neutral:** identical 15 hard misses
(zero postgres misses in either run), Recall@10 and ceiling unchanged; NDCG −0.0020 from a pure
within-top-10 ordering shift on re-anchored databases positives. Verdict: guard satisfied in
substance — the nav/heading wins are banked, retrieval didn't move.
**Safety:** fresh pre-mutation index backup at `data/qdrant.v6-pre-postgres.bak` (gitignored).
The markdown fix lives in gitignored `data/markdown/` (survives pipeline re-runs since ingest
skips existing markdown, but is lost if regenerated from source — see ops-runbook for re-apply).

## Search Pipeline (v6.2 — measure-first optimization round, 2026-05-31)

### Fresh diagnostic re-anchored the miss taxonomy (8 / 8, not reranker-dominated)
**Context:** entered another optimization round. The v6.1 snapshot read "reranker is the binding
constraint" (from the ⚡3 candidate-depth rejection). A fresh full eval on both gates
(hard NDCG **0.7921** / easy **0.9434**, n=200/201) reclassified the **16 hard misses** as an
even **8 never-retrieved** (not in top-50 fusion — recall/embedding lever) + **8 reranked-out**
(retrieved @50, ranked below top-10 — reranker lever). The "reranker is binding" verdict was
specific to *candidate depth* (more candidates = more distractors); per-miss, the two levers are
**co-equal**. Security/crypto is the weakest domain (NDCG 0.742, `boneh-shoup` ×3) and bleeds on
both. Easy ceiling is a perfect **1.000** → when query vocab matches the chunk, recall is maxed,
so every easy miss is a reranker drop and the hard never-retrieved are *purely* vocab-gap.

### HyDE is NOT a corpus-wide lever — REJECTED both modes (the round's main finding)
**Context:** `eval_retrieval.py` tests the bare-query path, but production exposes `hyde_passage`
(Claude generates it). The 8 never-retrieved looked like textbook HyDE wins, so before paying for
an embedding swap we measured the HyDE-augmented path. Built `gen_hyde.py` (DeepSeek generates a
hypothetical answer from the **query alone** — `source_text` never shown, no gold leakage) +
a `--hyde` flag on the harness.
**Finding:** HyDE **lost** on the hard gate in both variants.

| Variant | NDCG@10 | Ceiling | Misses |
|---|---|---|---|
| Bare query (baseline) | **0.7921** | **0.960** | **16** |
| HyDE replace | 0.7753 | 0.950 | 20 |
| HyDE augment | 0.7809 | 0.955 | 19 |

**Mechanism — a clean domain split:** HyDE helps **ML** (broad conceptual; generated passage lands
near textbook prose — rescued the neural-style-transfer never-retrieved miss, ml ceiling
0.966→0.978) and **harms Rust** (precise borrow-checker/async semantics; generic passage drifts
to wrong chunks — broke 3 working rust queries clean out of top-50, rust ceiling 0.946→0.911).
Of the 8 never-retrieved, augment-HyDE reached only **2/8** at recall, delivered **1/8**.
**Why it loses structurally:** Jina v5's bare-query ceiling is already 0.96 — little recall
headroom to capture — while HyDE's drift cost is real and concentrated in precise-vocab domains.
**Decision:** HyDE does **not** ship as a default. It is a **selective, caller's-discretion** tool
(good on ML-conceptual queries, bad on Rust-precise) — exactly the per-query judgment an agent
should make, never corpus-wide. The 8 never-retrieved are confirmed **real recall failures**:
HyDE, the standard free fix, can't reach them, so the only path to them is an embedding upgrade.

### HyDE replace→augment: a production footgun fixed (search.py, SHIPPED)
**Context:** `hybrid_search` did HyDE by *replacement* — `dense_text = hyde_passage if hyde_passage
else query` — so a supplied passage **removed the original query vector from the prefetch entirely**.
That's the weak variant: when Claude passes a HyDE passage on a query that already retrieves well,
it could silently make results *worse* (the 5 broken queries under replace-mode).
**Decision:** changed to **augment** — the original query is always a dense leg (the anchor); a
`hyde_passage` adds a *second* dense leg via Qdrant multi-prefetch (same mechanism as
`extra_queries`). Strict improvement to the exposed param (0.7809 > 0.7753 when used); the
no-HyDE **gate path is byte-identical** (verified: `dense_texts=[query]` → same two prefetches).
Kept even though HyDE-default lost, because it de-risks the API Claude already calls.

### Reranker input: per-domain heading (`descriptive-heading`, SHIPPED — the round's win)
**Context:** the user pushed back on "swap the reranker" — Ettin-150m is current (2025 ModernBERT),
so *tune before replace*. The `diag_rerank.py` rank-position probe on the 8 reranked-out misses
showed the cross-encoder ranks the positives at 9–28 (close, not fundamentally disagreeing) and —
the smoking gun — **child-only input beat ⚡1's heading-aware input on 7 of 8 misses** (joy-of-crypto
positive 23→9, deep-rl 20→10). ⚡1 shipped heading_path *globally*; the probe showed it helps where
headings are descriptive and hurts where they're formal/generic.
**A/B over both gates (env `KB_RERANK_INPUT`, default now the winner):**

| reranker input | hard NDCG | easy NDCG | note |
|---|---|---|---|
| heading (⚡1 v6.1) | 0.7921 | 0.9434 | global heading_path |
| child (pre-⚡1) | 0.7887 | 0.9311 | loses both — heading carries vocab the easy set + ml/rust need |
| rust-heading | 0.7989 | 0.9333 | wins hard, regresses easy; leaves ml on child |
| **descriptive-heading** | **0.8021** | **0.9379** | **SHIPPED** — heading for {ml,rust}, child for {security,databases,distributed} |

**Decision:** ship `descriptive-heading`. **+0.0100 hard gate** (rescued 2 positives into top-10,
R@10 0.920→0.930) for **−0.0055 easy** — and the easy regression is benign: **easy R@10 unchanged
at 0.975, no positive lost, pure within-top-10 reorder**. It dominates every other variant
(strictly beats rust-heading on both axes). The mechanism: heading_path is a *vocabulary* signal —
it reinforces the match when the query shares the chunk's vocab (descriptive ml/rust titles, and
the whole vocab-matched easy set) and adds orthogonal noise when the heading is formal/generic
(crypto formalism, OWASP section numbers, redis ops) against a developer-symptom query.
**Implementation:** `search.py:_rerank_doc()` — `_GENERIC_HEADING_BOOKS` (14 security/db/dist slugs)
get child-only; everything else (ml + rust) keeps heading. No model swap, no re-index.
**Caveat (anti-overfit):** the per-domain hypothesis rests on the robust cells (ml n=89, rust n=56,
security n=36); databases n=13 and distributed n=6 are noisy and align directionally but don't
drive the decision. The easy guard (R@10 intact) is the check that this isn't hard-set overfitting.
**Supersedes ⚡1** (which is now the `heading` fallback mode, retained for A/B reproducibility).

## Embedding Upgrade + Late Chunking (v6.3 experiment — frontier levers, measured negative, 2026-05-30)

A "research the RAG frontier" session surfaced two Tier-1 levers from the 2025–26 literature: swap
Jina v5 for a higher-MTEB embedder, and adopt **late chunking** (context-aware chunk embeddings
without LLM enrichment). Both were measured against the hard/easy golden gates. **Both rejected.**
Full survey in [rag-frontier-2026.md](rag-frontier-2026.md).

**Hard constraint that shaped candidates:** index on the 5080 GPU, **query on the Mac**. The embedder
must run per-query on Apple Silicon *and* be the same model for index + query (vector spaces must
match). Prunes 4–8B embedders from the query path. Mac-feasible shortlist: Jina v5 (current),
Qwen3-Embedding-0.6B, Jina v3, EmbeddingGemma-300M.

### Stage 1 — embedding swap (naive chunking held fixed; dense model = only variable)

| Hard gate | NDCG@10 | R@10 | R@50 ceiling |
|---|---|---|---|
| **Jina v5-small (kept)** | **0.8021** | 0.930 | 0.96 |
| Qwen3-Embedding-0.6B | 0.7900 | 0.910 | 0.955 |
| EmbeddingGemma-300M | 0.7695 | 0.890 | 0.930 |

**Decision: KEEP Jina v5.** Both candidates lose on the hard gate AND neither lifts the R@50 ceiling
— a "better" embedder retrieves *no more* of the 8 never-retrieved positives, so the swap doesn't
touch the recall problem it was meant for. Easy gate is a three-way tie (~0.9394, R@10 0.980) —
vocab-matched queries are BM25-carried, so the easy set is insensitive to the dense model.
**Mechanism:** Jina v5 is *retrieval-specialized* (`…-text-small-retrieval`, query/passage LoRA) and
is itself built on a Qwen3-0.6B backbone — effectively "Qwen3 + heavy retrieval finetuning," which
beats raw Qwen3-Embedding and general-purpose Gemma on technical-retrieval queries. **MTEB rank ≠
corpus performance.** Retroactively validates the v6.x embedder choice.

> ⚠️ **v6.4 audit caveat — the Qwen3 half of this decision is unproven.** The Qwen3 gap is **0.012**,
> which the [gate audit](gate-audit.md) shows is *below the gate's discrimination floor* (paired MDE
> ≥0.0195 at 80% power even at ρ=0.95; never significance-tested). So Qwen3 is **not reliably worse —
> it's indistinguishable on this gate**, status INCONCLUSIVE pending a paired re-test. Gemma's 0.033
> gap is above the floor, so *that* rejection holds. "Keep Jina v5" still stands as the safe default
> (no evidence to switch), but "Qwen3 is worse" is not established.
>
> ✅ **v6.6 update — re-tested with a paired test on gate v2.** Qwen3 Δ=−0.0084 (n.s., CI upper ≈ 0,
> no upside); **Gemma's gap shrank 0.033→0.011** (the single-label gate had inflated it) and is now
> only *borderline* worse, not a clear reject. Decision unchanged in practice (keep Jina v5), but the
> table above overstates both gaps. See the v6.6 Retest Sweep section.

### Stage 2 — late chunking (the pooling fork)

Late chunking pools each child's token span from the **parent's** contextualized token embeddings —
context without an LLM call. It requires **mean pooling**: incompatible with the **last-token** pooling
of Jina v5 *and* Qwen3-Embedding (Jina staff confirmed v5 dropped late-chunk support for exactly this).
So "best embedder" and "late chunking" are a fork. Tested on the two mean-pool options — Gemma (manual
span-pool, raw-mean space) and Jina v3 (native task-LoRA late chunking). Mechanism unit-tested first:
100% span-location, cos(late, naive-isolated)=0.94 — no alignment bug.

| late − naive (same model/space) | NDCG@10 | R@50 ceiling |
|---|---|---|
| Gemma, with rerank (gate) | **−0.026** | −0.025 |
| Gemma, fusion-only | **−0.064** | −0.025 |
| Jina v3 **native**, fusion-only | **−0.089** | **−0.085** (0.955→0.870) |

**Decision: REJECT late chunking.** Net-negative every way measured — and it *lowers the R@50 ceiling*,
pushing the precise chunk out of the top-50 entirely (not just mis-ranking it). Jina's purpose-built
**native** late chunking hurts the *most* → it's the method meeting the corpus, not a sloppy
implementation. **Mechanism = ConTEB / "Context is Gold"** (arXiv 2505.24782): context-pooling
regresses on extractive/technical-term corpora (their COVID-QA −21 nDCG) because it dilutes the
rare-term signal that jargon queries (`MVCC`, `WAL`, `PyO3`, `nonce`) match on. Our corpus is that
regime; late chunking wins the *opposite* regime (pronoun/reference-heavy chunks needing neighbors).

### Jina v3 non-deployable (independent of quality)

v3 needs transformers **<5.0** (else `all_tied_weights_keys`); the Ettin reranker (ModernBERT) needs
transformers **≥5.x** (`TokenizersBackend`); production Jina v5 needs **≥5.x**. So v3 cannot share a
process with the reranker *or* with v5 — non-shippable in our pipeline regardless of retrieval quality.
(v3-naive fusion 0.6237 / ceiling 0.955 is ~v5-class as a pure retriever, but moot.) Building/eval'ing
v3 required an isolated transformers-4.49 env on both the 5080 and the Mac.

### Reusable infra retained (production-neutral, default-off)

The experiment left clean infrastructure that does **not** change shipped behavior (defaults = Jina v5 /
`developer_knowledge`): `embedder.py` (model registry + per-model encode adapter — prevents the Qwen3
silent-`task=`-ignored footgun, single source of truth for index + query encoding), env-overridable
`EMBEDDING_MODEL/EMBEDDING_DIM/QDRANT_DIR/COLLECTION`, parameterized `remote_index.py`, and
`remote_index_lc.py` (late-chunk / raw-mean indexer). The next embedding experiment is now a one-env-var
change. **Net: both 2025–26 frontier levers measured negative on this corpus — the well-engineered
fundamentals (hybrid + Ettin rerank + structural parent/child chunking) are at/near the ceiling, and
context-adding tricks are the wrong tool for a self-identifying jargon corpus.**

## Gate Audit (v6.4 — audit the evaluator itself, 2026-05-30)

Every prior decision in this file was gated on the golden set. So before trusting it for one more
round, we audited the gate against IR test-collection criteria. Scope: **diagnose + significance**
(not rebuild). Method: deterministic coverage/power stats (`audit_prep.py`) + a paired-significance
harness (`significance.py`, with per-query dumps now persisted via `eval_retrieval.py --per-query`) +
an 8-agent LLM relevance-judging workflow over a stratified 54-query sample. Full report card in
[gate-audit.md](gate-audit.md). **Overall grade: D+.**

**The decisive finding — the gate cannot resolve the deltas it has been adjudicating.** Per-query
NDCG σ = **0.3111** (single-positive NDCG is near-bimodal), n=200. The paired minimum-detectable
effect at 80% power is **≥0.0195 even at an implausible ρ=0.95**, and ~0.045–0.055 at realistic
ρ≈0.6–0.8. The gate has been used to decide gaps of ~0.01–0.012. So:

- **v6.3's embedding-upgrade rejection (0.802 vs 0.790, gap 0.012) is downgraded to INCONCLUSIVE.**
  It is below the floor and was never significance-tested. (Gemma's 0.033 and late-chunking's
  −0.06…−0.09 *are* above the floor — those rejections stand.)
  *→ Resolved in v6.6 (paired re-test): Qwen3 Δ=−0.008 still n.s. but no upside; the gap shrank under
  graded labels. See the v6.6 Retest Sweep section below.*
- **Rule going forward:** never accept/reject on an aggregate delta alone. Require a paired bootstrap
  + sign/Wilcoxon p<0.05 (`significance.py`). The harness and per-query persistence now exist.

**Other findings:** (1) **Label incompleteness** — 100% single-positive over 48k chunks; **44.4%** of
sampled queries retrieved an unlabeled-but-relevant chunk (mean 0.963/query), so NDCG/MRR are
*understated* and the 0.96 R@50 ceiling + "8 never-retrieved misses" may be **label artifacts, not
corpus gaps**. (2) **Query realism LOW** — 100% long why/how questions (median 27 words), **0/200**
short-keyword, **1/200** error-string, **0/200** navigational; the gate under-tests the BM25/sparse
leg and terse-input reranking that real Claude Code queries trigger. (3) **Power skew** —
distributed n=6, databases n=13 are too thin to gate per-domain (retroactively weakens confidence in
v6.2's per-domain reranker split). (4) **The gate's one clear strength:** the hardening step really
does suppress lexical leakage (query↔source overlap 0.65→0.31), so it's a *clean* test of dense
semantic matching — just of that one narrow construct.

**Decision:** the gate stays in service (it reliably catches large regressions and full-book gaps),
but its remit is narrowed: **trust it only for deltas above ~0.02 with a paired test; treat sub-0.02
verdicts as inconclusive.** Remediations (pooled multi-positive labels, new query archetypes, hard
negatives, n→500, paired-test rule) are recorded in the report card, **not yet executed** — this
round was diagnosis. Resource-acquisition thread (IR-eval theory into the KB) deferred pending these
findings, which now tell us exactly what to add.

## Gate v2 — multi-positive re-labeling + missing archetypes (v6.5, 2026-05-31)

The v6.4 audit graded the gate D+ and named the fixes. This round executed two of them (the third,
ingesting IR-eval resources, was deferred). **Production serving path unchanged throughout** — this
is all eval-harness work.

**1. Multi-positive graded labels (fixes label incompleteness).** TREC-style pooling: for each query,
union top-20 parents from 3 retrieval legs off the live index — dense-only, BM25-only, HyDE-dense
(`pool_and_judge.py`; plain fusion dropped as redundant with dense∪bm25). deepseek-v4-flash grades
each candidate 0/1/2 (one batched call/query); gold forced to 2. Result: **mean 2.8 positives/query**
(hard), 2.3 (easy), 3.4 (archetypes). The judge prompt needed a strict rewrite — the first pass
over-labeled at mean 12/query because every pooled candidate is topically related *by construction*;
adding "topical relatedness is NOT relevance, when in doubt choose 0" fixed it.

**2. Judge validated before trusting labels (Phase B gate — PASSED).** Claude blind-regraded 60
grade-stratified triples (`judge_validation_workflow.js`, 6 agents). **within-±1 agreement 100%**,
deepseek precision/recall on the relevant (≥1) decision **0.95 / 0.905**. Exact agreement 68% — the
disagreement is almost all the 1↔2 boundary (deepseek conservatively grades some perfects as partial),
which doesn't create false positives. Verdict: labels trustworthy, no re-pool.

**3. Three new query archetypes (fixes realism).** +240 queries (`gen_archetypes.py`), 80 each:
keyword (terse 2–6 tok), error_symbol (exact `backtick` API/error lookups, seeded from
`chunk_type=="code"`), navigational ("where is X defined"). Main gate **200 → 440**.

**4. Graded eval (`eval_retrieval.py`).** `ndcg_at_k` takes a parent→grade map, gain `2^g-1`, IDCG
over ALL positives (correct multi-positive ideal); reduces exactly to old binary when all grades=1
(unit-tested: 0.919721 both). Added `--by-archetype`.

**Measured (Jina v5 on gate v2):**

| baseline stratum (same 200 hard q) | NDCG@10 | R@10 | MRR | R@50 |
|---|---|---|---|---|
| v1 single-label | 0.8021 | 0.930 | 0.761 | 0.960 |
| v2 multi-positive | 0.801 | **0.980** | **0.875** | **0.995** |

**Audit prediction confirmed: incompleteness deflated recall/MRR/ceiling, NOT NDCG** (the system
already ranked the gold high; it was being penalized for *also* surfacing other valid chunks). The
0.96 R@50 ceiling and "8 never-retrieved misses" were **mostly label artifacts** — true ceiling 0.995.

Per-archetype (n=440, aggregate NDCG 0.7939): error_symbol **0.822**/R@10 1.0, keyword 0.778/R@10 1.0,
**navigational 0.763/R@10 0.925 ← the real gap**. Counter-intuitive and previously invisible: the
BM25 leg handles keyword/symbol queries *well*; **navigational (locating) intent is the weakest** —
the actionable finding the old 100%-why/how gate could never produce.

**Discrimination floor improved ~2×** (`power_analysis_v2.json`): per-query NDCG σ 0.311→**0.244**,
marginal CI ±0.043→**±0.023**, paired MDE@80% at ρ=0.7 0.048→**0.025**. The gate now reliably resolves
**~0.025-class** deltas (was ~0.048). It still does NOT reach 0.015 at realistic ρ — that needs
n→~1000+ or ρ≈0.9. So the v6.4 rule holds, relaxed: **require a paired p<0.05; trust deltas ≥~0.025.**

**Promotion:** v2 sets are now canonical (`golden_queries_hard.jsonl` = 440 baseline+archetypes,
`golden_queries.jsonl` = 201 easy, both graded multi-positive); originals archived as `*_v1.jsonl`.
New reference baselines: `v65-baseline-mainv2.json` / `v65-baseline-easyv2.json`.

**Still deferred:** hard negatives + multi-hop (audit defect #4), n→1000 for 0.015 resolution,
domain-balance (distributed n=7 / databases n=17 still thin), and the navigational weakness now
quantified — all candidates for a future round.

## Index back-matter strip — the navigational "gap" was junk, and removing it is a real win (v6.7, 2026-05-31)

The v6.6 retest left one open thread: the v6.5 gate flagged navigational queries (NDCG 0.763) as the
weakest stratum. Diagnosing it before "fixing retrieval" (measure before you cut) revealed **two
artifacts, neither of which is weak retrieval**:

1. **Gate contamination.** 12 of 440 hard queries had a book **back-of-book INDEX page** as their only
   gold — `where is the index for dot product` → an alphabetical page-ref list (`dot product [21]...`).
   They scored ~0.33 and dragged the stratum down. The **70 legit navigational queries score 0.866
   (R@10 1.0)** — *better* than every other stratum. Dropped the 12 (gate 440→**428**); 2 were
   keyword queries with the same defect.
2. **Corpus bloat.** **6,276 chunks (12.7% of the corpus)** were back-of-book index pages (heading
   `Index (part N)`) that survived v6's front/back-matter stripping, across **15 books**. The v6 strip
   missed them because their indexes use varied link formats (EPUB `idIndexMarker`, `dx1-` anchors,
   bare page numbers) — but all share the TOC-assigned `Index (part N)` heading, the reliable signal.

**The fix (`scripts/strip_index_backmatter.py`).** Strip children whose heading top is exactly
`Index (part N)`; drop orphaned parents. Validated: every flagged region is a contiguous page-tail;
real content that merely starts with "Index" is **kept** (joy-of-crypto's *Index of Security
Definitions* — a curated definition reference; pandascookbook's *Index* — the pandas Index object).
Corpus **48,056 → 41,780**. Golden reconciled (`clean_golden_after_strip.py`): 12 dead queries
dropped, 18 partial pruned, 145 dead hard-negatives pruned.

**The result — first significant POSITIVE retrieval change in all of v6.x.** Re-indexed clean on the
5080; paired clean-index vs old-index on the same 428-query cleaned gate:

| metric | old-index | clean-index | Δ | verdict |
|---|---|---|---|---|
| **NDCG@10** | 0.8137 | **0.8212** | **+0.0075** [+0.0037,+0.0118] | **SIGNIFICANT** (sign p=.002, wilcox p=.0001, ρ=0.981) |
| keyword stratum | 0.791 | **0.821** | +0.030 | index pages were matching keyword queries & displacing real hits |
| Recall@10 | 0.9883 | 0.9907 | +0.0023 | n.s. |
| R@50 ceiling | 0.9977 | 0.9977 | 0.0 | identical — no real content lost |

Mechanism: the strip didn't change recall (ceiling identical) — it improved **ranking** by removing
6,276 incoherent index-page distractors from the reranker's candidate pool. Easy set: 0.9225, R@10
1.0, ceiling 1.0 (a −0.009 NDCG vs v6.5 is near-saturation reorder, zero recall loss). **Promoted to
production** (`data/qdrant`, old → `data/qdrant.v66.bak`). Indexer default batch **128→48** (128
reliably OOMs Jina v5 on the 15 GB 5080). **The lesson: the apparent navigational weakness was a
measurement artifact — but chasing it honestly surfaced a genuine 12.7% corpus-bloat bug whose removal
is the only significant retrieval gain the v6.x tuning ever produced.**

## Retest Sweep — paired re-adjudication of all v6.3 verdicts on gate v2 (v6.6, 2026-05-31)

Every v6.3 verdict was a **bare aggregate comparison** — never a paired significance test. With the
v6.5 gate (440 graded multi-positive queries) and a paired harness (`significance.py`, now also
reporting measured ρ + MDE@80%), we re-ran **all six** candidates against the saved Jina-v5 baseline
(`pq-v65-mainv2.jsonl`, aggregate NDCG **0.7939**). GPU candidates re-indexed on the 5080 over LAN
(Tailscale was down); evals run on the box (qdrant stays local, only per-query JSONL returns). The
`remote_index.py` batch-size starvation (`batch_size=4`) is fixed — now `KB_INDEX_BATCH` (128 for
Jina; **dropped to 32–48 for Qwen3 / enriched-text after batch-128 OOMs**). **Serving path untouched.**

**Verdict table** (paired, n=440 except HyDE n=200; SIGNIFICANT = bootstrap CI excludes 0 AND
min(sign,wilcoxon) p<0.05):

| Candidate | old Δ (single-label) | new Δ (graded) | 95% CI | ρ | MDE@80% | verdict |
|---|---|---|---|---|---|---|
| HyDE (optional) | ~−0.011 | −0.0081 | [−0.026,+0.007] | 0.895 | 0.023 | n.s. — keep optional (no-op) |
| Qwen3-Embedding-0.6B | −0.012 | −0.0084 | [−0.019,**+0.001**] | 0.917 | 0.0135 | n.s. — no upside → keep Jina |
| EmbeddingGemma-300M | −0.033 | −0.0107 | [−0.023,**+0.001**] | 0.875 | 0.017 | borderline (wilcox .043) |
| Per-domain rerank (shipped) | +0.003 | +0.001 vs heading; **−0.024 MRR vs child** | — | 0.95 | 0.011 | CONFIRMED |
| Late chunking | −0.026…−0.089 | −0.0164 | [−0.029,−0.005] | 0.884 | 0.018 | **SIGNIFICANT reject** (wilcox .045) |
| Enrichment | −0.0148 | −0.0241 | [−0.045,−0.003] | 0.600 | 0.031 | **SIGNIFICANT reject** (wilcox .024) |

**Bottom line: nothing overturned — the production config is vindicated.** Every candidate is ≤ Jina
v5, so serving stays exactly as shipped (Jina v5, no enrichment, no late-chunk, `descriptive-heading`
rerank, HyDE selective). Three findings of substance:

1. **Two rejections gained the p-value they never had.** Late chunking (raw-late vs raw-naive, same
   Gemma space) and enrichment are now *statistically* significant rejections — v6.3 only had eyeballed
   deltas. Enrichment again cratered databases (0.86→**0.605**), reproducing the v6.3 per-domain signature.
2. **The two embedding "rejections" SHRANK under graded labels** — Qwen3 0.012→0.008, Gemma 0.033→0.011.
   The single-label gate was **inflating embedding-candidate deficits**, the same incompleteness artifact
   that deflated baseline recall (v6.5). Both now sit just below the floor with CI upper bounds ≈ 0:
   *no upside, slight-worse trend*. "Keep Jina" is well-supported; "significantly worse" would need
   n≈1000–1250 at these ρ. The high ρ (0.88–0.95) for embedder swaps was as predicted — it dropped
   Qwen3's MDE to 0.0135, nearly resolving it.
3. **The per-domain reranker decision is confirmed for the right reason** — `descriptive-heading` ties
   global `heading` (n.s.) but significantly beats child-only on MRR (−0.024, wilcox .0018): it's the
   *heading-in-rerank-input*, not the per-domain split per se, that earns its place.

Reusable infra: `scripts/gpu_sweep.sh` (unattended index→eval driver for candidates). Per-query dumps
+ running notes at `data/golden/eval_runs/{pq-v66-*.jsonl, v66_retest_notes.md}`. Closes task #19.

## Corpus v7.1 — published books only; Manning AI shelf (2026-09-24)

### Removed the self-authored sources
**Context:** Two sources in the index were written by us with AI rather than published. `production-rag-guide` (9 chapters, 163 vectors) has been in the corpus since the initial commit. `space-edge-ai` (5 VinSpace research notes, 146 vectors) was added in v7.0.
**Decision:** Remove both from the index, from `config.py` / `remote_index.py`, and from the source tree. They are recoverable from git at `a4da3d9`. The `ingest_rag_guide()` special case is gone with them.
**Gate:** The removal was measured on its own before any books were added (`pq-v71a-hard`, paired against v7.0 on 436 queries): NDCG 0.7750 → 0.7753, not significant. The golden sets drop the 2 rows whose only positives were in the RAG guide in each set: hard 440 → 438, easy 201 → 199.
**Gotcha:** The first reconciliation used `clean_golden_after_strip.py`, which treats `data/chunks/` as the set of live ids. `postgresql-14-internals` is the one book whose disk chunks diverge from the live index, so the script wrongly dropped 2 answerable PostgreSQL rows per set. The Codex review caught it. `scripts/reconcile_golden_live.py` reads that book's ids from Qdrant instead. Use it for any future removal.

### Added 17 books (15,237 vectors)
**Context:** Gary bought 28 EPUBs, 26 of them from Manning. We skipped 11: 5 are early-access (MEAP) drafts, 2 are domain-specific (finance, drug discovery), 3 are written for business readers, 1 is Java-only (Spring AI), and 1 is a second copy of Huyen's AI Engineering. *Financial AI in Practice* is kept despite being a MEAP.
**Ingestion fix:** Manning titles chapters `# 1 Title`, and the content-start rule only knew about bare `1`, `Chapter 1.` and `Part I.`. As a result, 12 of the 17 books kept their full front matter: copyright, contents, foreword, preface, acknowledgments, about-this-book and the cover note. The bppc 27B audit found this, and Codex (gpt-6-luna) extended the regex to accept chapter-1 / `Part 1` openers only. A GLM follow-up added a guard so that a heading `_is_front_matter_heading` recognises (e.g. `1 Preface`) is never taken as the content start. Five existing books re-ingest byte-identical under the same markitdown version.
**Gate:** Paired against v7.1a on 436 queries: NDCG −0.0044, MRR −0.0057, both significant (30 regressed / 8 improved). Recall@10 did not change (0.9702 → 0.9679, n.s.) and neither did the ceiling (0.9885). The drop is in the ML domain (0.790 → 0.781), where the new books compete with the labeled answers. It has the same structure as v7.0: the benchmark was drawn from the original 46 books and cannot credit new sources. Recorded as-is.
**Indexing:** Indexed locally against the Qdrant server on MPS, at about 400 vectors/min (38 min), instead of on the 5080. The 27B was serving on bppc, and a remote build would have needed a merge step into the server.

## Measurement decisions

### Agent-call benchmark harness (2026-09-24)
**Context:** The MCP tool interface will change in stages for small local models, so each stage needs comparable agent-level evidence while the current tool behavior stays fixed.
**Decision:** Add opt-in JSONL call logging, a seed-42 stratified 120-query set, an in-process OpenAI-compatible agent loop, and paired per-qid comparisons. Keep transcripts and call logs ignored; keep the question set and run rows versionable. Citation success maps each cited child chunk to its parent before matching the graded gold parents.
**Evidence:** [agent benchmark report](../data/bench/report.md) records exact schema parity and the three-question smoke outputs. The smoke was not used to draw a model-quality conclusion.

### Stage 3 search vocabulary hints and description arms (2026-09-24)
**Context:** Small local models may not know the corpus's terminology for useful follow-up searches. HyDE is optional and has not shown an overall retrieval gain; precise-vocabulary Rust queries can regress.
**Decision:** Add `related_headings` from already-ranked overflow after the existing cutoff, keeping the `overflow=None` path identical. Default tool guidance reuses corpus headings; `KB_TOOL_DOCS=hyde` provides the opposite advice as a description-only experiment, with the same parameters. The search response wrapper is reflected in benchmark and call-log result counts.
**Evidence:** [Stage 3 interface report](../data/bench/stage3-report.md) records both live query outputs, schema parity, token counts, and helper checks. The first hard-gate run read 0.7699 against the 0.7700 reference. Two reruns on the same Qdrant state, one with the Stage 2 code and one with the Stage 3 code, both read 0.7700 (`pq-s2code-rerun.jsonl`, `pq-s3code-rerun.jsonl`), so the 0.0001 was run-to-run noise from the MPS reranker under load. The gate holds.

### Stage 1 of the interface refinement: short results and a slim catalog — KEPT (2026-09-25)
**Context:** `list_books()` returned 103k tokens, over the MCP output limit, and `search()` returned 10–23k tokens a call. Small agents either bounced off the size limit or filled their context with parent passages.
**Decision:** Keep A1: `search` returns child passages by default (`detail="full"` restores parents), `list_books()` is a 4.9k-token catalog, chapter lists skip code-block headings, and book names resolve fuzzily with suggestions.
**Evidence:** Agent benchmark, 150 questions × Gemma-4-12B and Qwen3.6-35B-A3B, paired (see [interface-bench.md](interface-bench.md)). Pooled: found 0.833 → 0.880 (p=0.044), cited 0.780 → 0.840 (p=0.025), prompt tokens −41%, tool-output tokens −89%, invalid calls 0.35 → 0, calls before the first correct passage −0.12 (p<0.001). Total calls rose 0.3, all `read_chunk` after a hit. Retrieval gate unchanged (0.7704).

### Stage 2 of the interface refinement: `find_books` with domain filters — REJECTED (2026-09-25)
**Context:** Stage 2 added the book catalog (domain, tags, summary), a `find_books` tool that ranks books for a query, and `books`/`domain` filters on `search`, so an agent could see the shelf before searching.
**Decision:** Reject A2 as built. Keep the catalog and Qdrant payload; rework how they are exposed (Stage 2b).
**Evidence:** Agent benchmark vs A1, 300 paired runs ([compare-A2-vs-A1.md](../data/bench/compare-A2-vs-A1.md)). Pooled found 0.880 → 0.723 and cited 0.840 → 0.670 (both p<0.0001), gave-up 0.023 → 0.070, invalid calls 0 → 0.3 a question; tool-output tokens fell 15%. Gemma-4-12B lost most (found 0.867 → 0.580).
**Mechanism, from the call logs:** (1) Gemma passed a guessed `domain` to `find_books` and `search` (`software-engineering` for a Rust question, `advanced-ml` for a reinforcement-learning one), so it only ever saw the wrong books: 45 questions A1 answered were lost this way. A small model does not know the library's domain boundaries, the same limit that makes HyDE unreliable for it. (2) Qwen3.6 passed `books` as a JSON-encoded string; the server iterated it by character and answered `Unknown book '['` 61 times.
**Next:** Stage 2b ranks `find_books(query)` across the whole library regardless of `domain`/`tags`, drops `domain` from `search`, accepts list arguments as JSON or comma strings, and adds up to 3 results from other books when a book-scoped search is weak.

### Stage 2b of the interface refinement: `find_books` ranks the whole library — REJECTED (2026-09-26)
**Context:** Stage 2 lost because small agents guessed a domain and passed list arguments as JSON strings.
**Decision:** Reject A2b. The defects are fixed, but found and cited remain below A1.
**Evidence:** Pooled vs A1, 300 paired runs: found 0.880 → 0.753, cited 0.840 → 0.720 (both p<0.0001); invalid calls and give-ups back to A1's level. In 30 of the 37 Gemma questions lost after a `find_books` call, the right book was in `find_books`' top 5 and Gemma scoped `search` to other books from that list.
**Lesson:** Do not make a small agent choose a subset of the library before it has seen passages. It chooses wrong often enough to outweigh any token saving.

### Stage 3 of the interface refinement: `related_headings` and the HyDE test — REJECTED (2026-09-26)
**Context:** Small models cannot write a hypothetical passage in a book's vocabulary they do not know. Stage 3 offered the corpus's own headings instead, and an A3hb arm tested encouraging HyDE directly.
**Decision:** Reject A3b and A3hb. Do not advise HyDE to agents in tool descriptions.
**Evidence:** Pooled, 300 paired runs: A3b vs A1 found 0.880 → 0.760, cited 0.840 → 0.713 (both p<0.0001); A3b vs A2b n.s. on found and cited, +1,089 tool-output tokens. A3hb vs A3b found 0.760 → 0.687 (p=0.007), cited 0.713 → 0.640 (p=0.013), with 6,422 fewer prompt tokens; the loss is Qwen3.6 (found 0.840 → 0.673), Gemma n.s.

### Stage 4 of the interface refinement: five tools — REJECTED (2026-09-26)
**Context:** Remove `search_book` and merge `read_chunk` with `get_chapter` into `read`.
**Decision:** Reject A4b.
**Evidence:** Pooled vs A1: found 0.880 → 0.743, cited 0.840 → 0.703 (both p<0.0001), invalid calls 0 → 0.3. Against A3b, the tool merge alone is n.s. on found and cited, −2,291 prompt tokens, +0.1 invalid calls.

### Part 2 of the interface refinement: A5 (`find_books` with merged scoped results) — REJECTED (2026-09-26)
**Context:** Part 1 ran with thinking forced off by the harness and on unverified labels. Part 2 reruns with oMLX's own settings (thinking on, `max_tokens` 32768), a 25-call cap and the 128 verified questions of `questions_v2.jsonl`. A5 adds an optional `find_books` to A1 and merges scoped and unscoped `search` results by reranker score.
**Decision:** Reject A5; A1 stays the current best arm.
**Evidence:** Pooled over Gemma-4-12B and Qwen3.6-35B-A3B, 256 paired runs: found 0.965 → 0.957 (n.s.), cited 0.945 → 0.926 (n.s.), no token or call metric significant. Gemma alone saved 1,308 prompt tokens and 0.2 calls a question; Qwen3.6 showed no difference. See [interface-bench.md](interface-bench.md) and `data/bench/compare-A5r-vs-A1r-v2.md`.
**Next:** A0, A3hb, A2b, A3b and A4b rerun under the same condition; the part-1 verdicts are revisited against A1 once they finish.

### Part 2 of the interface refinement: A1 re-checked against A0 with reasoning on — KEPT (2026-09-27)
**Context:** Stage 1 (A1) was kept under thinking off. Part 2 reran A0 and A1 with oMLX's own settings on the 128 verified questions.
**Decision:** Keep A1.
**Evidence:** Pooled, 256 paired runs: found and cited n.s. (0.957 → 0.965, 0.930 → 0.945); prompt tokens −9,573, tool-output tokens −36,980, peak context −9,515, invalid calls 0.3 → 0, all significant. Calls rose 0.6 a question (significant), all after the first correct passage and mostly Qwen3.6's `read_chunk`; calls up to the first hit fell on both models. See [interface-bench.md](interface-bench.md) and `data/bench/compare-A1r-vs-A0r-v2.md`.
**Caveat:** The rule's "no metric significantly worse" is met only by treating post-hit reads as part of answering rather than as friction, as in Stage 1.

### Part 2 of the interface refinement: A3hb (find_books + HyDE advice) with reasoning on — REJECTED (2026-09-27)
**Context:** The open question from part 1 was whether small agents can use HyDE once they are allowed to reason. A3hb is A1 plus `find_books`, `related_headings`, and descriptions that ask for a `hyde_passage` on conceptual questions.
**Decision:** Reject. A1 stays. HyDE remains an optional parameter with no push in the tool descriptions.
**Evidence:** Pooled, 256 paired runs: found 0.965 → 0.914 (p=0.004), cited 0.945 → 0.895 (p=0.019); no cost metric significantly better. Both models lean the same way (each p≈0.06 alone). See [interface-bench.md](interface-bench.md) and `data/bench/compare-A3hbr-vs-A1r-v2.md`.
**Not tested:** A1 with HyDE advice and no `find_books`; the loss cannot be split between the two changes.

## Rejected Approaches

### Embedding upgrade (Qwen3-Embedding-0.6B / EmbeddingGemma-300M) — v6.3 → re-tested v6.6
**Why considered:** 2025–26 frontier; higher open-MTEB than Jina v5; the open recall lever (8 never-retrieved).
**Why rejected (v6.3):** both scored below the hard gate (0.790 / 0.770 vs 0.802); neither lifted the R@50 ceiling.
**v6.4 audit correction:** the **Qwen3** rejection (0.012 gap) was downgraded to INCONCLUSIVE (below the gate's discrimination floor, never significance-tested).
**v6.6 paired re-test (resolved):** re-indexed both on the 5080, paired vs Jina on gate v2. **Qwen3 Δ=−0.0084** [−0.019,+0.001], ρ=0.917 — n.s., but CI upper bound ≈ 0 → *no upside*. **Gemma Δ=−0.0107** [−0.023,+0.001], wilcox p=0.043 — borderline. **Both gaps shrank vs v6.3** (0.012→0.008, 0.033→0.011): the single-label gate had *inflated* them. Net: **keep Jina v5 — no upside to either; "significantly worse" unproven (needs n≈1000+).** Gemma's "clear reject" is downgraded to "weakly worse." See [v66_retest_notes](../data/golden/eval_runs/v66_retest_notes.md).

### Late chunking (manual mean-pool + Jina v3 native) — v6.3
**Why considered:** "contextual chunks without LLM enrichment" — the survey's most novel lever, and the one that should sidestep the enrichment failure.
**Why rejected:** net-negative every measurement (−0.026 to −0.089), and it lowers the recall ceiling. ConTEB mechanism: context-pooling dilutes the rare-term signal on extractive/jargon corpora. Native v3 hurt most. Full record above.
**v6.6 paired re-test (strengthened):** Gemma raw-late vs raw-naive (same space, n=440) Δ=**−0.0164** [−0.029,−0.005], **wilcox p=0.045 → now statistically SIGNIFICANT** (v6.3 only had eyeballed deltas). Reject stands, reinforced.

### Corpus-wide HyDE (query→hypothetical-passage on the dense leg)
**Why considered:** standard fix for vocab-gap recall; the 8 never-retrieved hard misses looked like textbook HyDE wins.
**Why rejected:** measured net-negative on the hard gate (NDCG 0.7921 → 0.7809 augment / 0.7753 replace). Domain-split mechanism — helps ML-conceptual, drifts on Rust-precise — and Jina v5's 0.96 bare-query ceiling leaves too little recall headroom to offset the drift. Kept as a **selective caller-side param** (augment-mode), not a default. Full record in the v6.2 section above.
**v6.6 paired re-test (confirmed no-op):** on gate v2 baseline-200, HyDE Δ=−0.0081 [−0.026,+0.007], ρ=0.895 — n.s.; only 37/200 queries even changed (BM25 leg uses the original query). Confirms "keep as optional, not a default, not a significant regression."

### GraphRAG / LightRAG
**Why considered:** Cross-book concept linking (e.g., "regularization" in 8 books).
**Why rejected:** Our structured books + enrichment + hybrid search already handles this. LightRAG needs another LLM pass (~11 hours) for graph construction. Marginal quality gain for our query patterns (single-concept lookups, not multi-hop reasoning over unstructured corporate docs).
**Lighter alternatives if needed later:** Concept tagging during enrichment pass, entity-to-chunk side index via spaCy NER, cross-book "see also" links via embedding similarity.

### TurboVec
**Why considered:** Rust ANN index, 8-16x vector compression, faster than FAISS on M-series.
**Why rejected:** Pure dense index — no BM25, no hybrid, no metadata filtering. We'd lose everything Qdrant gives us. Only relevant at 100K+ vectors for memory pressure.

### SPLADE++ learned sparse retrieval
**Why considered:** Term expansion handles vocabulary mismatch ("overfitting" → "regularization", "dropout").
**Why rejected for now:** 532MB model vs zero-cost BM25. Available via same FastEmbed interface if BM25 quality proves insufficient. Dense retrieval already handles semantic matching.

### Grep replacing BM25 (Anthropic "grep beats RAG")
**Why considered:** Anthropic's Claude Code team found grep outperformed RAG for codebases.
**Why rejected for primary search:** That finding is specific to codebases with literal identifiers. Our queries are conceptual ("how does batch normalization work"). Added `grep_books()` as a complement for exact-match lookups, not a replacement.

## Philosophy corpus (C4b)

### Traditional Zhuan Falun is a labelled script conversion
**Context:** The supplied Traditional PDF extraction failed the common-character check (13,582 / 14,596 characters outside the Hant set), while the accepted Hans markdown passed its check.
**Decision:** Derive zh-Hant from the accepted Hans markdown with OpenCC `s2t`; preserve its ten `zfl-*` alignment keys, mark the registry/chunks/search results as `derived`, and retain the failed PDF record under `rejected_pdf` and `edition_candidates.zh-Hant`. The Hant common-character check is recorded as a plausibility check, not as validation against a printed edition.
**Evidence:** C4b acceptance suite passes 8 tests; the generated Hant file has 2,300 children and all ten expected section keys. See [C4 report](../data/philosophy/C4-report.md).

### Normalize custom sparse CJK tokens through OpenCC `t2s`
**Context:** Character unigrams and bigrams from Simplified and Traditional spellings otherwise hash to different custom sparse terms.
**Decision:** Convert text to Simplified Chinese before tokenization at query time and remote indexing time; keep the local and inline remote tokenizers in parity. The remote host must install `opencc-python-reimplemented` and the indexer fails clearly when it is absent.
**Grounding:** Attempted the required KB search for sparse retrieval tokenization and script normalization, but the MCP call returned “requires approval” while this workspace's approval policy is `never`; no KB result was available. The implementation follows the user's explicit mechanism.

## v8 promotion despite the dilution rule (2026-09-28)
**Decision:** Gary promoted `developer_knowledge_v8`: 291 books, 266,647 vectors.
**The failed rule:** the gate set three conditions in advance. It passed hard-set recall@10 (−0.016, limit −0.02) and new-book sanity recall@10 (0.867 against a threshold of 0.85). It failed the dilution sample: 22 of 40 regressions were worse answers, against a limit of 20.
**Why promote anyway:**
- 22 of 40 is not distinguishable from 50% at n=40.
- The labelled answers mostly stay in the top 10, only lower.
- The benchmark cannot credit the 165 new books.

**How it was done:** the v7.1 collection was snapshotted to `data/snapshots/developer_knowledge-v71.snapshot`, and its SHA-256 was checked against the server's. The collection was then dropped, and `developer_knowledge` was made an alias for `developer_knowledge_v8`, so no config changed.
**Evidence:** [gate report](../data/bench/gate-v8.md).

## Philosophy search: reranker routed by query language (2026-09-28)
**Decision:** Search both sparse legs: the custom CJK-aware tokenizer and FastEmbed BM25. Rerank English (plain-ASCII) queries with Ettin and all other queries with BGE-reranker-v2-m3.
**Why:** it was the only one of 12 configurations to meet every per-language recall threshold (`data/philosophy/ablation.json`). The design matches each language with a component built for it; no numeric parameter was tuned.
**Parallels:** each hit carries at most two passages per other translation, the ones nearest the hit's own vector. Matching is on `work_group` + `section_key`, so Tao Te Ching translations are parallels of each other.
**Evidence:** `data/philosophy/C4-report.md`, `data/philosophy/eval-final.txt`.

## Portable release installer (2026-09-28)
**Decision:** Keep downloads on the standard library and use `httpx` only for the multipart snapshot upload. Its iterator request body streams the snapshot; the common `requests` `files=` path buffers the whole file.
**Dependency exception:** Declare `opencc-python-reimplemented` because full philosophy search imports `OpenCC` and raises without it. Keep pytest in uv's dev dependency group so the documented project test command uses the project environment.
**Evidence:** `tests/test_editions.py`, and live dry-run point counts.

## Organized mind: product brief and design approved (2026-10-14)
**Decision:** Huy approved the organized-mind product brief and design spec as a whole ("Approve as whole", relayed by the pi-mind conductor session). Documents: `data/intake/kbu-2026-10-07/product-brief.md`, `design-spec.md`.
**Open choices:** 13 of 14 answered (log.md, 2026-10-14). 1: pi-mind is one repo for the harness side (extension, bundle server, memory server, plan-goal); the knowledge base and archive keep their own repos, joined by one shared interface and one installer. 2: this Mac hosts the memory writer and all infrastructure; bppc hosts only the LLM engine. 3–9, 11–14: as recommended (4–7, 11–13 via "Ok to rest"). 10 (speed acceptance ratio) stays open until query latency is measured on the Mac.
**Related:** embedding switch to embeddinggemma-2 at 768 dims on today's chunk files, pending the M1c re-gate; graph extraction to be tested with LFM2.5-24B-A2B (unit M4).

## Technical search switched to embeddinggemma-2, v11 (2026-10-16)
**Decision:** Huy approved the switch if the Mac gate passed (2026-10-15) and then "Merge and switch" (2026-10-16). `developer_knowledge` now points to `developer_knowledge_v11`: embeddinggemma-2, 768 dimensions, pinned checkpoint 914f7f89, built from the 2026-10-15 chunk files. Code on main at 2b35da9 (switch) and 6ebedf1 (test fix); not pushed.
**Evidence:** `data/bench/gate-v11.md` and `gate-v11.json`. Mac CPU gate: hard NDCG@10 0.7360 vs v10 0.7391 (−0.0031, limit 0.010), hard recall@10 0.9521 both (limit 0.005), sanity recall@10 0.933 (minimum 0.80). Mac query embedding median 78–98 ms vs Jina 138–168 ms, peak 2.4 GB vs 4.1 GB.
**Kept separate:** philosophy search stays on Jina v5 (its collection is 1024-dimensional) and loads its own model.
**Labels:** 8 PostgreSQL gate labels were remapped by text overlap after re-chunking; p140 is unmapped (M1c report).
**Rollback:** point `developer_knowledge` back to `developer_knowledge_v10` (kept), set `KB_EMBEDDING_MODEL=jinaai/jina-embeddings-v5-text-small-retrieval` for the MCP server (or revert 2b35da9), and restart the KB MCP servers.
**Choice 10** (speed acceptance) has its evidence: Gemma's median is about 0.5–0.6× Jina's, with lower p95 and memory. The choice itself remains Huy's.

## [2026-10-20] FP P6k: environment controls are partial mitigation only

**Owner:** coordinator / Gary. **Status:** offline measurement complete;
profile proposal awaits coordinator decision, no extraction approval.

**Context:** P6j disproved the pinned single-request claim. P6k measured eight
environment sets across its same ten local scenarios. Every set retains an
admitted double-dispatch witness, and every oversized fixture reaches the
provider. The 3072 call is a notification classifier; stream replacement and
output/thinking continuations have distinct owners.

**Decision:** Retain false / PENDING coordinator and the frozen bytes. Propose
only partial profile controls (essential traffic + disable nonstream fallback)
for review; require a separately versioned shared dispatch budget and adapter
input pre-check before claiming bounded transport. The proposed
2.5× combined M3 Qwen / serialized-byte floor + 50k reserve is a conservative
policy, not certified Anthropic token counting.

**Rejected approaches:** A turn/retry flag alone, nonessential/telemetry flags
alone, or their fallback/disable-thinking combinations as proof of one request;
the provider logs contain counterexamples. A 1M M3-source threshold alone also
fails the fixture's measured byte-token basis. No generic absence proof is
claimed for arbitrary environment changes.

**Evidence:** [P6k report](../research/FP/units/P6k-dispatch.md), eight reconciled
provider logs and checks, 80 cases / 114 dispatches; graph tests 24 passed. No
cloud model request. All unit changes remain uncommitted.


## [2026-10-20] FP P6q: per-unit reserve and C078 standing text limits

**Owner:** coordinator / Gary. **Authority:** Gary's Unit P6q instruction and
pi-mind's dated “Graph review, absence rule, re-extraction” decision, read at its
source (`pi-mind/wiki/decisions.md`, 2026-10-20).

**Context:** V4's flat 2,128,000-token reservation nearly consumes the fixed
2,155,532 remaining cap before each invocation. The pre-check already supplies
a smaller conservative byte-token upper bound for each unit. C078's earlier
all-omissions rule also blocks text absence on the standing gaps every unit has.

**Decision:** V5 reserves twice the unit's admitted input bound plus 64,000 output
tokens per dispatch; the relay enforces that same unit bound on every full body,
including continuations. Preserve two dispatches, recorded-usage-only release,
unknown-usage/crash stopping, and next-unit cap admission. Refreeze the same 188
units and same cap; record coordinator approval on Gary's delegation for the new
exact hash. Historical v3/v4 profiles/scopes/accounting remain archived and auditable.

C078 may pass a no-support case after independent full-text review of every
required original. Copy the six exact standing omissions to
`case_result.stated_limits`; preserve the original certificate. Any additional
omission or incomplete processing/review still gives unknown, and incomplete
probes still use `ledger_overrides`. The exception is in C078's reviewed-label
path, leaving general graph-tool coverage certificate semantics intact.

**Rejected approaches:** Shrinking reservations while retaining a global 1M-byte
continuation allowance (unreserved input could escape); enlarging the cap or
changing membership; ignoring all omissions or matching gaps by substring;
deriving independent source labels from a graph/string miss. No new dependency
or new provider-tokenizer measurement is needed.

**Evidence:** [P6q handoff](../research/FP/units/P6q-run.md),
[scope approval](../research/FP/units/P6q-approval.json),
[sizing](../research/FP/units/P6q-sizing.json),
[local dispatch checks](../research/FP/units/P6q-dispatch-checks.json),
[graph suite](../research/FP/units/P6q-graph-tests.txt). Reservations are
236,918–251,998; at 6,400 recorded tokens per unit all 188 fit, with 1,203,200
charged. Graph suite: 93 passed / 236 deselected. No cloud model request or
production extraction/build; changes uncommitted.
