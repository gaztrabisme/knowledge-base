# P5Fs — one-shot final answer JSON repair

Owner: P5F coordinator. Date: 2026-10-31. Status: implemented; offline acceptance passed.

The task authorizes one schema-constrained restatement after an invalid final
reply without tool calls. Both arms must retain the same 64-request ceiling and
60-second question clock. No model or bppc calls, commits, merges or pushes are
authorized. The two protected prior-trial directories are excluded from reads
and writes. Existing uncommitted runner, scorer, tests and P5Fd/P5Fr notes are
the baseline to preserve.

## Key decisions and initial findings

- Grounded in the supplied P5Fs contract and the local runner, fake endpoint
  tests and scorer; no bppc query or external research is needed for this local
  protocol change.
- Keep repair inside the existing request loop and deadline, using the same
  audit logging, rather than adding a separate request budget or clock.
- Use the required strict answer schema with no additional object keys. The
  local shape checks also require exactly `text` and `citations`, retain the
  nonempty text check and retain the existing citation field/type checks.
- The scorer hashes `model-calls.jsonl` as an audit artifact and validates
  citations from the evidence/tool trace. Verify acceptance with a generated
  fake run containing repair calls before deciding whether it needs changes.
- Independent model review is deferred because the user forbids model calls.
  Direct diff review and fake endpoint regression checks will be recorded here.

## Verification

The unchanged suite passed **88 tests** in 11.06 seconds. A test-first fake
endpoint reproduction then returned `error` for `Visible fact. [1]` even though
a valid JSON reply was queued; the new regression expected `complete` and
failed before implementation. No live service was involved.

The runner now appends the failed assistant reply and a fixed restatement user
message, preserving the evidence history. Its next loop iteration sends only
`model`, `messages` and `response_format`: `type: json_schema`, a named schema,
and `strict: true`. It sends no tools or generation parameters. A second invalid
reply ends as `error`; unexpected repair tool calls also end as `error` without
dispatch. A valid first reply still completes directly, including a closing JSON
object after prose accepted by the existing `final_answer_json` parser.

Regression checks exercise both arms and prove:

- Prose with bracketed citations, fenced JSON and invalid answer shapes can be
  restated successfully, with the repaired text/citations preserved.
- Repair payloads carry the exact required schema and fixed prompt, preserve
  history, omit tools/generation parameters and produce normal started/finished
  model-call audit records.
- Invalid repair prose or citation shape produces `error` after exactly two
  requests, with no third request or tool invocation.
- A repair can consume request 64; an invalid first final reply at request 64
  cannot start request 65 and ends `model_call_budget_exhausted`.
- Time spent before repair reduces its HTTP timeout; a slow repair expires
  inside the original question deadline and has a timeout audit record.
- The full fake 48-answer run contains 48 repairs, retains tool evidence in
  every repair history and has contiguous model-call sequences. The real scorer
  accepts these audit artifacts in both SQLite and Qdrant index modes, with
  `control: 0`, `treatment: 24`, and zero invalid locators. Existing negative
  checks still reject unsuccessful calls carrying evidence or successful
  unregistered/control-only forbidden tool use; the deliberately corrupted
  citation still yields one invalid locator and 23 treatment answers correct.

Acceptance command:

```sh
/Users/GaryT/Documents/Work/tools/knowledge-base/.venv/bin/python -m pytest -q tests/test_fp_trial_runner.py
```

Result: **120 passed, 5 warnings in 11.47s**. The five warnings are the same
PyMuPDF/SWIG deprecation warnings observed in the baseline. The focused repair
and existing infrastructure-error selection also passed: 37 tests. The scoped
`git diff --check` passed.

## Handoff and boundaries

`score_figure_trial.py` needs no P5Fs change; its existing uncommitted edits are
preserved. The existing refusal recovery, rehearsal path, booking behavior and
`final_answer_json` remain in place. The dated P5Fs paragraph is added under the
2026-10-31 section in [P5Fd-run.md](P5Fd-run.md); earlier notes are retained.

No live rehearsal, endpoint probe, model call or bppc call was made. Neither
protected prior-trial directory was read or changed. No commit, merge or push
was made; all changes remain uncommitted. Independent model review remains
deferred under the task's explicit prohibition; direct diff review and fake
endpoint tests supply the verification reported here. Live server behavior is
unverified in this unit.
