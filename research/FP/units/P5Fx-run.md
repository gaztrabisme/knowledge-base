# P5Fx — figure search excluded from this release (2026-10-31)

Owner: Huy / coordinator. Workspace: `unit/fp-P5F`, P5F worktree only.

## Current state

Implemented. **241 focused tests pass** with the requested main-checkout
interpreter. The exclusion probe passes for both worktree and live checkout code,
and prints `figure search: EXCLUDED, trial did not pass`. The full shell check
was interrupted during exhaustive occurrence verification after 370.98 seconds;
its text live gate is blocked by sandbox localhost permissions and permanent
storage is still pending. **No row-9 PASS is claimed.** Figure trial remains
unpassed and unscored.

## Merge

The real `git merge --no-commit --no-ff main` was refused before changing files:

```text
fatal: update_ref failed for ref 'ORIG_HEAD': cannot lock ref 'ORIG_HEAD': Unable to create '/Users/GaryT/Documents/Work/tools/knowledge-base/.git/worktrees/P5F/ORIG_HEAD.lock': Operation not permitted
```

Merged file contents were then prepared in this authorized worktree with an
isolated temporary Git directory, reading shared objects without writing them.
Main revision: `b5fe6745e63dd1a4b1edafd70ef83dfefea5bf6e`. The three-way merge
reported no conflicts, including in `wiki/`. The real branch/index/merge metadata
are unchanged; this is **not a completed branch merge**.

A merge-only commit was prepared in the isolated repository using
`git commit -F <file>`: `f12784ad5996f3188d4567a99d301a165b336245`, parents
`1e9bc46cbdad5ec233ee81fdf025e1e0df5812c7` and
`b5fe6745e63dd1a4b1edafd70ef83dfefea5bf6e`. Its complete staged patch was compared
byte-for-byte with the pre-implementation merge patch before committing. It
contains no P5Fx changes. Its message ends:

```text
Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
```

GPG could not reach its agent inside the sandbox, so this temporary merge commit
is unsigned (`commit.gpgsign=false` for that command only). No signing or Git
configuration was changed. The 2,244-byte portable
[`P5Fx-main-merge.bundle`](P5Fx-main-merge.bundle) verifies successfully against the
real repository. Temporary metadata and the original merge patch are located via
`/tmp/P5Fx-merge-context.json`.

Coordinator finalization **outside the sandbox**, from this P5F worktree:

```sh
test "$(git rev-parse HEAD)" = 1e9bc46cbdad5ec233ee81fdf025e1e0df5812c7
git fetch research/FP/units/P5Fx-main-merge.bundle refs/heads/unit/fp-P5F
test "$(git rev-parse FETCH_HEAD)" = f12784ad5996f3188d4567a99d301a165b336245
git reset --mixed FETCH_HEAD
```

`reset --mixed` installs the prepared merge on this branch and updates its index;
it leaves all working files intact. Every P5Fx change remains uncommitted. Do not
use `--hard`. If the first guard fails, reconcile intervening branch changes first.

## Key decisions and evidence

- Grounded: pi-mind `wiki/decisions.md`, line 83 (2026-10-31), explicitly excludes
  figure search, changes row 9's bar, and states the original trial bar was unmet.
  Local amendment precedent: `scripts/fp/gitignore_amendment.py` pins the complete
  approval record independently of its self-reported digest.
- Knowledge-base literature search: null / skipped under the explicit no-model-call
  constraint. This is execution of the supplied release decision; the relevant
  project decision, frozen rule and existing verification code were read directly.
- Counts use only `answer-status.jsonl` and the `arm` property in each blind-key
  entry. No anonymous answer, answer text, question identity, or score is inspected.
- Treatment completed 0, 0, 16 and 9 of 24 answers across `trial-p5fd-1` through
  `trial-p5fd-4`. Completion is an upper bound, not a correctness score. None
  reached 20 completed answers and none was scored.
- Catalog has 425,307 chunks: 424,004 `mapped` text locators, 840 `drifted`, and
  463 `not found`. The mapped text locators are `markdown-lines`/`legacy-chunk`,
  without original page mapping. The remaining 1,303 must not be described as
  page-linked. The newer representation generation separately contains 5,414
  original resource mappings, of which 723 have a PDF `page` field; these are
  different instruments and do not replace the decision's catalog counts.

## Validation

The record is `data/baseline/figure-search-exclusion-2026-10-31.json`. It preserves
the entire frozen rule, including 20/24 and strictly beating control. Its fixed
approval binding is
`aca110337d992b1e99545180bc35e5b2192548f1a28cf9f6021ab432e6079049`.
The verifier checks that pin, each status-file fingerprint, fresh aggregate arm
counts, and fresh read-only catalog counts. Rebinding a changed record fails.
An unavailable/missing record or exposure probe raises `ValueError`, making the
required stage **FAIL**, including when the underlying error is a missing file.

