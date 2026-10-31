# AB3 recovery and AB4 harness-owned scope metadata

Owner: Gary. Recorded 2026-10-21 in worktree `AB1`, branch `unit/fp-AB1`,
base `839deb2`. Changes are uncommitted. **No model call was made in AB3 or AB4.**
Executed lanes in tests are deterministic local Python fixtures. The real
author/checker commands below were run only with `--dry-run`. The main checkout
was used only for its read-only preserved catalog and local book text.

## Diagnosis of author-live2

Evidence: `data/fp/ab2/author-live2/label_review/author/run.json` and each
`calls/000N/{prompt.json,schema.json,stdout.txt,stderr.txt}`. Offline replay through
the exact pre-AB4 JSON Schema and original semantic/evidence checks gives:

| Call | Assigned lookup qids (suffixes) | Batch / repair | JSON Schema | Scope validation | Kept / dropped |
|---|---|---|---|---|---|
| 0001 | 001, 015, 002, 016, 003, 017 | batch 0, initial | Pass, six items | Fail: `scope required units changed/withheld` | Raw stdout retained; all six pairs rejected |
| 0002 | 001, 015, 002, 016, 003, 017 | batch 0, repair of 0001 | Pass, six items | Same failure | Raw stdout retained; all six pairs rejected |
| 0003 | 004, 018, 005, 019, 006, 020 | batch 1, initial | Pass, six items | Same failure | Raw stdout retained; all six pairs rejected |
| 0004 | 004, 018, 005, 019, 006, 020 | batch 1, repair of 0003 | No output | Timeout before validation | No pairs; reservation retained |

All **18 returned records**, covering **12 distinct qids**, narrow
`question.required_unit_ids` to one supporting unit. Each assigned scope requires
three or four units. Every individual record fails this check. For example,
0001/0002's `ab2-lookup-001` returns only
`hands-on-large-language-models-p59`; the assigned array is
`[hands-on-large-language-models-p59, hands-on-large-language-models-p87,
hands-on-large-language-models-p91]`. Call 0003's first question returns only
`build-reasoning-model-p38`, omitting `p65` and `p106`.

`subtype=success` and `is_error=false` establish CLI success, not acceptance by
the authoring contract. `Runner.call` correctly tried one fresh repair after each
semantic failure. The old repair supplied only a generic validation error;
0002 repeated the mistake. The saved 0004 error explicitly says it timed out
after approximately 900 seconds; empty stdout/stderr alone had been inconclusive.

The stop did **not** discard previously accepted pairs in this specific run:
there were none. The old code nevertheless kept accepted pairs only in memory
until the end of preparation, leaving a real crash-loss window now fixed.
**Zero old batches qualify for reuse.** Resume retains strict full-scope and
quote validation; it does not expand or rewrite invalid model output to make it pass.

| Call | Input, including cache creation/read | Output, including thinking | Charged tokens |
|---|---:|---:|---:|
| 0001 | 33,863 | 39,744 | 73,607 |
| 0002 | 33,881 | 27,992 | 61,873 |
| 0003 | 40,664 | 55,352 | 96,016 |
| 0004 | Unknown | Unknown | 121,925 reserved |
| Total | | | **353,421** |

The cap remains **4,000,000** for authoring plus checking. The available balance
before another call is **3,646,579**. Unknown timeout usage keeps its complete
reservation; no refund or cache discount is assumed. Prior run ledger SHA-256:
`fe966d595a19b0a38fb8c97afd93ff9a060f45500e60d2a7a4e098400503dc50`.

## Implemented behavior and decisions

- Accepted author batches and gap tasks are written immediately to an atomic,
  fsynced `progress.json`, `requirement-sets.json`, original items, and paired
  question/label JSONL files before any next call. The runner also durably records
  each valid response as `calls/NNNN/review.json`. File replacement and parent
  directory entries are fsynced. A valid response survives a reservation overrun;
  the run then stops without another call. Timeout calls have explicit `timeout`
  status, a short error, and retain their reservation.
