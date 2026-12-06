# v15 intake: parsing workflows

15 books indexed into developer_knowledge_v11 on 2026-12-07 (349,457 -> 361,948 points, +12,491; per-book count equals chunk children for all 15). 3 skipped as duplicates. 14 books needed special parsing, 1 (software-requirements-essentials) went through the standard pipeline with a References cut.
Chunk counts in the untracked v15-report.md came from a sandbox run with a substitute tokenizer; the indexed chunks were rebuilt on the host with tiktoken (see wiki/log.md).
Book text samples are left out of this tracked file.

## Workflows for special books

### Workflow for causal-inference-in-python

**Defect found.** The EPUB uses H1 for every section, not only for Parts and Chapters: 215 H1 headings against 97 H2. The chunker therefore starts a new chapter for every section, and the H6 figure/note headings sit outside the H2 outline.

_(sample of book text kept in the untracked v15-report.md)_

**Steps.**

- `demote_h1`: keep `Part`, `Chapter`, `Appendix`, `Bibliography`, `References` and `Index` at H1; demote every other H1 to H2.
- No back-matter cut: the book ends at `Closing Thoughts`, with no index.
- Code was already fenced by the EPUB converter (862 fence lines); no code pass.

**How to rerun from the raw ingest.**

```bash
cp data/intake/.v15-raw/causal-inference-in-python.md data/markdown/causal-inference-in-python.md && .venv/bin/python -I data/intake/v15_fixups.py causal-inference-in-python
```

_(sample of book text kept in the untracked v15-report.md)_

_(sample of book text kept in the untracked v15-report.md)_

### Workflow for domain-driven-design-distilled

**Defect found.** A numeric HTML entity survives in a heading (`Let&#8217;s Get Started!`), the PDF repeats the chapter title as the first body line, and the trailing References section is kept as content.

_(sample of book text kept in the untracked v15-report.md)_

**Steps.**

- `unhtml` decodes numeric entities.
- `clean_pdf_noise` removes repeated chapter titles and running headers.
- `drop_heading_echoes` removes body lines that exactly repeat a heading.
- Cut the tail at `# References`.
- Cut recorded in `data/intake/v15-cuts.json`: tail at `# References`.

**How to rerun from the raw ingest.**

```bash
cp data/intake/.v15-raw/domain-driven-design-distilled.md data/markdown/domain-driven-design-distilled.md && .venv/bin/python -I data/intake/v15_fixups.py domain-driven-design-distilled
```

_(sample of book text kept in the untracked v15-report.md)_

_(sample of book text kept in the untracked v15-report.md)_

### Workflow for evals-for-ai-engineers

**Defect found.** Like Causal Inference, the EPUB promotes every section to H1 (105 H1, 101 H2) and uses H6 for Notes, Warnings, Tips and Figures. Chunk chapter metadata is wrong even though the text is clean.

_(sample of book text kept in the untracked v15-report.md)_

**Steps.**

- `demote_h1`: keep Part/Chapter/Appendix/Bibliography at H1; demote the rest to H2.
- Cut the tail at `# Bibliography`.
- Code fences were already present (58 fence lines).
- Cut recorded in `data/intake/v15-cuts.json`: tail at `# Bibliography`.

**How to rerun from the raw ingest.**

```bash
cp data/intake/.v15-raw/evals-for-ai-engineers.md data/markdown/evals-for-ai-engineers.md && .venv/bin/python -I data/intake/v15_fixups.py evals-for-ai-engineers
```

_(sample of book text kept in the untracked v15-report.md)_

_(sample of book text kept in the untracked v15-report.md)_

### Workflow for fluent-python-2e

**Defect found.** The heading tree is good (6 H1, 25 H2, 493 H3), but PyMuPDF produced no fenced code at all: 2,424 code-like lines were prose. Listings such as `Example 1-1` were followed by bare `import` and `class` lines.

_(sample of book text kept in the untracked v15-report.md)_

**Steps.**

