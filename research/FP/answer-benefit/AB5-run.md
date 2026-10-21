# AB5: quote positions, reservation overruns and offline resume

Owner: Gary. Date: 2026-10-21. Workspace: `knowledge-base-wt/AB1`, branch
`unit/fp-AB1`, base `8e24009`. Changes remain uncommitted. **No model call is
permitted or made in this unit.** Live AB4 and AB2 directories are read-only.

## Findings and decisions

- The saved AB4 ledger contains 49 calls, 14 `invalid-output` author calls,
  66 retained items, and **2,062,116 cumulative tokens charged**, including
  353,421 from AB2. Available against 4,000,000: **1,937,884 tokens**.
- The exact 14 rejected ordinals are 0010, 0015, 0018, 0020, 0021, 0024,
  0025, 0026, 0030, 0031, **0033**, 0042, 0043, 0044. The prompt's enumerated
  list omits 0033; the ledger is authoritative.
- Calls 0033 and 0043 supplied negated bounded-absence claims with empty
  whole-passage evidence references. Their `no_support` labels enumerate every
  scope passage. The prompt permits those absence references, whereas the
  universal atomic-claim gate requires a nonempty quote: **harness mismatch**,
  rather than omitted reference arrays. Fix only that bounded absence case;
  positive answer claims retain the nonempty-witness requirement. The independent
  checker must use the same distinction.
- Preserve model offsets as hints to avoid a schema migration for saved calls.
  Derive exact source positions, preferring literal matches before whitespace
  collapse, then nearest original start (earlier occurrence breaks a tie).
  Do not change selected passage identity, case, punctuation or substantive text.
  Raw outputs remain intact; accepted corrections are audited.
- Recovery must validate individual items, preserve already accepted versions
  over newly recovered duplicates, and salvage valid siblings from rejected
  batches. Schema, packet/hash, source, state and full-scope gates remain.
- Reservations use role-specific floors. The cumulative ledger counts all input,
  including cached input, and output, including thinking. A valid reservation
  overrun is retained; cumulative charge alone determines a post-call cap stop.

KB grounding: a whole local Markdown-corpus `rg` search for `single source of
truth|whitespace|character offset|source offsets|data provenance` found
*Deciphering Data Architectures*, “What Is a Relational Data Warehouse?”
(local lines 575–577), supporting deriving consistent values from one source.
The exact quote-matching policy is Gary's requested rule, not a semantic repair.
No embedding, retrieval-model, local LLM or review-model call was used.

Crash/restart invariant: replay saved raw output and charge it once; preserve
source bytes and prefer previously accepted records. This is proved by
`test_resume_revalidates_invalid_outputs_salvages_siblings_and_preserves_accepted_versions`,
`test_valid_batch_is_durable_before_later_stop` and
`test_repeated_resume_retains_author_measurements_after_a_task_only_run`.
The budget invariant, in token units including all prior charges, is proved by
`test_overrun_keeps_valid_output_and_only_cumulative_cap_stops` and
`test_checker_budget_includes_authoring_charges`.

## Quote materialization and recovery

`ab_common.py` derives Unicode character offsets within the selected preserved
passage. Literal matching takes precedence over whitespace-only matching. The
latter collapses each whitespace run to one space on both sides, maps every
normalized character back to its original start/end, and restores the exact
source substring. It does not strip punctuation, change case, dehyphenate, or
search outside the selected passage. Empty absence refs still face the original
exact reopening gate. Offset fields remain in the schema as hints: retaining
the schema makes exact saved-schema replay straightforward.

`materialization.json` records `/label/.../evidence/.../` paths, model and harness
`{char_start, char_end, quote}`, and `exact-substring` or `whitespace-only` rules,
along with the existing filled fields and slot/scope/item hashes. Task/check
corrections use the same file's `reviews` array with response hashes and paths.
`stdout.txt` and raw `review.json` remain unchanged. Reconciliation uses the same
author materializer. The freeze draft states the quote rule in one line.

Recovery re-validates all 49 saved calls, including every `invalid-output` call,
against the preserved bundle, assigned slots, exact saved schema, packet and
stdout hashes, and charged usage ledger. Individual valid siblings survive a
rejected batch. Previously accepted versions win over newly recoverable duplicate
versions; all **66 original question/label pairs remain identical**. No prior
tokens are refunded or charged a second time. The resume ledger is bound to
source `run.json` SHA-256
`9a8e46f0b0b1cf2ac066fdbef72b2d9ad69b7b52b6de088ed1c435c1bee7343c`.