- `--resume-from` reads the source run without changing it. It checks source
  bundle/slots, packet and stdout hashes, schemas, usage, and semantic/evidence
  validity. It reuses complete valid batches and tasks, records acceptance or
  rejection in `resume.json`, and writes inherited records in `resume-items.json`.
  Later resumes validate inherited records again and replay their own calls from
  stdout. Interrupted calls remain charged at their saved reservation.
- `batches.json` covers all 96 qids for subsequent independent checking.
  `pending-batches.json` contains only missing author qids, repacked under the new
  caps. Already fixed gap tasks are reused before additional gap questions.
- The default question ceiling is **3**, with **60,000 UTF-8 source-packet bytes**
  and a **20,000 expected output-token** cap. The observed maximum is
  `55,352 / 6 = 9,225.33` output tokens per question. A rounded **10,000 per
  question** allowance makes the effective default **2 questions per call**.
  Splitting questions never truncates their full assigned source scope; an
  oversized single-slot scope fails explicitly. Byte caps cover source packets;
  generated task content also remains subject to the runner's full-prompt cap.
- Timeout defaults to **1,800 s**. The per-call reservation is the larger of
  **120,000 total tokens** and
  `ceil(prompt_UTF8_bytes / 2) + 12,000 + 64,000`. The output component covers the
  observed approximately 60,000-token output, including thinking. A reservation
  is headroom for one call, not a prediction or provider-enforced output limit.
- `--max-tokens` is cumulative. An author resume carries all prior charges;
  the checker automatically starts with the completed author's cumulative ledger.
  Use **4,000,000**, not the remaining balance, as the cap in both commands.
- AB4 replaces the AB3 copy-the-full-array prompt workaround. Question authors
  now return only `question.qid` and `wording`, plus the authored label state,
  atomic claims, alternatives, limitations, and evidence. Evidence selectors are
  `unit_id`, `passage_id` (needed for continuations), Unicode offsets and exact
  quote. The harness fills question class/scope/full ordered units/sources/
  revisions/requirement-set/origin/group, label qid/group/scope/processing basis,
  and evidence source/revision/locator/hash from the trusted slot, scope ledger
  and preserved original. `expected_state` remains authored and validated
  against the slot, including the existing gap-review exceptions.
- The author prompt states in one line: “Supporting evidence may come from any
  of the listed units; the harness records the full assigned scope.” The strict
  author/reconcile schemas reject even correct model-supplied harness fields;
  the complete `item.json` contract remains in force after materialization.
  Question labels, claims, chosen unit/passage pairs, offsets and quotes are
  never repaired or weakened by materialization. Bounded no-support still
  requires every passage, including continuations; gap tasks must precede
  question writing. Task-definition and independent-checker contracts stay
  unchanged.
- `materialization.json` records each accepted question's filled field paths and
  values and SHA-256 bindings to its slot, scope and full item. Raw stdout and
  `review.json` retain the authored-only response. The audit is checkpointed
  before another call, carried through resume and checking, and extended for
  reconciliation. Freeze drafts describe the split contract and bind the audit
  file. Reconciliation uses the same authored-only schema and materialization
  gate before a fresh Astra recheck.
- Legacy replay recognizes only the exact pre-AB4 author schema reconstructed
  from the complete-item contract, with every old semantic/evidence gate still
  applied to the old records unchanged. This retains the three measured usage
  samples and all prior charges while rejecting all 18 narrowed old records;
  it does not normalize those rejected responses into accepted items.

Key Decisions: crash/restart recovery is proved by
`test_valid_batch_is_durable_before_later_stop` (budget, timeout, interrupt),
including two consecutive resume exercises. `test_resume_replans_only_missing_qids_and_never_writes_source`
checks source bytes remain identical and verifies the cumulative token ledger.
`test_resume_charges_prevent_call_when_remaining_budget_cannot_reserve` and
`test_checker_budget_includes_authoring_charges` prove cap reachability in token
units. Size checks measure actual UTF-8 packet bytes and predicted output tokens,
including tests where each cap forces splitting.

