# v10 Source Intake Report

**Verdict: PASS.** Eight systems-thinking and economics books from `~/Downloads` (staged as hard links in `~/Documents/books/v10`) are registered, ingested, chunked and indexed into `developer_knowledge_v11`, all in the `management` domain.

## Acceptance checks

| Command | Result |
|---|---|
| `.venv/bin/python scripts/check_intake.py --source-dir ~/Documents/books/v10 --manifest data/intake/v10-manifest.json --block "v10 intake"` | PASS, no errors |
| `.venv/bin/python scripts/audit_markdown.py --slugs-from data/intake/v10-manifest.json` | PASS, 8 audited, 0 flagged |
| `.venv/bin/python scripts/regression_ingest.py` | PASS, 15/15 byte-identical |
| `.venv/bin/python -m pytest tests/test_check_headings.py -q` | PASS, 10 passed |
| Qdrant point count per book against chunk children | 8/8 equal; collection 330,833 → 337,911 (+7,078) |
| `check_intake.py` with no arguments (v8 batch) | FAIL: `~/Documents/books` no longer holds the v8 sources (0 found). Not caused by this intake. |

## Rows

| File | Slug | Children | Fix |
|---|---|---|---|
| `Business dynamics systems thinking and modeling for a complex world, None (Sterman, John, None).pdf` | `business-dynamics` | 2,185 | Word-gap spacing; heading map (22 chapters, 2 appendices, 362 sections) |
| `Limits to Growth The 30-Year Update (Donella H. Meadows, Jørgen Randers etc.).epub` | `limits-to-growth-30-year-update` | 711 | none |
| `Small Is Beautiful Economics as if People Mattered (E. F. Schumacher).pdf` | `small-is-beautiful` | 461 | heading map (4 parts, 19 chapters, epilogue) |
| `The Black Swan Second Edition … (Nassim Nicholas Taleb).epub` | `black-swan-2e` | 1,486 | none |
| `The Fifth Discipline … (Peter M. Senge [Senge, Peter M.]).epub` | `fifth-discipline` | 1,067 | none |
| `Thinking in Systems A Primer (Donella H. Meadows).epub` | `thinking-in-systems-primer` | 425 | heading map (3 parts, 7 chapters, appendix) |
| `Thinking in Systems and Mental Models … (Marcus P. Dawson).epub` | `thinking-in-systems-mental-models` | 565 | heading map (2 parts, 53 chapters) |
| `Tools of Systems Thinkers (Albert Rutherford).epub` | `tools-of-systems-thinkers` | 178 | heading map (9 chapters; title page, contents, references and notes removed) |

## Code and data changes

- `knowledge_base/ingest.py`: `_join_spans` inserts a space where a PDF line has a visible gap between text runs. Enabled only for `business-dynamics` (`_SPACE_FROM_GAPS`), whose PDF stores every word as a separate run with no space character; without it the book came out as 45,630 run-together words instead of 365,000. Enabled for all no-bookmark PDFs, the same change alters 11 indexed books (for example +15,707 words in `ai-modern-approach`), so it stays opt-in.
- Five heading maps in `data/intake/heading-maps/`.
- `scripts/build_catalog.py` TAGS: `economics`, `sustainability`, `system-dynamics`, `risk-uncertainty`, `decision-making`.
- BOOKS block `v10 intake` in `knowledge_base/config.py` and `scripts/remote_index.py`; eight catalog entries.

## Known limits

- `business-dynamics`: 6 of 386 subsection titles are spelled differently in the PDF text (for example `Th© Contribution of Stocks`) and were not placed; their text stays in the parent section. Passages keep the PDF's `¬` line-break hyphens and running page headers.
- `black-swan-2e` and `limits-to-growth-30-year-update` keep their notes and bibliography, as other EPUBs in the index do.
- Indexing needs `KB_COLLECTION=developer_knowledge_v11`: `ensure_collection` checks collection names but not aliases, so with the default `developer_knowledge` it tries to create a collection over the alias and Qdrant refuses. `index_all` also stops on `data/chunks/v10-gate-parent-map.json`, which is not a book; that happens after all new books in alphabetical order, so nothing was lost here.