| Class | Already retained | Newly recovered distinct qids | Retained after replay | Still missing |
|---|---:|---:|---:|---:|
| lookup | 24 | 0 | 24 | 0 |
| relational | 18 | 6 | 24 | 0 |
| coverage | 22 | 2 | 24 | 0 |
| gap_review | 2 | 0 | 2 | 22 |
| Total | **66** | **8** | **74** | **22** |

The 8 additions are relational 005/019 (0020), 008/022 (0024), 013/014
(0030), and coverage 010/024 (0042). Replayed calls 0033 and 0043 pass after
the absence-claim mismatch fix, but do not add distinct qids because valid
versions of those qids are already retained. Of the 14 rejected calls,
**13 now validate completely**. Call 0031 has one valid sibling and still rejects
`ab2-relational-013` for the fabricated quote beginning “The typical compute
metrics, like receiver operating characteristic”; the same qid has a valid
version in 0030. No fabricated quote is accepted or substituted.

Selected canonical items contain **12 corrections**: 10 exact-substring offset
corrections and 2 whitespace-only corrections. `resume.json` also records all
28 corrections across valid replayed candidate items (21 exact, 7 whitespace),
including candidates superseded by retained versions. Both source task sets
from **0047 and 0049** are valid and reused. There are **12** requirement sets
still to define, rather than 14.

The witness diagnosis is specific: 0033's `ab2-coverage-016` has four empty
absence refs and a negated claim about missing ROUGE results. 0043's
`ab2-coverage-024` has an empty p135 claim ref and all six scope passages in
label evidence, including continuations. Both use permitted whole-passage
absence refs. The harness now permits those refs only when the label is
`no_support` and the claim is negated. It still requires an evidence array,
valid passage identity, exact reopening and complete label-scope coverage.
The checker applies the same exception; substantive adequacy remains subject
to its independent review. Positive answer claims still need nonempty witnesses.

## Reservations and the cumulative cap

| Role | Reservation floor | Measurement and choice |
|---|---:|---|
| author / reconcile | **120,000** | Requested floor. AB4 author maximum is actually 64,183 (0028); 67,715 belongs to task call 0047. Both fit. |
| tasks | **200,000** | AB4 task maximum 124,597 (0049); rounded up for task variability. |
| check / recheck | **3,000,000** | Maximum saved AB1/graph Astra total 2,694,447, rounded up. Sources below. |

Actual reservation is the maximum of the role floor, `--call-token-reserve`
(common floor), and `ceil(full_prompt_UTF8_bytes / 2) + 12,000 + 64,000`.
Before-call `charged + reservation > max_tokens` still gives `budget-stop`.
After a call, the reservation is reconciled to actual usage; a positive
`reservation_overrun_tokens` and `reservation_overrun=true` record an overrun.
Valid output stays `returned`, is saved and checkpointed, and the run continues
while under the cumulative cap. If cumulative actual charge exceeds the cap,
state becomes `token-cap-exceeded`; valid output still survives, and no later
call or repair starts. Unknown usage retains its reservation and stops as before.

`ab_label_check.py` already read the author's **cumulative** `tokens_charged`
as its prior. It therefore already includes AB2 and every resumed author run.
No accounting fix was needed; the stronger fake-lane regression verifies the
4,000,000 cap and prevents a caller-supplied zero prior from resetting it.
Dry checking reads the same prior from `preparation.json` when there is no
executed author ledger. It explicitly notes that pending author charges are
still to be added. **Use 4,000,000 as the cap in both commands, never the balance.**

The Astra observations are saved with source hashes and event line numbers in
[astra-usage-observations.json](ab2/astra-usage-observations.json):

| Saved measurement | Input (cached included) | Output (thinking included) | Charged total |
|---|---:|---:|---:|
| AB1 `curation/source-check-raw.txt:69` | 1,908,932 | 21,026 | 1,929,958 |
| AB1 `curation/source-check-round1-raw.txt:53` | 1,353,475 | 13,866 | 1,367,341 |
| P5F `research/FP/units/P5F/astra-label-raw.txt:43` | 2,678,428 | 16,019 | 2,694,447 |
| P5F `research/FP/units/P5F/astra-label-raw-round1.txt:32` | 601,754 | 6,226 | 607,980 |