KB cite: a whole local markdown-corpus `rg` search for `fsync|atomic rename`
located *Designing Data-Intensive Applications*, chapter 7, “Replication and
Durability,” and *Database Internals*, “PostgreSQL Versus fsync().” The former
supports waiting for durable writes before treating a result as committed and
documents limits of disk guarantees. The KB connector was unavailable under
the current approval policy; this fallback performed no embedding/model call.
This unit proves process-stop recovery, not arbitrary disk/power-failure recovery.

AB4 Key Decisions: fixed metadata has one authority, the assigned slot/ledger;
model-selected spans still face exact reopening and full-scope validation.
`test_one_unit_witness_keeps_full_scope_and_records_every_fill` proves a single
supporting unit can yield the complete four-unit scope without changing authored
content. Injection, state, quote, offset, unit/passage, duplicate-qid, task-order
and continuation/no-support tests prove the failure gates remain reachable.
`test_legacy_replay_is_strict_and_keeps_measurements_without_rewriting` proves
both valid and narrowed legacy replay, with source-byte preservation. Grounded:
a whole local markdown-corpus `rg` search for `derived fields|redundant data|single
source of truth` found *Building Medallion Architectures*, “Database Normalization
Versus Denormalization” (local lines 92–99): repeated data can introduce integrity
inconsistencies. Applied by deriving metadata once and validating completed
records; no retrieval/model call was needed.

## AB4 dry plan and measured estimate

Generated artifacts are in `data/fp/ab4/dry-author-verified/` and
`data/fp/ab4/dry-check-verified/` (ignored derived data). The author directory contains
`call-plan.json`, `resume.json`, packets, and `preparation.json`; the checker
contains packets and `review-summary.json`. Both reports say `model_calls: 0`.
All 60 planned Fable calls contain two slots. Maximum source-packet size is
**52,018 bytes**, maximum complete dry prompt **55,713 bytes**; predicted output
is at most **20,000 tokens**. The 12 task calls define 14 requirement sets.
No labels/tasks were invented for the dry plan; JSONL files remain empty.

The saved calls contain **six** questions each, despite the previous configured
eight-question ceiling. Scale measured usage by six, not eight:

```text
mean input per question = (33,863 + 33,881 + 40,664) / 18 = 6,022.67
mean output per question = (39,744 + 27,992 + 55,352) / 18 = 6,838.22
high output per question = max(39,744/6, 27,992/6, 55,352/6) = 9,225.33
per-call estimate = ceil(slot_count * (mean input + mean/high output))
```

| Stage | Initial calls | Mean-output estimate | High-output estimate |
|---|---:|---:|---:|
| Fable author, 96 questions | 48 | 1,234,656 | 1,463,808 |
| Fable gap tasks, 24 slot deliveries | 12 | 308,664 | 365,952 |
| Astra initial checks, 96 questions | 48 | 1,234,656 | 1,463,808 |
| New calls total | **108** | **2,777,976** | **3,293,568** |
| Including already charged | | **3,131,397** | **3,646,989** |
| Balance against 4,000,000 | | **868,603** | **353,011** |

AB4 keeps these conservative pre-AB4 usage rates unchanged: no model was called
under the smaller schema, so there is no measured reduction in output or thinking
tokens. The removed fixed-field repair is no longer part of the author contract.
For comparison, one extra author repair per batch at the same measured proxy
would add 48 calls and 1,234,656–1,463,808 tokens, taking the cumulative estimate
to **4,366,053–5,110,797**, above Gary's cap. This is a repair scenario, not a
forecast that every batch would have failed. The AB4 base estimate remains
**3,131,397–3,646,989 including the 353,421 already charged**.

These are linear planning estimates, not upper bounds. Tasks and Astra checks
use the author rate as an explicit proxy; there is no measured task/check rate.
Fixed per-call overhead may scale differently when splitting batches. Real gap
prompts add generated requirements and real checker prompts add labels.
Neither column includes format repairs, disputes, reconciliation or rechecks.
The reservation gate, including prior charges, enforces the spending stop.