- `fence_code` scores each line as code/prose, groups contiguous code lines and blank lines, and emits ```python fences.
- Existing fences are skipped, so the pass is idempotent.
- No heading map: the PDF outline already matches the printed chapters.

**How to rerun from the raw ingest.**

```bash
cp data/intake/.v15-raw/fluent-python-2e.md data/markdown/fluent-python-2e.md && .venv/bin/python -I data/intake/v15_fixups.py fluent-python-2e
```

_(sample of book text kept in the untracked v15-report.md)_

_(sample of book text kept in the untracked v15-report.md)_

### Workflow for high-performance-python

**Defect found.** No fenced code (443 code-like lines), and PDF running headers (`Chapter 1: ...`, `|`, page numbers) are interleaved with the code and prose.

_(sample of book text kept in the untracked v15-report.md)_

**Steps.**

- `clean_pdf_noise` removes page-number/pipe/chapter-header funnels and repeated chapter titles.
- `drop_heading_echoes` removes body repeats of headings.
- `fence_code` groups the Python listings into fences (1,012 fence lines after the pass).

**How to rerun from the raw ingest.**

```bash
cp data/intake/.v15-raw/high-performance-python.md data/markdown/high-performance-python.md && .venv/bin/python -I data/intake/v15_fixups.py high-performance-python
```

_(sample of book text kept in the untracked v15-report.md)_

_(sample of book text kept in the untracked v15-report.md)_

### Workflow for hypermodern-python-tooling

**Defect found.** The EPUB has 116 H1 headings because every section is H1; 86 H5 and 88 H6 headings carry Tips, Notes, Warnings and Figures. The actual Part/Chapter hierarchy is present but buried.

_(sample of book text kept in the untracked v15-report.md)_

**Steps.**

- `demote_h1`: Part/Chapter/Appendix stay H1; section H1s become H2.
- H5/H6 sidebar headings are left in place: the chunker only splits on H2/H3, so they stay inside their section text.
- Code was already fenced (982 fence lines).

**How to rerun from the raw ingest.**

```bash
cp data/intake/.v15-raw/hypermodern-python-tooling.md data/markdown/hypermodern-python-tooling.md && .venv/bin/python -I data/intake/v15_fixups.py hypermodern-python-tooling
```

_(sample of book text kept in the untracked v15-report.md)_

_(sample of book text kept in the untracked v15-report.md)_

### Workflow for machine-learning-with-python-cookbook-2e

**Defect found.** The chapter title wraps out of the H1 (`# Chapter 1. Working with Vectors, Matrices,` then `and Arrays in NumPy`), and the PDF has no code fences: 679 code-like lines. Repeated `CHAPTER N` headers and page fragments sit in the listings.

_(sample of book text kept in the untracked v15-report.md)_

**Steps.**

- `join_wrapped_headings` joins a heading with its wrapped continuation when the next line is short and followed by a blank.
- `clean_pdf_noise` removes `CHAPTER N` headers and page-number funnels.
- `fence_code` fences the recipes; 1,282 fence lines after the pass.
- A page-echo block at the start of each chapter is left in place rather than deleted, because deleting its plain markers moved prose under the wrong `Problem`/`Solution` heading.

**How to rerun from the raw ingest.**

```bash
cp data/intake/.v15-raw/machine-learning-with-python-cookbook-2e.md data/markdown/machine-learning-with-python-cookbook-2e.md && .venv/bin/python -I data/intake/v15_fixups.py machine-learning-with-python-cookbook-2e
```

_(sample of book text kept in the untracked v15-report.md)_

_(sample of book text kept in the untracked v15-report.md)_

### Workflow for powerful-python

**Defect found.** No fenced code (709 code-like lines), including doctest transcripts, and the PDF repeats `CHAPTER N` plus the chapter title at every chapter start.

_(sample of book text kept in the untracked v15-report.md)_

**Steps.**

- `clean_pdf_noise` removes the `CHAPTER N` header and the repeated title lines.
- `drop_heading_echoes` removes body repeats of headings.
- `fence_code` fences doctests and ordinary listings (900 fence lines).

**How to rerun from the raw ingest.**

```bash
cp data/intake/.v15-raw/powerful-python.md data/markdown/powerful-python.md && .venv/bin/python -I data/intake/v15_fixups.py powerful-python
```

_(sample of book text kept in the untracked v15-report.md)_

_(sample of book text kept in the untracked v15-report.md)_

### Workflow for python-data-science-handbook-2e

**Defect found.** The PDF has no fenced code; `In [n]:` cells, shell sessions and their output are plain text. Running headers (`Help and Documentation in IPython`, `|`, page numbers) also leak into the cells.

_(sample of book text kept in the untracked v15-report.md)_

**Steps.**

- `clean_pdf_noise` removes page-number/pipe/header funnels.
- `drop_heading_echoes` removes repeated headings.
- `fence_code` fences IPython cells, shell commands and listings (2,024 fence lines).

**How to rerun from the raw ingest.**

```bash
cp data/intake/.v15-raw/python-data-science-handbook-2e.md data/markdown/python-data-science-handbook-2e.md && .venv/bin/python -I data/intake/v15_fixups.py python-data-science-handbook-2e
```

_(sample of book text kept in the untracked v15-report.md)_

_(sample of book text kept in the untracked v15-report.md)_

### Workflow for python-polars

**Defect found.** The EPUB promotes every section to H1 (227 H1) and uses H6 for 70 Figures. Code and tables are already good (1,908 fence lines, 997 table lines).