P5F sources were read only from the sibling `knowledge-base-wt/P5F` worktree;
only usage events were used. Codex `cached_input_tokens` is a subset of input,
and `reasoning_output_tokens` is a subset of output: neither is added twice or
subtracted. These were tool-using, multi-turn reviews. They are conservative
proxies for a future tool-free label call, **not measurements of that new lane**.
Using only uncached input to make the budget fit would contradict the ledger.

## Real-data dry plan and estimates

The author dry run reopens all **48 units / 52 parents / 14 books** from the
read-only preserved catalog. It retains the 74 validated real pairs and two task
sets. Pending-only packets schedule **11 author calls** (two questions each)
and **10 task calls** (12 distinct requirement sets). There are no relational
or coverage calls left. The checker plans **48 initial calls** over all 96 slots.
Missing records/tasks remain dependency markers, and execute mode still refuses
partial inputs. No partial dependency closure or checked labels are fabricated.

Estimation method in `ab_recovery.measured_estimate`:

- AB4's **47** schema-valid author responses, including invalid evidence and
  repair responses, delivered **94** question records and consumed
  **1,516,383** tokens: 903,986 input including cache + 612,397 output including
  thinking. Mean = **16,131.734 tokens/question**; maximum = **32,091.5/question**.
- The **two** task responses consumed **192,312** tokens for two requirement
  sets (45,552 input + 146,760 output). Mean = **96,156/set**, maximum =
  **124,597/set**. Scale by distinct sets, not repeated gap question slots.
- For each pending packet, multiply its question/set count by its role's mean
  or maximum observed total and round up. For checking, use the four Astra
  review observations above per **call**: mean **1,649,931.5**, max **2,694,447**.
  No author-token proxy is substituted for measured Astra usage.
- These are planning scenarios, without repair, dispute, reconciliation or
  recheck allowances. Unknown future requirement/label sizes can change prompt
  and thinking costs. Maxima are observed scenarios, not upper bounds.

| Pending stage | Initial calls | Mean scenario tokens | Max-observed scenario tokens |
|---|---:|---:|---:|
| Author 22 gap questions | 11 | 354,904 | 706,013 |
| Define 12 task sets | 10 | 1,153,872 | 1,495,164 |
| Remaining authoring total | **21** | **1,508,776** | **2,201,177** |
| Balance from **1,937,884** after authoring | | **429,108** | **−263,293** |
| Initial label checks, conservative Astra proxy | **48** | **79,196,736** | **129,333,456** |
| All pending stages | **69** | **80,705,512** | **131,534,633** |
| Cumulative including **2,062,116** prior | | **82,767,628** | **133,596,749** |

**The complete author/check plan does not fit the remaining budget.** Authoring
alone fits its mean scenario and exceeds the balance in the max-observed
scenario. A 3,000,000-token check reservation cannot pass even before further
authoring: 2,062,116 + 3,000,000 > 4,000,000. Consequently the configured checker
will make **zero calls** at this remaining balance. No budget increase, cache
discount, reservation reduction or unmeasured claim of tool-free savings was
applied. Establishing a smaller defensible checker reservation would require
new comparable usage evidence in a later authorized unit.

The generic estimate report retains its historical field name
`high_output_estimated_tokens`; in AB5 this field means the **max-observed total**
scenario described above, rather than max output plus mean input.

## Verification and commands

Real CLI artifacts: `data/fp/ab5/dry-author-verified/`,
`data/fp/ab5/dry-check-verified/`, and `data/fp/ab5/verification.json`.
The earlier library-entry-point pass is also retained at `dry-author/` and
`dry-check/`. The entire real author/check dry run ran with
`subprocess.run` patched to raise `AssertionError`, proving zero subprocess/model
calls. Both reports say `model_calls: 0`. SHA-256 snapshots prove all **340 files**
across `author-live4` and `author-live2` are unchanged. Assertions compare all
66 originally accepted pairs with their resumed versions. No main-checkout write
was made. Model-backed independent review is omitted under Gary's no-model-call
instruction; local code review, deterministic fake lanes and static checks apply.

**165 pytest tests pass** (22 new AB5 cases plus 143 prior cases; the old test
that rejected an incorrect offset is replaced by positive correction tests).
The manifest validator passes **66 offline synthetic checks**. Ruff and
`git diff --check` pass. Fake lanes cover exact, nearest, Unicode/tie/overlap and
whitespace span correction; non-matching quotes and forged identities; both
absence and positive-claim gates; continuing below the cap and stopping above
it while retaining valid output; rejected-output replay with no subprocess;
accepted-version precedence, sibling salvage, partial-input execution refusal,
and repeated resume after a task-only run.

