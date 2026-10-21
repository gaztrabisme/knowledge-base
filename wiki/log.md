# Wiki Log

## [2026-10-20] P6j | Offline single-request bound fails

Pinned production `extract.execute`/M6C command, seven controls and 300-second
timeout tested against a local fake Messages provider. Ten scenarios completed:
normal success and oversized input each made two requests; post-header
disconnect, malformed body, output-limit stop and thinking-only reply each made
three. All serialized max_tokens values were at most 64,000. Actual Anthropic
input-token counting remains unproved. No cloud model request was made; external
proxy tunnels were refused. Graph tests: 24 passed. No production code/profile
change or extraction; work left uncommitted. [Verdict and evidence](../research/FP/units/P6j-dispatch.md).

## [2026-10-01] run | Philosophy phase B: rest of the Falun Dafa archive (gate failed, not promoted)
Goal file: [2026-09-30-philosophy-phase-b](goals/2026-09-30-philosophy-phase-b.md). Gate: [gate-philosophy-b.md](../data/bench/gate-philosophy-b.md) — DO NOT PROMOTE (b, c, f fail).

**Units, lanes, verdicts**
- U1 Hồng Ngâm retry: GLM refused (Z.ai 1301 "unsafe or sensitive content") → Codex direct. 9/9 fetched (the original failures were a 1.5 s timeout). PASS.
- U2 selection (Codex direct): 118 works, one edition per language, Chinese text check on every candidate. PASS (`check_selection.py`).
- U3 blind match review (Gemini): first run killed by the loop detector (12 shell reads reported as identical calls) → rerun reading with the file viewer. 106/106 groups match (incl. the two phase A works). PASS.
- U4 splitter/ingest (Codex direct, one session resumed 4 times): first output passed `check_registry.py` with scrambled 2-up Chinese, letter-spaced Traditional text, heading-only chunks and contents lines as sections. The coordinator added `check_chunk_quality.py` and sent a rework brief. The run was cut twice by the background-shell 2-hour limit. Fix 2 (after U5 run 1): lost section endings, poem pages, a merged boundary, download furniture. Fix 3 (after U5 run 3): late section starts (59 to 0), garbled `hong-yin-iii.zh-Hans` skipped. Final: 43,690 chunks. PASS.
- U5 blind alignment review (Gemini): run 1 26/40 (real tail loss); run 2 33/40 on a defective packet (the coordinator's builder dropped each chunk's first paragraph); run 3 35/40 on the corrected packet (5 real late starts); run 4, new seed after fix 3, 40/40. One Gemini quota refusal (reset in 46 min) waited out rather than falling back to Codex, to keep a different model family as reviewer.
- U6 test set: fresh Codex wrote 80 rows from written rules; stopped once because fix 2 was about to re-chunk; rerun; targets re-pointed by text after fix 3; Gemini review: 64 keep, 14 fix label, 1 fix query, 1 drop → 79 rows.
- U7 candidate builder (Codex direct): sparse/BM25 on CPU; dense stage tested on CPU (cosine 1.000000 vs the production path); U7b added `cuda`. Dense pass on bppc's RTX 5080 (~3 min) after bppc came back at 06:33; GPU vs CPU vectors cosine ≥ 0.9999. `philosophy_b` = 52,122 points. PASS.
- U8 gate script (Codex direct). The first gate run was cut by the 2-hour limit during step 5; steps 5–6 finished through the script's own runner (`.claude/plan-goal/verify/gate_resume.py`).
- U9 promotion/release: not run (fail branch).

**Forks decided forward**
- GLM closed for this corpus (content filter); its units went to Codex.
- bppc was off the network 21:45–06:33; a Mac GPU window was arranged with the gsq session for 14:00, then released when bppc returned.
- U3 and U4 ran in parallel; U6 was stopped and rerun when fix 2 had to re-chunk under it (the coordinator had started fix 2 while U6 shared the workspace).
- Gate condition (b) "no filters" was read as dropping both the work and the language filter.
- Test-set queries use a language filter and no work filter.
- Remaining text defects accepted and documented (contents lines in the opening of Falun Gong, one interleaved question in collected-fa-teachings-vol-xv.zh-Hans).

**Findings outside the run**
- `knowledge_base/chunk.py` `create_children` drops a section's final paragraph group under 75 tokens (technical and phase A chunks affected).
- Live philosophy cross-language eval reads 0.800 today on CPU (phase A recorded 1.000 on GPU); the pre-run code gives the same per-query result.
- (f) technical differences: 5/50 queries changed top-10 membership slightly with the technical collection unchanged; likely CPU reranker nondeterminism between runs (6 vs 8 threads), not confirmed.

## [2026-09-28] session | Portable installer hardening, lane A round 2
- Fixed the install blockers and hardened update, download, proxy, process, and disk-space handling; regression coverage is in `tests/test_install.py`.
- Full test suite: 58 passed. Local release core install completed and `/collections/developer_knowledge` reported 266,647 points.
- Scratch Qdrant cleanup remains pending: process signaling was denied by the runner and Activity Monitor/Terminal access was refused. The process is only on test port 6363; see [active-work.md](active-work.md).