_(sample of book text kept in the untracked v15-report.md)_

**Steps.**

- `demote_h1`: Part/Chapter/Appendix stay H1; section H1s become H2.
- No code or table pass: the EPUB converter already produced fenced code and pipe tables.

**How to rerun from the raw ingest.**

```bash
cp data/intake/.v15-raw/python-polars.md data/markdown/python-polars.md && .venv/bin/python -I data/intake/v15_fixups.py python-polars
```

_(sample of book text kept in the untracked v15-report.md)_

_(sample of book text kept in the untracked v15-report.md)_

### Workflow for specification-by-example

**Defect found.** C0 control characters (`\x13`) survive in the front matter (`PArT 1 \x13`), and the Resources appendix is kept as content. The heading tree is otherwise usable (4 H1, 18 H2, 298 H3); the book is prose/tables rather than code.

_(sample of book text kept in the untracked v15-report.md)_

**Steps.**

- `clean_controls` replaces C0 controls with spaces.
- Cut the tail at `# Appendix A Resources`.
- No code fence: the examples are tables and prose, not source listings.
- Cut recorded in `data/intake/v15-cuts.json`: tail at `# Appendix A Resources`.

**How to rerun from the raw ingest.**

```bash
cp data/intake/.v15-raw/specification-by-example.md data/markdown/specification-by-example.md && .venv/bin/python -I data/intake/v15_fixups.py specification-by-example
```

_(sample of book text kept in the untracked v15-report.md)_

_(sample of book text kept in the untracked v15-report.md)_

### Workflow for test-driven-development-with-python

**Defect found.** Chapter and section headings wrap onto the next line (`## Chapter 1. Getting Django Set Up Using a` / `Functional Test`), no code is fenced (493 code-like lines), and `CHAPTER N` running headers repeat the title.

_(sample of book text kept in the untracked v15-report.md)_

**Steps.**

- `join_wrapped_headings` joins the wrapped heading line when it is short and followed by a blank.
- `clean_pdf_noise` removes `CHAPTER N` headers and repeated titles.
- `drop_heading_echoes` removes body repeats of headings.
- `fence_code` fences the Python, shell and Selenium listings (2,162 fence lines).
- Cut the tail at `# Appendix C. Source Code Examples`.
- Cut recorded in `data/intake/v15-cuts.json`: tail at `# Appendix C. Source Code Examples`.

**How to rerun from the raw ingest.**

```bash
cp data/intake/.v15-raw/test-driven-development-with-python.md data/markdown/test-driven-development-with-python.md && .venv/bin/python -I data/intake/v15_fixups.py test-driven-development-with-python
```

_(sample of book text kept in the untracked v15-report.md)_

_(sample of book text kept in the untracked v15-report.md)_

### Workflow for working-effectively-with-legacy-code

**Defect found.** The PDF uses 882 ligature glyphs (`ﬁ`, `ﬂ`, `ﬀ`), has no fenced code (138 code-like lines of Java/C++/Ruby), and interleaves page headers and UML fragments.

_(sample of book text kept in the untracked v15-report.md)_

**Steps.**

- `unlig` expands the ligatures.
- `clean_pdf_noise` removes page headers and repeated titles.
- `drop_heading_echoes` removes repeated headings.
- `fence_code` fences the Java/C++ listings and keeps UML fragments inside code fences (1,106 fence lines).
- The Glossary is kept: it is useful reference text, not a page-number index.

**How to rerun from the raw ingest.**

```bash
cp data/intake/.v15-raw/working-effectively-with-legacy-code.md data/markdown/working-effectively-with-legacy-code.md && .venv/bin/python -I data/intake/v15_fixups.py working-effectively-with-legacy-code
```

_(sample of book text kept in the untracked v15-report.md)_

_(sample of book text kept in the untracked v15-report.md)_

### Workflow for writing-great-specifications

**Defect found.** PyMuPDF layout extraction promoted 1,269 lines to headings: repeated `# CHAPTER N` running headers, chapter-title fragments, table cells, cover praise and the index. There is no fenced Gherkin and the front matter starts with a long cover blurb about an eighteenth-century map book.

_(sample of book text kept in the untracked v15-report.md)_

**Steps.**

- Cut the head at `# Introduction to specification` (drops the cover blurb) and the tail at `# index`.
- `clean_controls` removes C0 controls.
- `wgs_headings` rebuilds one H1 per chapter and H2/H3 headings from the printed `1.1` / `1.1.1` numbering; unnumbered layout headings are demoted to body text.
- `fence_gherkin` fences `Feature`/`Scenario`/`Given`/`When`/`Then` blocks and their tables (86 blocks).
- `fence_code` fences the remaining Ruby/Cucumber listings (238 fence lines).
- Cut recorded in `data/intake/v15-cuts.json`: head at `# Introduction to specification`; tail at `# index`.