Both CLI entry points were executed with `runpy.run_path(..., run_name='__main__')`
under the subprocess guard, using the exact argv below. CLI stdout receipts:
`/tmp/fp-AB5-cli-0-report.json` and `/tmp/fp-AB5-cli-1-report.json`.
`verification.json` records those argv and report hashes. A final guarded replay
matches the saved CLI `resume.json` exactly; source hashes and every freeze
artifact binding pass. Neither live output directory exists.

From `/Users/GaryT/Documents/Work/tools/knowledge-base-wt/AB1`, these reproduce
the dry plan. Output directories must be new; choose a new suffix to repeat:

```sh
python3 scripts/fp/ab_questions.py \
  --curation research/FP/answer-benefit/curation/source-curator.json \
  --database /Users/GaryT/Documents/Work/tools/knowledge-base/data/fp/catalog.sqlite \
  --cli-versions research/FP/answer-benefit/ab2/cli-versions.json \
  --resume-from data/fp/ab4/author-live4 \
  --output data/fp/ab5/dry-author-verified \
  --max-tokens 4000000 --batch-questions 3 --batch-bytes 60000 \
  --batch-output-tokens 20000 --author-token-reserve 120000 \
  --task-token-reserve 200000 --check-token-reserve 3000000 \
  --call-token-reserve 120000 --timeout 1800 --dry-run

python3 scripts/fp/ab_label_check.py \
  --authoring data/fp/ab5/dry-author-verified \
  --database /Users/GaryT/Documents/Work/tools/knowledge-base/data/fp/catalog.sqlite \
  --output data/fp/ab5/dry-check-verified \
  --max-tokens 4000000 --author-token-reserve 120000 \
  --task-token-reserve 200000 --check-token-reserve 3000000 \
  --call-token-reserve 120000 --timeout 1800 --dry-run

python3 -m pytest -q tests/test_fp_ab5.py tests/test_fp_ab_recovery.py tests/test_fp_ab4.py tests/test_fp_ab.py tests/test_fp_catalog.py tests/test_fp_baseline.py
python3 research/FP/answer-benefit/validate_manifest.py --self-test
ruff check scripts/fp/ab_common.py scripts/fp/ab_questions.py scripts/fp/ab_recovery.py scripts/fp/ab_label_check.py tests/test_fp_ab.py tests/test_fp_ab_recovery.py tests/test_fp_ab4.py tests/test_fp_ab5.py tests/fixtures/ab2/fake_lane.py
git diff --check
```

### Exact live commands — NOT executed in AB5

AB6 update (2026-10-21): fresh live output paths below use the corrected Codex
checker schema. Do not execute saved AB5 check argv: it points at the immutable
invalid schema. Re-run preparation with current assets. Flags and budget limits
are unchanged. See [AB6-run.md](AB6-run.md). No live command was run in AB6.

The first resumes AB4 with **2,062,116 prior tokens** automatically. It attempts
only pending gap questions/tasks. It can stop before 96 if the cumulative
reservation gate is reached. The second requires all 96 and will then stop
before a model call under the measured 3,000,000 checker reserve and unchanged
4,000,000 cap. These commands document the actual configured behavior, not a
claim that the full study can finish within this balance.

```sh
python3 scripts/fp/ab_questions.py \
  --curation research/FP/answer-benefit/curation/source-curator.json \
  --database /Users/GaryT/Documents/Work/tools/knowledge-base/data/fp/catalog.sqlite \
  --cli-versions research/FP/answer-benefit/ab2/cli-versions.json \
  --resume-from data/fp/ab4/author-live4 \
  --output data/fp/ab6/author-live6 \
  --max-tokens 4000000 --batch-questions 3 --batch-bytes 60000 \
  --batch-output-tokens 20000 --author-token-reserve 120000 \
  --task-token-reserve 200000 --check-token-reserve 3000000 \
  --call-token-reserve 120000 --timeout 1800 --execute

python3 scripts/fp/ab_label_check.py \
  --authoring data/fp/ab6/author-live6 \
  --database /Users/GaryT/Documents/Work/tools/knowledge-base/data/fp/catalog.sqlite \
  --output data/fp/ab6/check-live6 \
  --max-tokens 4000000 --author-token-reserve 120000 \
  --task-token-reserve 200000 --check-token-reserve 3000000 \
  --call-token-reserve 120000 --timeout 1800 --execute
```