## Exact commands executed

Run from `/Users/GaryT/Documents/Work/tools/knowledge-base-wt/AB1`.
Output directories must be new; use a new suffix to repeat.

```sh
python3 scripts/fp/ab_questions.py \
  --curation research/FP/answer-benefit/curation/source-curator.json \
  --database /Users/GaryT/Documents/Work/tools/knowledge-base/data/fp/catalog.sqlite \
  --cli-versions research/FP/answer-benefit/ab2/cli-versions.json \
  --resume-from data/fp/ab2/author-live2 \
  --output data/fp/ab4/dry-author-verified \
  --max-tokens 4000000 --batch-questions 3 --batch-bytes 60000 \
  --batch-output-tokens 20000 --call-token-reserve 120000 --timeout 1800 \
  --dry-run > /tmp/fp-AB4-dry-author-verified-report.json

python3 scripts/fp/ab_label_check.py \
  --authoring data/fp/ab4/dry-author-verified \
  --database /Users/GaryT/Documents/Work/tools/knowledge-base/data/fp/catalog.sqlite \
  --output data/fp/ab4/dry-check-verified \
  --max-tokens 4000000 --call-token-reserve 120000 --timeout 1800 \
  --dry-run > /tmp/fp-AB4-dry-check-verified-report.json

python3 -m pytest -q tests/test_fp_ab4.py tests/test_fp_ab_recovery.py tests/test_fp_ab.py tests/test_fp_catalog.py tests/test_fp_baseline.py
python3 research/FP/answer-benefit/validate_manifest.py --self-test
ruff check scripts/fp/ab_common.py scripts/fp/ab_questions.py scripts/fp/ab_recovery.py scripts/fp/ab_label_check.py tests/test_fp_ab.py tests/test_fp_ab_recovery.py tests/test_fp_ab4.py tests/fixtures/ab2/fake_lane.py
git diff --check
```

## Exact later execution commands — not executed in AB3 or AB4

These use a fresh output and the same read-only recovery source. The checker
requires all 96 authored pairs and automatically includes authoring charges.
If authoring stops again, use its output as the next `--resume-from` source and
another fresh output directory; its inherited charges already include live2.

```sh
python3 scripts/fp/ab_questions.py \
  --curation research/FP/answer-benefit/curation/source-curator.json \
  --database /Users/GaryT/Documents/Work/tools/knowledge-base/data/fp/catalog.sqlite \
  --cli-versions research/FP/answer-benefit/ab2/cli-versions.json \
  --resume-from data/fp/ab2/author-live2 \
  --output data/fp/ab4/author-live4 \
  --max-tokens 4000000 --batch-questions 3 --batch-bytes 60000 \
  --batch-output-tokens 20000 --call-token-reserve 120000 --timeout 1800 \
  --execute

python3 scripts/fp/ab_label_check.py \
  --authoring data/fp/ab4/author-live4 \
  --database /Users/GaryT/Documents/Work/tools/knowledge-base/data/fp/catalog.sqlite \
  --output data/fp/ab4/check-live4 \
  --max-tokens 4000000 --call-token-reserve 120000 --timeout 1800 \
  --execute
```

## Verification

The unchanged AB2 baseline passed **29 tests**. New recovery tests were observed
failing before implementation (missing persistence, resume and cap behavior).
The final suite passes **144 tests**: 29 existing author/checker tests, 11 AB3
recovery tests, 33 AB4 contract tests, and 71 catalog/baseline tests. The manifest self-test passes
**66 offline synthetic checks**; Ruff and `git diff --check` pass. Direct
assertions on the real dry artifacts confirm zero calls, the 48/12/48 plan,
all byte/question/output caps, the 3,646,579-token remaining balance, rejection
of all old batches, empty JSONL files, and the unchanged source ledger hash.
The author/checker integration test verifies the recorded metadata and freeze
audit hash, and a reconciliation adds its own materialization record. Independent
model review was omitted to honor Gary's explicit no-model-call constraint; local diff
inspection, deterministic tests and static checks were used.