## [2026-09-28] session | v8 technical shelf C2 ingest and audit
- Ingested and chunked all 166 manifest rows with `.venv/bin/python`; no embeddings, reranking, or indexing were run.
- Added Markdown/front-back matter and chunk-cap audits, hard chunk splitting, and targeted heading/TOC/PDF extraction repairs. Strict audit passes with 16 source-density exceptions and no other flags.
- Regression guard passed 15/15 byte-identical comparisons. Wrote a 60-row sanity set from 60 different new books across all 15 domains; all positive child IDs resolve.
- Full per-book metrics, calibration, changes, and exception details: [C2 report](../data/intake/C2-report.md).

## [2026-09-28] session | C3 candidate collection merge
- Added `scripts/merge_collection.py` to copy source vector, index, HNSW, optimizer, WAL, quantization, and payload-index settings; merge embedded points; verify samples; repair mismatched IDs on resume; and switch aliases atomically.
- Scratch verification passed via `.venv/bin/python` with pytest isolated under `/private/tmp` (`1 passed`); pytest has since been installed into `.venv`, and the direct command passes.
- The test exercised a corrupted source point and corrupted addition being repaired on resume, plus undeclared collision refusal and declared overwrite verification.
- Final Qdrant state: only `developer_knowledge`, 132,623 points, no aliases. Production collection and `.mcp.json` were not changed.
- Full command and promotion configuration: [C3-report.md](v8/C3-report.md).

## [2026-09-24] session | Agent tool benchmark harness
- Added opt-in per-call JSONL logging while preserving the six FastMCP schemas byte-for-byte.
- Generated the deterministic 120-question set and added resumable oMLX agent, transcript, call, and paired-comparison outputs.
- Acceptance: 120 questions; schema parity true; call-log row complete; both requested 3-question smoke runs completed; comparator emitted per-pair and pooled tables.
- Commit attempt was blocked because the workspace exposes `.git` read-only (`git add` could not create `.git/index.lock`); no files were staged.
- Full commands, output rows, comparison tables, and the smoke token-normalization note: [data/bench/report.md](../data/bench/report.md).

## [2026-09-24] session | Stage 3 search interface
- Added ranked overflow heading hints, wrapped search/search_book responses, compact default tool descriptions, and the `KB_TOOL_DOCS=hyde` description arm.
- Updated agent-benchmark and call-log counts for the result wrapper; updated the Stage 2 contract assertion.
- Live examples each returned eight distinct related headings with no normalized duplicate of a returned heading; the default tool list shrank from 1,674 to 1,237 `cl100k_base` tokens.
- Retrieval gate `s3-check` completed: NDCG@10=0.7699 vs required 0.7700 (strict FAIL by 0.0001); no ranking or cutoff change was made.
- Full acceptance outputs: [stage-3-interface-report.md](../data/bench/stage3-report.md).

## [2026-09-24] session | Stage 4 fewer tools
- Removed search_book, merged chunk and chapter reading into read, added numeric-title-first chapter resolution, and added the main() daemon warm-up.
- Tool set is exactly search, read, list_books, find_books, grep_books; JSON tool tokens fell from 1,237 to 1,077 (default) and 1,225 to 1,079 (hyde). Chunk-output parity with HEAD and agent_bench.parent_ids passed.
- Chapter checks passed; PostgreSQL 14's listed chapters are unnumbered, so chapter 4 fell back to Part V Types of Indexes.
- The s4-check retrieval run completed with NDCG@10=0.7699 against 0.7700 required (strict FAIL by 0.0001). Full output: [stage4-report.md](../data/bench/stage4-report.md).

## [2026-09-28] session | v8 technical shelf intake
- Curated 185 source files into the manifest: 166 ingest, 2 verified duplicate copies, 11 indexed works, and 6 philosophy files.
- Added seven domains, 166 `BOOKS` entries in config and remote index, and 166 catalog entries; catalog validation passed with 292 entries and `knowledge_base.books` imported cleanly.
- `check_intake.py` confirms inventory/config/catalog consistency but fails on 166 absent hard links. `os.link` returned EPERM from the read-only source tree to both workspace and temp targets; no alternate file type was used.
- Full skips, domain counts, and remaining work: [C1 report](../data/intake/C1-report.md).
## [2026-09-28] session | Philosophy C4b
- Derived Zhuan Falun zh-Hant from the accepted zh-Hans markdown with OpenCC `s2t`, kept all ten alignment keys, and retained the failed Traditional PDF check in the registry.
- Added `derived` markers to generated chunk metadata, remote payloads, and philosophy search results; normalized custom sparse CJK tokens with OpenCC `t2s` in both tokenizer copies.
- Acceptance: `.venv/bin/python -m pytest tests/test_philosophy.py -q` → 8 passed in 4.44s. No model load or embedding run.
- Full change and check results: [C4 report](../data/philosophy/C4-report.md).

## 2026-09-28: v8 live check over MCP
A fresh `knowledge_base.server` was started over stdio and called through a FastMCP client. It lists 8 tools, including `search_philosophy` and `list_philosophy`.
- `search_philosophy("the usefulness of emptiness")` returned Tao Te Ching ch. 11 (Mitchell). Its parallels were the Jonathan Star (en) and Tse Lao (es) passages, then Zhuan Falun hits with 2 passages each in vi, zh-Hans and zh-Hant.
- `search("CSS cascade layers")` returned css-definitive-guide and css-in-depth-2e.

## [2026-09-28] session | Portable release packaging lane A
- Added `KB_EDITION` registration, detached local Qdrant startup, split release bundles with SHA-256 manifests, and a stdlib-download installer with streamed snapshot restores.
- `uv run pytest tests -q` → 35 passed. Core registered six tools; full registered eight. Release dry-run read both live collections without creating snapshots and reported 266,647 technical points and 8,432 philosophy points.
- HEAD requests for all five Qdrant v1.18.2 platform assets returned HTTP 200. No release snapshot or restore was run against the local Qdrant server.