The default-exposure probe uses each checkout's actual FastMCP registry through
an in-process MCP client. It lists tools, checks default schemas, and invokes
real `search`/`search_book` routing plus `hybrid_search` with empty and populated
fake text results. Model entry points are guarded; embeddings, sparse vectors
and reranking are replaced by fakes. Querying an image collection or invoking
the optional figure search fails. It does not call server.main/Qdrant boot.
The connected knowledge-base tool inventory also offered no figure-search tool.
No exposure was found, so no serving-code change was necessary.

```sh
PYTHONDONTWRITEBYTECODE=1 /Users/GaryT/Documents/Work/tools/knowledge-base/.venv/bin/python -m pytest -q \
  tests/test_fp_figure_search_exclusion.py tests/test_fp_figures.py \
  tests/test_fp_figure_failures.py tests/test_fp_trial_runner.py \
  tests/test_fp_trial_tools.py -p no:cacheprovider
```

Result: **241 passed**, five existing PyMuPDF/SWIG deprecation warnings, 41.21 s.
There are 26 exclusion cases and 215 existing figure/trial cases. Tests cover
valid approval, altered approval with/without a recomputed digest, altered status
evidence/catalog counts, missing record, exposed MCP tool/default flag/image
query, explicit opt-in defaulting off, printed exclusion, and main's failed
verdict. A retained text-gate failure still makes main fail alongside a valid
exclusion. [Full focused output](P5Fx-focused-tests.txt).

`ruff check --no-cache` passes for both new modules and the new tests. The standalone
exclusion stage passes against both checkouts:
[probe output](P5Fx-exclusion-probe.txt).

The requested `bash scripts/fp/check-representation.sh` ran with its unchanged
wrapper and requested interpreter. [Shell output](P5Fx-check-representation.txt).
The initial text-live stage reported exactly:

```text
PENDING: text live gate: URLError: <urlopen error [Errno 1] Operation not permitted>
```

This needs the coordinator outside the sandbox. The run verified all 316
original asset hashes and all 5,414 original locators. I interrupted the exhaustive
`occurrences and blob hashes` stage after 370.98 seconds, exit 130, without a
terminal representation verdict. Its exact terminal message was
`KeyboardInterrupt`, at the `nearby` SQLite lookup in `figure_gate`. A subsequent
read-only `EXPLAIN QUERY PLAN` reports `SCAN nearby`; `PRAGMA index_list(nearby)`
returns no indexes. This is evidence of a full scan at that lookup, not a claim
that the occurrence stage passed or that its eventual result is known. That
stage remains required and needs a complete coordinator run; no performance
change or data/index mutation was made in this unit.

To obtain the other results without waiting behind that exhaustive stage, the
unchanged delivery, frozen-approval, CPU-proof and exclusion functions were run
separately with their real inputs: [other-stage output](P5Fx-other-stages.txt).

| Required stage | Result / exact message |
| --- | --- |
| Text live gate | `PENDING: text live gate: URLError: <urlopen error [Errno 1] Operation not permitted>` — needs connected coordinator run outside sandbox. |
| Original locators | `PASS: every new locator opens the original and contains exact unique chunk text (5414 mapped)`; 316 original hashes also pass. |
| Occurrences and blob hashes / figure index | Incomplete: interrupted with `KeyboardInterrupt` at `figure_gate`'s nearby lookup; no PASS or FAIL verdict. |
| Trial-subject page-linked reads | `PASS: page delivery/read route for every trial-subject figure page (464 pages, 642 occurrences)` in separate real-input run. |
| Permanent storage | `PENDING: generated database/blobs must be transferred and reverified in main data/fp` — coordinator transfer/reverification needed; writing main is outside this unit. |
| Frozen trial and Gary approval | `validate_frozen` completed with no error in separate real-input run. |
| M2-four CPU proof | `PASS: M2-four CPU image-embedding correctness proof` in separate real-input run. |
| Figure-search exclusion | Both default-exposure probes pass; `figure search: EXCLUDED, trial did not pass` in separate real-input run. |

None of these requirements has been softened or waived. After finalizing the
merge and arranging permanent storage, the coordinator must rerun the unchanged
shell command to completion outside the sandbox.

`wiki lint wiki` exited 0 but reported existing findings: `log.md` has 652 lines
(cap 400), and six existing pages are undated (`agent-benchmark.md`, `gotchas.md`,
`interface-bench.md`, `ops-runbook.md`, `v8/C3-report.md`, `v8-technical-shelf.md`).
No new page/link finding was reported. Historical wiki content was preserved;
unrelated cleanup was not folded into this unit. [Lint output](P5Fx-wiki-lint.txt).

The 43 files under the four trial directories and the four protected trial
implementation files (47 total paths) matched their starting SHA-256 values.
No model call, bppc write, push, main-checkout write, or real-branch commit was
made. The trial scorer and runner retain byte-identical behavior and content.
