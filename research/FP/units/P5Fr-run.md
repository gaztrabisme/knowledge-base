# P5Fr refused-tool recovery and rehearsal

Owner: P5F coordinator. Date: 2026-10-31. Status: implemented; offline acceptance passed.

## Scope and authorization

Preserve the intentional `booked_with` acceptance of Huy in the runner and scorer.
No model call, bppc call, commit, merge or push is authorized in this unit. Do not
read or change `P5F/trial-p5fd-1` or `P5F/trial-p5fd-2`; they remain evidence.
The coordinator approves the runner behavior change on Huy's delegation dated
2026-10-31. The next trial must use the new directory `P5F/trial-p5fd-3`.

## Key decisions

- Grounding: the supplied failure report, local runner, scorer, tests and frozen
  protocol are the contract. KB cite: null; no embedding/model-backed KB query
  under this unit's no-model-call constraint.
- Correctable refusals must happen before dispatch, produce one fixed tool reply
  and one final call record, and leave earlier evidence/citations available.
  Backend/infrastructure failures remain fatal rather than being mislabeled as
  correctable argument errors. Both arms share the same loop.
- Budgets stay cumulative: 10 text hits, 10 image hits, 10 page reads, 12 figure
  reads, 60 wall seconds, 64 model requests. A refusal does not reset a budget or
  silently retry a call. Time and request ceilings still stop the question.
- Rehearsal uses one explicitly named arm and a non-trial, empty output directory,
  rejects trial question text before setup, and uses the real answer loop and
  watchdog. It creates no trial attempt, blind key or trial output artifacts.
- Independent model review is deferred because the user forbids model calls.
  Offline regression tests and a direct diff review will supply verification.

## Verification

The unchanged runner reproduced the failure using only in-memory fake chat:

```sh
PYTHONDONTWRITEBYTECODE=1 /Users/GaryT/Documents/Work/tools/knowledge-base/.venv/bin/python \
  -m pytest -q tests/test_fp_trial_runner.py -k default_text_search_spends_budget
```

Before implementation: **2 failed, 59 deselected**. Both arms returned
`budget_exhausted` after the first default search supplied ten hits, without
consuming the fake model's final answer. The new regression expects `complete`,
the final text and unchanged citations, and exactly one actual search dispatch.

Final required verification:

```sh
PYTHONDONTWRITEBYTECODE=1 /Users/GaryT/Documents/Work/tools/knowledge-base/.venv/bin/python \
  -m pytest -q tests/test_fp_trial_runner.py
```

**87 passed, 5 upstream PyMuPDF/SWIG deprecation warnings, 11.08 seconds.** The
interpreter above is the requested main-checkout interpreter; model/reviewer
services and query encoding remain fake. No real model or bppc call occurred.

The suite proves:

- Both arms can spend all ten default text hits, receive a refused search as a
  tool reply, and then return `complete` with their citations retained. Earlier
  search evidence remains in the messages supplied to the fake model.
- Every available cumulative tool budget still holds, including repeated reads.
  Search limits clamp to remaining hits (6 + 4), then refuse without dispatch or
  evidence. Refusals do not charge budgets, retry calls, reset the question clock
  or bypass the unchanged 64-request ceiling.
- Unknown/unavailable tools, malformed JSON/non-object/missing/extra/type-invalid
  arguments, invalid search limits, blank queries and unexposed pages/figures
  return fixed reasons, with one final call record and exception name. A later
  search can expose a previously refused page and permit a corrected read. A
  batch can contain a refusal followed by a successful call.
- HTTP failures, backend integrity `ValueError`, oversized backend results,
  invalid final JSON and endpoint/tool timeouts remain fatal with their existing
  statuses. The parent watchdog still kills an uninterruptible tool and closes
  its call record.
- Rehearsal accepts either explicitly named arm, runs exactly one practice
  question through the real loop, and prints/saves status, per-tool attempt
  counts, final text and citations. A separate test uses the production branch
  and an actual spawned `TrialWorker` with fake tools/client, then verifies its
  shutdown and isolated output path.
- Rehearsal rejects trial question text (also wrapped, case/spacing and Unicode
  variants), absent/blank/unsafe arguments, trial-prefixed or artifact-marked
  directories (including an interrupted trial with only its blind key), nested
  paths, symlink aliases and nonempty destinations before
  tool/model setup. It creates no trial attempt, blind key or anonymous answer
  file and does not change the caller's output path.
- The real scorer accepts 48 complete answers after refusals for both SQLite
  and Qdrant fixture modes. Those answers include 48 budget refusals plus
  unknown-tool and unexposed-page refusals; control also refuses figure search.
  The existing fake 192-review invocation fixture still passes the frozen score
  rule. The scorer rejects promoted successful unknown/control-only calls,
  unsuccessful calls carrying image evidence, and invalid citations.

`git diff --check` passed for the changed tracked files. The actual CLI `--help`
lists the rehearsal flags without making a call. Direct code/diff review checked
that recovery catches only pre-dispatch validation/budget refusals, not backend
failures; all tool schemas and budget constants retain their arm-specific limits.
The path review added the blind-key marker so a rehearsal cannot write inside an
arbitrarily named trial interrupted before its run manifest was written.
Independent model review remains deferred under the explicit no-model-call rule.

## Handoff

Changed files: `scripts/fp/run_figure_trial.py`, `scripts/fp/score_figure_trial.py`,
`tests/test_fp_trial_runner.py`, [P5Fd-run.md](P5Fd-run.md), and this record. The
existing Huy booking edits remain present in both scripts. All changes remain
uncommitted on `unit/fp-P5F`; no commit, merge or push was made.

The dated P5Fd runbook section records the protocol behavior change, the
coordinator's approval on Huy's 2026-10-31 delegation, rehearsal usage and the
fresh next-attempt directory `P5F/trial-p5fd-3`. Missing historical outcome counts
are explicitly unreported, pending coordinator input; no counts were invented
and neither protected evidence directory was read or changed.

No live rehearsal, new trial directory, endpoint probe or trial attempt was run.
The coordinator's next step is the documented unrelated-question rehearsal,
followed by a separately authorized new trial attempt in `trial-p5fd-3`.