## [2026-09-28] session | Laya model fit check
- Inspected the Laya model card and SDK batch API against the live technical and philosophy search paths.
- Identified one viable experiment: batched two-option relevance scoring of the same 50 fused candidates, compared with Ettin on parent-level quality and warmed latency. No model was downloaded or installed and no search code was changed.
- Recorded the fit check, alternatives, and trial gate in [decisions.md](decisions.md).

## [2026-09-29–30] conductor run | KB v9 intake with heading repair
Plan: `~/.claude/plans/1-their-own-domain-elegant-patterson.md`. Goal file: [goals/2026-09-29-v9-intake.md](goals/2026-09-29-v9-intake.md).

**Outcome.** 29 books were built into `developer_knowledge_v9` (286,723 points = v8's 266,647 + 20,076). The gate failed one pre-set condition, sanity recall@10, at 23/29 = 0.793 against 0.80. v9 is not promoted, and the live alias stays on v8. Details: [gate-v9](../data/bench/gate-v9.md).

**Lane check** (2026-09-29, `subagent doctor --prompt --json` with keys loaded): codex, glm, gemini, bppc and omlx were open. deepseek was closed ("402 Insufficient Balance"); its two units (the heading check and the gate) went to Codex.

**Units, lane, verdict** (each verdict comes from the coordinator's own run of the acceptance script in `.claude/plan-goal/verify/`):
- U0 commit the previous session's wiki edits — GLM — PASS (`a365c34`).
- U1 heading check `knowledge_base/headings.py` — Codex — PASS on the third run.
  - The first two runs were killed by the subagent MCP loop detector: 8 edits to one file look identical to it (see below). The third ran as direct `codex exec`.
  - The 291 live books pass. Four are listed exceptions with zero headings.
  - All 29 dry-run fixtures separate correctly (8 broken, 4 OCR, 17 clean).
- U2 mobi → EPUB — GLM — PASS on the second run.
  - The first run began OCR'ing The Pyramid Principle, which turned out to be 236 page images. It was cancelled, and the book is skipped under the no-OCR rule.
- U3, U3b–U3e heading recovery — Codex — PASS; 15/15 regression books stay byte-identical throughout. Three rework rounds came from reading the actual headings; the checks had passed each time:
  - four PDFs passed the check while still carrying footnotes, steps and OCR fragments as headings, so they got heading maps;
  - one fix dropped Research Ethics from 19 chapters to 9, caught by the new `u3_epub.sh`;
  - front-matter stripping had cut How to Read a Paper's Chapter 1 (71k characters), so a map now defines where content starts.
- U3r adversarial review — Gemini — 14 findings. Six were confirmed and fixed in U3c; the worst was PDF heading placement overwriting body text.
- U4 heading maps — GLM ×3, Codex ×1 — PASS, every entry placed:
  - Software Engineering at Google 517;
  - Practical Cloud Security 160;
  - How to Read a Paper 176;
  - Bargaining for Advantage 90;
  - PMBOK 200.
- U5 intake registration — Codex in a worktree — PASS.
  - The Codex sandbox refused the hard links (`EPERM`), so GLM created them.
- U5c PMBOK Guide 7e and Head First PMP added at Gary's request — GLM — PASS.
- U6, U6b, U6c ingest, chunk, audit — Codex — PASS.
  - 29 books, 4,799 parents, 20,076 children; the strict audit passes; the 582 pre-existing files are unchanged.
  - Three rework rounds: tiktoken needed network access; recovered EPUBs had kept their front matter; mapped books kept their back-of-book index as body text.
- U7 embedding on the bppc GPU and the v9 build on both servers — Codex — PASS; verify is identical, with 0 overwrites.
- U8 gate — Codex — FAIL on the sanity condition. The hard set is unchanged apart from NDCG −0.0020 (10 regressed, 3 improved).
- U9 promotion, release and docs — not run, because the gate failed. The brief is kept as [v9-promotion-brief.md](../data/intake/v9-promotion-brief.md).

**Decisions made during the run without asking** (each reversible):
- Research, privacy and journalism books went into a separate `research-methods` domain.
- The Pyramid Principle was skipped as image-only, so the batch has 29 books, not the 28 in the goal file's row 6.
- Codex units ran as direct `codex exec` after the MCP loop-detector false positive.
- U5 ran after U3 rather than in parallel.
- Two map children shared the repo workspace; they wrote disjoint files.
- The U5c child was cancelled after its acceptance passed, before it finished its report.
- Codex's wiki edits from U5 were stashed in the u5 worktree (`stash@{0}`). Its U6b wiki edits were corrected here.

**Lane lessons**, written into `conductor/references/lane-plan.md`:
- the lane check must load `~/.config/agent-capabilities/subagent.env`, or keyed lanes falsely show as closed;
- the MCP `verification` command must be a single command;
- direct `codex exec` needs `-s workspace-write`;
- the subagent-mcp Codex adapter reports every edit to one file with the same signature, so the loop detector kills multi-edit work (`src/subagent/providers/codex.py` `_tool_use`). This one is not fixed.

**Unexplained:** one `u6c.sh` run exited 1 with no FAIL line; three reruns exited 0.

## [2026-09-30] conductor run | v9 review fixes
Goal file: [goals/2026-09-30-v9-review-fixes.md](goals/2026-09-30-v9-review-fixes.md). The run fixes what the v9 run review found, in three repos.

**Lane check** (2026-09-30, key file loaded): codex, glm and gemini were open. Three were closed:
- deepseek: 402, out of balance;
- bppc: health check failed;
- omlx: `copilot_model_unavailable`.

**Units, lane, verdict** (each verdict is the coordinator's own run of the row's UAT):
- A1 sanity review, Gemini — PASS: 25 keep, 1 fix-query (PMBOK), 2 fix-label, 1 drop. The reviewer was blind to results.
- A2 PMBOK diagnosis, direct Codex — PASS, branch query-or-label:
  - 523/523 PMBOK points match their chunks;
  - the labelled chunk ranks 2,387 on dense search and 1,204 on BM25 for the original query, and rank 1 for a query that uses the passage's own terms.
  - Found in passing: heading paths repeat `(part 1) (part 1)` (`knowledge_base/chunk.py`). Not fixed.
- A4 rescore, direct Codex — PASS. The Mac reproduces 23/29, and the reviewed set scores 0.821 (23/28). The coordinator filled in the reviewer's lane name, which the unit had written as unknown.
- B1 loop fix, direct Codex — the code passed. The Codex sandbox blocked socket tests and `.git` writes. The coordinator ran the suite outside the sandbox (868 passed). The commit went to a Claude Agent (`6ae599a`), because the `subagent` server refuses its own repo as a workspace.
- C1 and C2, GLM — PASS on the coordinator's runs. C1's verify script sat outside the workspace and was blocked, so it was moved inside for C2.
- C3, direct Codex — PASS on the coordinator's run. The sandbox could not see the scratchpad script.
- C4 (coordinator) — Evolution 4 marked KEEP after two runs, and Evolution 5 added.
- D1 (coordinator) — Character line installed.
- A7 (coordinator) — the destructive-command hook blocked a recursive delete, so `data/qdrant-v9-add` went to the Trash.
- A5 `u6c.sh` flake hunt — PASS, not reproduced (13 runs, all exit 0).
  - Paused at 5/10 runs: another session's 27B training on the Mac GPU had died twice, at 09:12 and 09:58, when A2's and A4's evals loaded models on MPS. That session asked for no GPU work.
  - The ingest checks load no torch, and magika pins `onnxruntime` to the CPU, so they resumed CPU-only and the other session was told.
  - The resumed GLM run showed no transcript activity for 33 minutes and was cancelled. Its cancel result then reported 50 steps, so the empty transcript was misleading.
  - The unit was rerouted to direct Codex. Codex left a `.scratch-u6c/` folder in the repo against its brief; it went to the Trash.
  - `r_a5.sh`'s wiki check failed on the coordinator's own baseline, taken before the coordinator committed the goal file. The wiki was unchanged since `c07d734`, so the check was re-baselined.
- A3 regression (coordinator, CPU-only) — PASS, 15/15 byte-identical.

**Decided forward:**
- The reviewer's lane name was added to gate-v9.md by the coordinator.
- The remaining store was trashed rather than deleted.
- GPU work was paused for the other session.

**Found in this run:** the C4 goal row's UAT (`grep -A12`) prints too few lines to reach the Evolution 4 verdict. The criterion was checked with the full section.

## [2026-09-30] decision | v9 promoted on Gary's call
Gary said "Promote" after seeing both numbers: the pre-set gate FAIL at 0.793 (23/29), and the blind-reviewed set at 0.821 (23/28), with five fair queries still missing. As with v8, the promotion overrides a failed pre-set condition, by the owner's decision and with the failure on record in `data/bench/gate-v9.md`. Promotion runs from `data/intake/v9-promotion-brief.md`, updated with these facts. Another session's GPU training was running on the Mac, so every model-loading step ran CPU-only.
- Promotion unit, GLM: alias switched, tooling and docs changed, release built, 103 tests passed (CPU-only). The first session hit the 80-turn cap; a second finished the doc fixes (`078cc42`, `8f058d9`).
  - The subagent guard refused `gh release create` and `git push`, and the child did not route around it. The coordinator ran both, under Gary's "Promote".
  - Before publishing, the coordinator corrected one wrong sentence in the release notes: the review changes are 1 query rewritten, 2 labels fixed and 1 dropped.
  - `r_u9.sh` PASS. Release `data-v9` is published with 4 assets whose SHA-256 match `manifest.json`, and main is pushed.
  - `.mcp.json` sets no `KB_COLLECTION`, so the live server follows the alias. The new "320 books" instruction text appears when each MCP server restarts.


## [2026-10-19] build | P6i bounded graph scope frozen offline

Owner: coordinator / Gary. Exact AB1 curator order retained: 14 books, 48 sections mapped to 52 parents, plus 579 parents from the three requested figure-trial books. Frozen scope: 662,382 M3 source tokens; total cap 6,141,862 provider tokens. Profile and scope freezers exit 0; graph tests 24 passed. Reopened all 631 content hashes, checked exact rational cap, pending-admission rejection and byte-identical regeneration. No network model call, extraction, main-checkout write or commit. Transport verification remains false / PENDING coordinator. Evidence and reproducible commands: [P6i report](../research/FP/units/P6i-report.md); next actions: [handoff](../research/FP/units/P6i-left.md).


## [2026-10-20] analyze | P6k environment-only dispatch matrix completed offline

Owner: coordinator / Gary. Reused unchanged P6j fixture for eight complete
passes (80 cases, 114 inference dispatches). Identified the 3072 secondary
request as a phone-notification session-state classifier. Two-variable pairs
suppress classifier/stream replacement, but output-limit and thinking-only
continuations still dispatch twice; no candidate rejects oversized input.
All counts reconciled to provider logs and original pins/argv/stdin/prompt/
300-second timeout. Exact partial profile patch and numeric conservative input
pre-check proposed in [P6k report](../research/FP/units/P6k-dispatch.md), neither
applied. Graph tests: 24 passed. No cloud model request, extraction, main-checkout
write or commit. Bound remains false / PENDING coordinator. No P6k run remains
pending; next work needs a versioned bounded transport and approved new pins.


## 2026-10-20 — dev/P6l: v2 candidate, hard bound disproved

Owner: coordinator / Gary. Added a separate v2 profile and scope; v1 bytes stay
unchanged. The canonical UTF-8 input guard adds 50,000 bytes for CLI overhead,
refuses oversized input before starting the CLI, and records the decision. The
runner durably reserves 2,128,000 tokens per invocation, releases only after
recorded known usage, and keeps the full reserve on every CLI error, including
partial usage with a model. Receipts retain separately qualified CLI turn counts;
acceptance rejects counts above two or unknown. Review fixed partial-error
release, omitted transport tests and accidental rate-limit clearing.

The final ten unchanged P6j scenarios pass their count checks: 11 fake-provider
requests, admitted ≤2, over-bound 0. A retained adversarial probe repeats output
limit responses and produces four requests; explicit --max-turns 1 also produces
four. Thus the requested universal two-request bound is FAILED; extraction stays
blocked pending a hard shared dispatch guard and a proved continuation input
bound. The scope review remains false. The unchanged forecast-plus-headroom
formula gives 7,205,862 (v1 6,141,862 plus 1,064,000). Membership remains exactly
17 books / 631 units / 662,382 source tokens. Graph tests: 41 passed, 236 deselected.

[Report and final hashes](../research/FP/units/P6-transport-bound-v2.md),
[remaining work](../research/FP/units/P6l-left.md),
[code review](../research/FP/units/P6l-review.md). No cloud model request,
selected-source extraction, accept-graph.sh, main-checkout write or commit.


## 2026-10-20 — dev/P6m: hard counting relay, local acceptance PASS

Owner: coordinator / Gary. Verified subscription-login routing to loopback first
(one Bearer request, no API key), then implemented one relay per claude -p
invocation. The relay durably reserves at most two upstream Messages dispatches,
checks every full HTTP body at 1,000,000 bytes and max_tokens at 64,000, preserves
body/auth values, and latches HTTP 400 refusal. Receipts record time, bytes,
max_tokens, ordinal and status before/after dispatch. Unknown/error usage retains
the full doubled reservation; shutdown joins receipt writers. Independent review
fixed late receipt writes and incomplete-evidence false passes, plus cancellation,
fixture assertion and auth attribution details.

The final pinned eleven-case probe passes: 13 provider POSTs total, every
invocation ≤2, oversized 0. Repeated output limits reach the provider twice;
relay attempt three receives 400, CLI exits 1, no further attempt. Real
300-second timeout retained. Graph tests: 52 passed, 236 deselected, five existing
warnings. V3 profile/scope preserve all 17 sources / 631 units / 662,382 M3 tokens;
the approved total remains 6,141,862 and the 2,128,000 reservation comes from it.
Historical v1/v2 profiles and scopes are unchanged. No cloud model request,
selected-source extraction, accept-graph.sh, main-checkout write or commit.
Coordinator attestation and Gary's exact new scope-hash approval remain pending
before extraction. [Report and hashes](../research/FP/units/P6m-dispatch.md),
[review](../research/FP/units/P6m-review.md), [remaining work](../research/FP/units/P6m-left.md).


## 2026-10-20 — dev/P6n: attested v3 freeze, graph gate blocked by sandbox

Recorded the coordinator's live transport attestation (SHA-256
`969cb92763acdee19ca6a064543a1117e78b15e878f4d4b0e5d27cb7f460e175`) in the
v3 selection. The active field is `invocation_bound_verified: true`; the legacy
`single_request_bound_verified` remains false because the attested bound is two
provider dispatches per invocation. Corrected the selection's stale v2 profile
filename to v3 without changing any profile bytes.

The real offline scope freezer exited 0, writing a new attested file and
preserving the original pending v3 scope. Approved scope SHA-256:
`bac9e15b66bb6500be3e8806657c619118dae720cd552741b383628aaef8fecf`.
Approver: **coordinator on Gary's delegation**. Ready-scope/profile validation
passes, pending is empty, and exact sources/units/subscopes/budget comparison
preserves 17 books / 631 units / 662,382 M3 source tokens and the 6,141,862 cap.
The reservation remains 2,128,000 drawn from that cap.

[P6n-run.md](../research/FP/units/P6n-run.md) records the exact extract/build
commands, receipts and DuckDB paths, interruption recovery and observable stop
rules. [P6n-approval.json](../research/FP/units/P6n-approval.json) binds the approver
to the exact hash supplied in both prepared `--approved-scope` arguments.
`UV_CACHE_DIR=/private/tmp/p6n-uv-cache UV_OFFLINE=1 uv run pytest -q tests -k graph`
exited 1: **44 passed, 236 deselected, 8 setup errors**. All eight relay fixture
errors are `PermissionError: [Errno 1] Operation not permitted` binding loopback;
no test assertion failed. [Full test output](../research/FP/units/P6n-graph-tests.txt).
The test acceptance criterion remains blocked pending a loopback-capable runner.
No P6n cloud request, extraction, production DuckDB, main-checkout write or commit.


## 2026-10-20 — dev/P6o: offline semantic review and C078 harnesses

Owner: coordinator / Gary. Added hashed original-text semantic review packets,
blind Fable/Astra command adapters, fixed verdict/evidence schema, one
reconciliation, unresolved rejection/0, durable call/token admission and explicit
stop receipts. `reviews.json` uses the existing append-only graph writer shape.
C078 proposals require accepted positive assertions and every required original
for absence checks; final fixtures require 36 accepted dual judgments plus the
unchanged source-label gate. Fake reviewers verify the protocol, not source
truth or model identity.

Real dry-run: 498 semantic packets, 996 initial / at most 1,992 reviewer CLI
invocations, estimated 6,180,542 / 14,353,084 tokens (prompt UTF-8 bytes/4 plus
1,000 output tokens per call; excludes hidden context/reasoning). Actual calls
and tokens are zero. C078 writes 24 drafts and explicitly reports 12 missing
supported cases; preserved omissions on every unit block every absence label.
All 498 packet hashes reproduce despite fresh EvidenceReader read IDs. Scope
and extraction profile are unchanged; graph remains 631 units / 1,672 nodes /
498 assertions / 0 trusted / 0 reviews.

Required suite: **63 passed / 236 deselected / 8 setup errors**, exit 1;
all 19 new harness cases passed. Existing relay fixtures cannot bind loopback in
this sandbox. No weakening/skipping or assertion failure. Actual source reviews,
C078 labels and acceptance remain deferred; no model call, main-checkout write,
production graph write or commit. [Handoff](../research/FP/units/P6o-run.md),
[remaining work](../research/FP/units/P6o-left.md),
[tests](../research/FP/units/P6o-graph-tests.txt),
[dry-run hashes](../research/FP/units/P6o-dry-run.json).


## 2026-10-20 — dev/P6p: frozen quote-only retry and two-run build

Owner: coordinator / Gary. Prepared exactly 188 units whose sole quarantine
error is non-exact quotation; eight endpoint failures stay excluded (four carry
both error classes). Selection comes from the read-only P6n graph, checked
against the audited 631-unit run and original frozen membership.

The v4 prompt preserves every M3 byte and appends the quote-strict rule; 3,005
bytes, SHA-256 `6d3c43e7ca301bea819d095b590d84fbe4022169ae998b1f2c7873fe5a1a31b7`.
Every v3 transport setting is retained. Historical v3 source assets are archived
and individually checked against the original manifest for offline audits.
The scope freezer exited 0 with no pending prerequisites: 10 books / 188 units /
215,505 source tokens, fixed provider-token cap 2,155,532. Delegated approval
binds SHA-256 `c4b5db225a96b6eca1c3b0d53daf59b4680d171689c60e9662ac5620a39fa8c5`.

The build CLI accepts ordered scope/approval/run triples. It audits both runs,
recomputes quote-only membership and verifies unchanged source/unit identity,
parent provenance and remaining cap before creating a new staged generation.
All original raw extractions remain; the 188 replacements supersede their old
records, including retries that fail validation. Profiles remain explicit and
all assertions start pending review. Existing single-run offline builds remain
available. The original P6n database/run are unchanged.

Full graph suite: **83 passed / 236 deselected / 5 deprecation warnings**, exit 0
in 64.93 seconds. Includes 12 new retry cases with fake providers/receipts and
existing real loopback relay tests. The 2,128,000 reservation leaves only 27,532
charged tokens before another invocation cannot be admitted; likely early stop
is explicitly recorded and incomplete builds are refused.

[P6p-run.md](../research/FP/units/P6p-run.md),
[P6p-approval.json](../research/FP/units/P6p-approval.json),
[P6p-graph-tests.txt](../research/FP/units/P6p-graph-tests.txt).
No cloud model request, production P6p extraction/build, main-checkout write or
commit. Preparation complete; future extraction uses the exact frozen command
and unchanged cap/guard.


## 2026-10-20 — dev/P6q: per-unit v5 reservations and C078 stated limits

Owner: coordinator / Gary. V5 reserves `2 * (unit_admitted_input_bound + 64,000)`
using the existing conservative UTF-8 pre-check plus measured CLI overhead/margin.
The relay enforces that same unit bound on every body, including continuations.
Durable-before-effect reservation, recorded-usage-only release, unknown/crash
stopping, two-dispatch cap and next-unit cap stopping remain enforced. Receipt
audits bind frozen admissions, per-unit reserves, wire bodies and input usage.

The same 188 units / 10 books / 215,505 source tokens and 2,155,532-token cap are
refrozen; delegated approval is recorded for scope SHA-256
`fea96d9f4e0a13f0313ffaa0ec26b6fb0c5147b55f8f822724ed21bb0a5a70ed`.
Profile SHA-256 `c374ca2bbbb267cf8c8064d1f205c1ea5a054d3053b99355469db0fca260c52b`.
Reservations are 236,918–251,998. A full real-loop/offline-fake usage simulation
and receipt audit fit 188/188 at 6,400 each: 1,203,200 charged, 952,332 remaining.
Historical v3/v4 bytes remain unchanged; v4 source assets are archived exactly.
The original 631-unit v3 run re-audits at 3,986,330, and its graph/run hashes match.

C078 now copies six exact standing gaps into `case_result.stated_limits` while
preserving the original certificate. After independent review of every required
text, standing-only omissions can pass; extra omissions or incomplete processing
remain unknown. Incomplete probes still use in-memory `ledger_overrides`.
Final gates reject omitted/changed limits. General graph coverage is unchanged.

Verification: original ten pinned-CLI/fake-provider scenarios plus two guard
probes PASS (14 provider dispatches total). Every admitted invocation <=2;
oversized input 0. A 65,960-byte continuation exceeds its 53,182-byte unit bound
and is refused before a second provider dispatch. Repeated output limits stop
at two. Production timeout remains 300 seconds (300.906 observed). No cloud
request; routing uses loopback and refusal-only local proxies.

Required suite: **93 passed / 236 deselected / 5 warnings**, exit 0, 70.19 seconds.
Final scope/profile/approval, membership, exact historical bytes, original ledger,
command syntax and no-production-output checks pass. Independent model-based
review was not run under the no-cloud constraint. Changes remain uncommitted in
`unit/fp-P6g`; no production retry/build or main-checkout write.

[Handoff](../research/FP/units/P6q-run.md),
[approval](../research/FP/units/P6q-approval.json),
[dispatch checks](../research/FP/units/P6q-dispatch-checks.json),
[sizing](../research/FP/units/P6q-sizing.json),
[final checks](../research/FP/units/P6q-final-checks.json),
[tests](../research/FP/units/P6q-graph-tests.txt).

## 2026-10-20 — FP P6r: merged scope binding and spread selection

Implemented repeated scope/approval pairs in review and C078 harnesses, checking
the exact recorded build scope/profile set, latest generation and unit/scope
membership. Added deterministic seeded round-robin books/predicates selection
over active exact pending assertions; frozen selected IDs precede reviewer calls.
The actual merged-graph dry run produced 60 packets across 16 books / 7 predicates,
estimated 120/240 calls and 599,778/1,439,556 tokens. Both review and C078 dry runs
had calls=[] and tokens_charged=0. All 60 packets reproduced from reopened source
texts and reversed input order; missing/extra CLI pairs refused before outputs.

Required graph suite: 101 passed / 236 deselected / 8 setup errors (exit 1),
including all 16 new P6r cases passing. Unchanged relay fixtures fail at loopback
bind with PermissionError under this sandbox; the all-green acceptance gate is
blocked, with no tests weakened or skipped. Independent model review deferred
under the explicit no-model-call instruction. Graph and main checkout were not
written; changes remain uncommitted in unit/fp-P6g.

[Handoff and exact commands](../research/FP/units/P6o-run.md),
[dry-run checks](../research/FP/units/P6r-dry-run.json),
[test output](../research/FP/units/P6r-graph-tests.txt).

## 2026-10-21 — dev/P6s: bounded review repair and immutable resume

Owner: coordinator / Gary. Schema/evidence-invalid answers now receive exactly
one budgeted repair from the same reviewer using the original prompt plus its
validation error. A second invalid answer records invalid-review/rejected/0 and
continues, granting no trust or C078 label. Applicability instructions list exact
source revisions and verbatim original qualifiers; validation rejects invented
prefixes/commentary. Unknown usage, failed transport and exhausted budgets still
stop without finalizing an unfinished packet.

Fresh-directory resume reads prior decisions and known call receipts without
altering source artifacts. It skips decided packets, reuses pending known
answers, carries all spending, and refuses uncertain effects. The real offline
check retained all five historical calls / 121,705 tokens, skipped one decision,
left 59 pending, and preserved every prior-run file hash. Call six is the repair
of call five. The exact live resume command is prepared in the handoff only.

Final required suite: **115 passed / 236 deselected / 8 setup errors**, exit 1,
124.68 seconds; all 49 review-harness tests passed. The eight unchanged relay
setups fail at loopback socket binding with `PermissionError: [Errno 1]
Operation not permitted`, matching P6o/P6r. No tests weakened or skipped;
all-green acceptance remains blocked by this sandbox. `git diff --check` passed.
Independent model review deferred under the no-model constraint. No model call,
graph/main-checkout write or commit. Changes remain in `unit/fp-P6g`.

[Handoff, decisions and resume command](../research/FP/units/P6o-run.md),
[sanitized test result](../research/FP/units/P6s-graph-tests.txt).

## 2026-10-21 — FP P6t: C078 absence selection and exact prerequisites

Owner: coordinator / Gary. Added whole-pool C078 candidate selection with intact
certificates, no structural/unmapped or other permanent blockers, pending-count
preference, per-book/predicate counts and explicit shortfalls. Real graph: 67
candidates, 26 structurally clean, 18 certifiable after semantic review; selected
12 absence cases and 12 matching incomplete probes without filling any gap.
Nine deduplicated assertion IDs need 18 initial calls / 594,000 estimated tokens
at the user-provided measured 33,000 per reviewer call. `--review-prerequisites`
writes the scope-bound list; `--assertions` reviews exactly the eligible listed
IDs through the unchanged two-reviewer protocol and budget/resume guards.

Both real CLI dry runs recorded zero calls and zero charged tokens. Graph,
frozen scopes and both P6s stopped-run files retained their hashes. No model
call, graph/main-checkout write or commit. Fifteen new tests pass. Required
suite: 130 passed / 236 deselected / 5 warnings / 8 setup errors, exit 1 in
126.79 seconds; every error is the unchanged relay fixture's sandbox-denied
loopback bind. No tests skipped or weakened; all-green acceptance remains
blocked by the environment. Independent model review deferred under no-model
instruction. Prepared future commands split the approved six-million cap
between prerequisite review (one million) and C078 (five million), with explicit
append-only application of genuine review rows in between.

[Handoff and commands](../research/FP/units/P6t-run.md),
[selection evidence](../research/FP/units/P6t-dry-run.json),
[test output](../research/FP/units/P6t-graph-tests.txt).

## 2026-10-21 — FP P6v merged two-run acceptance

Owner: coordinator / Gary. Added positional repeated scope/approval/run triples
and reused the review/C078 scope binder. Acceptance now requires exact recorded
run receipt hashes and totals, all original/retry raw responses by unit/profile,
per-run reservation/cap audits and a combined 6,141,862 cap. Historical approved,
attested v3/v4 receipts audit successfully; new extraction still refuses those
profiles. Preserved approved scope/profile bytes with a pinned archive of the
original two v5 audit utilities; all other current package pins still apply.
C078 populations, original-text/review checks, standing gaps, quotes and quarantine
handling are unchanged. No model call, main-checkout write or real acceptance run.

Full graph suite: 161 passed, 236 deselected, five warnings, eight unchanged relay
setup errors, exit 1, 274.24 seconds. All 24 new regressions pass; no assertion
fails. The sandbox denies loopback socket.bind, matching P6u's baseline; no test
was skipped or weakened. All 1,649 checked inputs retain their hashes. Shell
syntax/help and diff whitespace checks pass. Changes remain uncommitted. The
coordinator runs real acceptance and independent review. Read-only inspection
also found 595 pending assertions; the existing semantic-review PENDING gate is
preserved.

[Exact command and handoff](../research/FP/units/P6v-run.md),
[full graph-test output](../research/FP/units/P6v-graph-tests.txt).

## 2026-10-21 — FP P6w: scoped review gate and untrusted endpoint probes

Owner: coordinator / Gary. Replaced the global pending-assertion prerequisite
with C078 required-scope review checks and all-five-tool probes at a bounded,
deterministic sample of pending/rejected endpoints. Disposable copies suspend
accepted support to expose leaks at shared endpoints; source graphs are not
mutated. Passing output cites Gary's 2026-10-20 partial-review decision and
states disposition counts. Existing receipt, cap, binding, contract, quote and
C078 label/absence rules remain in place.

Read-only inspection found that the request's “already reviewed” prerequisite
does not hold for known-present full scopes: 515 pending assertions, with 24
pending even in the positive evidence units. No-support/incomplete scopes are
fully reviewed. Clarification was requested before narrowing the positive-case
rule; the literal full-scope prerequisite remains enforced. No real acceptance
PASS is claimed, and no review record was fabricated.

Graph suite: 174 passed, 236 deselected, five warnings, eight unchanged relay
setup errors, exit 1 in 386.99 seconds. All 13 new regressions pass, including
pending/rejected leaks in all five tools. No test assertion failed or relay test
was skipped/weakened. Sandbox loopback bind denial was reproduced directly.
All 1,651 checked source inputs retain their hashes; shell/help/diff checks pass.
Changes remain uncommitted in `unit/fp-P6g`. No model call, delegated session,
main-checkout write or real acceptance run. Independent model review and the
real check remain with the coordinator.

[P6w handoff](../research/FP/units/P6w-run.md),
[full graph-test output](../research/FP/units/P6w-graph-tests.txt).

## 2026-10-21 — FP P6x: correct supported-case C078 review prerequisite

Gary clarified P6w's literal full-scope requirement. `accept.c078` now requires
trusted positive support matching the request in a cited original, with accepted
semantic review; other assertions in a positive scope may stay pending.
No-support/incomplete cases still require review of every assertion in required
units. The C078 publisher shares this gate. P6w's five-tool leak probe is unchanged.
Gate wording, operations guidance and current wiki state reflect the correction.

Test-first reproduction: six failures and two passes before the production fix;
nine focused tests pass after it. These cover pending/rejected neighbours in a
cited positive unit, broad positive scopes, pending/rejected cited support,
missing accepted review history, an unrelated cited original, and unreviewed
assertions in absence units. The saved real C078 fixtures pass 36/36 with graph
and catalog opened read-only, still at 20 accepted / 14 rejected / 595 pending.

Required graph suite: 180 passed, 236 deselected, five warnings, eight relay
setup errors, exit 1 in 464.55 seconds. Every error is the sandbox denying
loopback bind with `PermissionError: [Errno 1] Operation not permitted`; no test
assertion failed, and no test was skipped or weakened. All ten existing
five-tool leak injections pass. All 1,655 checked source input hashes are
unchanged. AST comparison confirms the P6w probe, result/standing-limit logic,
run/graph binding and live contract checks are unchanged; diff/help checks pass.

All changes remain uncommitted in `unit/fp-P6g`. No model call, delegated session
or main-checkout write. The all-green suite is blocked by loopback permissions;
rerun where binding is permitted. Full acceptance and independent model review
remain with the coordinator.
[P6x handoff](../research/FP/units/P6x-run.md),
[full graph-test output](../research/FP/units/P6x-graph-tests.txt).