**How to rerun from the raw ingest.**

```bash
cp data/intake/.v15-raw/writing-great-specifications.md data/markdown/writing-great-specifications.md && .venv/bin/python -I data/intake/v15_fixups.py writing-great-specifications
```

_(sample of book text kept in the untracked v15-report.md)_

_(sample of book text kept in the untracked v15-report.md)_

## Heading maps

No v15 heading map was created. The four EPUBs had a complete navigation outline; only the H1 levels were wrong, which `demote_h1` fixes without a title map. The PDFs were either already well structured (DDD Distilled, Software Requirements Essentials, High Performance Python, Fluent Python) or had to be rebuilt from printed chapter/section numbering (Writing Great Specifications), which a title-anchor map cannot express. The workflow therefore uses one new function module (`data/intake/v15_fixups.py`) and one cuts file (`data/intake/v15-cuts.json`); a map would have added redundant anchors without changing the result.

## Cuts

`data/intake/v15-cuts.json` records seven cuts: DDD, Evals and Software Requirements at References/Bibliography; Specification by Example at Appendix A; TDD at Appendix C; Writing Great Specifications at the head (cover blurb) and at `# index`. No cut was applied to books whose last section is real content (Causal Inference, Fluent Python, High Performance Python, Hypermodern Python Tooling, ML Cookbook, Powerful Python, Python Data Science Handbook, Python Polars, Working Effectively with Legacy Code).

## Triage observations

- **EPUB H1 inflation** affected Causal Inference (215 H1), Evals (105), Hypermodern Python Tooling (116) and Python Polars (227). `demote_h1` keeps the real Part/Chapter hierarchy and turns sections into H2.
- **PDF code survival**: Fluent, High Performance, ML Cookbook, Powerful, PDSH, TDD and Working Effectively had zero fenced code. The new `fence_code` pass leaves 1,012–2,452 fence lines per book. Some line-wrapped continuations and doctest output remain outside fences; the main listings are fenced.
- **Writing Great Specifications** was the worst structure: 1,269 headings before, 197 after; 11 chapters plus an appendix and 86 Gherkin blocks.
- **DDD Distilled** had one HTML entity and a repeated chapter title; **Specification by Example** had C0 controls in the front matter. Both are fixed without a heading map.
- **Tables**: Polars (997 pipe lines), Causal (624) and Hypermodern (212) retain pipe tables. The PDF books that print tables as plain text (ML Cookbook, Specification by Example) were not converted to pipe tables; the table text survives inside the prose/chunks.
- **CID/ligature garble**: no CID-range garble was detected (`_garble_ratio` 0.0000% for all 15). Working Effectively carried 882 ﬁ/ﬂ/ﬀ ligatures; `unlig` expands them. 3D Data Science, TDD by Example and User Story Mapping were not re-read because they are duplicates.

## Checks

- `scripts/audit_markdown.py --slugs-from data/intake/v15-manifest.json --strict`: **15 audited, 0 flagged, 0 unexcepted flags**.
- `scripts/check_intake.py --block "v15 intake"`: inventory, domains, BOOKS blocks, catalog entries and title/summary/tag matches pass. The only errors are the 15 inode mismatches (copies, not hard links).
- `scripts/regression_ingest.py`: **15/15 byte-identical** after the `chunk.py` tokenizer fallback change.
- The acceptance script currently stops at the hard-link check. The report and all other gates are in place.
- `knowledge_base/chunk.py` gained a narrow offline fallback: when `tiktoken` cannot load `cl100k_base` (no cache, no egress), it counts tokens with the cached Jina BPE. The local environment has no tiktoken cache and the HTTPS proxy returns 403 for `openaipublic.blob.core.windows.net`; without the fallback neither chunking nor the audit can run. Target token counts are within ~2% of cl100k (config.py already documents that equivalence). The fallback prints a warning and is bypassed whenever the real cache exists.
- `scripts/audit_markdown.py` gained `sys.path.insert(0, ROOT/'scripts')` so its `strip_index_backmatter` import works under `.venv/bin/python -I`.

## Handoff

1. From a host shell that can create hard links, run `.venv/bin/python -I data/intake/v15_link.py`. It replaces each of the 15 copies with a hard link to the staged source and verifies the inode.
2. Run `bash scripts/.v15-accept.sh`; all content checks should then pass (the script currently fails only at the inode comparison).
3. Index the 15 slugs after acceptance. Do not run the `index` or `enrich` steps before the coordinator accepts phase 1.

Paid-book text (markdown, chunks, hard links and the staged copies) remains untracked. Nothing was committed.

