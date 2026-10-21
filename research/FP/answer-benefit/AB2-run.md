# AB2 harness and dry run

Owner: Gary. Recorded 2026-10-21 in worktree `AB1`, branch `unit/fp-AB1`,
base commit `013b640`. Changes remain uncommitted. **Zero model calls.**
Version/help queries were local CLI operations; every executed author/checker
subprocess in tests was `tests/fixtures/ab2/fake_lane.py`. No graph output was
opened and nothing was written to the knowledge-base main checkout.

Implemented [ab_questions.py](../../../scripts/fp/ab_questions.py),
[ab_label_check.py](../../../scripts/fp/ab_label_check.py) and shared contracts
in [ab_common.py](../../../scripts/fp/ab_common.py). Both commands default to
dry run; only explicit `--execute` starts lane subprocesses. No study questions,
reference labels, tasks or answers were generated in this unit. Dry JSONL files
are empty; checker packets have dependency markers instead of invented labels.

The preserved catalog reader reopened **48 curated units / 52 parents** at
their pinned revisions and locators, verified all hashes and recovered **294,086
characters**. Every selected work's full curated scope, including continuations,
is supplied together. No graph database, extraction result or graph-review
verdict enters either lane. Pending catalog parse/extraction states and omitted
modalities remain in the scope ledger. A bounded no-support label requires
completed original-text reads and a fresh independent review of every passage;
this does not assert whole-book/library absence or completion of graph processing.

The original 2/2/8/2-work diversity target remains visible. PLAN.md's dated
amendment and manifest schema v3 apply Gary's 2026-10-20 books-only decision:
14 books and 48 book units. The original approval JSON/sheet remain unchanged.
Final freeze approval, answer checkpoint/runtime and all later execution pins
remain pending.

## Exact commands executed

Run from `/Users/GaryT/Documents/Work/tools/knowledge-base-wt/AB1`.
Output directories must be new; choose a new suffix when repeating.

```sh
claude --version
codex --version
claude --help
codex exec --help

python3 scripts/fp/ab_questions.py \
  --curation research/FP/answer-benefit/curation/source-curator.json \
  --database /Users/GaryT/Documents/Work/tools/knowledge-base/data/fp/catalog.sqlite \
  --cli-versions research/FP/answer-benefit/ab2/cli-versions.json \
  --output /tmp/fp-AB2-20261021-final-author \
  --dry-run

python3 scripts/fp/ab_label_check.py \
  --authoring /tmp/fp-AB2-20261021-final-author \
  --database /Users/GaryT/Documents/Work/tools/knowledge-base/data/fp/catalog.sqlite \
  --output /tmp/fp-AB2-20261021-final-check \
  --dry-run

python3 -m pytest -q tests/test_fp_ab.py tests/test_fp_catalog.py tests/test_fp_baseline.py
python3 research/FP/answer-benefit/validate_manifest.py --self-test
ruff check scripts/fp/ab_common.py scripts/fp/ab_questions.py scripts/fp/ab_label_check.py tests/test_fp_ab.py tests/fixtures/ab2/fake_lane.py
git diff --check
```

CLI versions: Claude Code **2.1.303**, Codex CLI **0.160.1**. The CLI version
queries make no inference request. Codex printed a PATH-alias warning because
its alias directory is outside the writable sandbox; version/help queries
succeeded. The checked-in version record is an observation, not a future pin.

## Planned calls and estimated tokens

Defaults pack at most eight questions and 90,000 source-packet bytes per batch;
all questions for a work/class stay together. There are five batches per class.
The separate gap-task call fixes the task/requirements before that batch's gap
questions are written, so 20 question calls require five additional task calls.

| Stage | Initial calls | Source-only token estimate |
|---|---:|---:|
| Fable question writing | 20 | Included below |
| Fable gap tasks/requirements | 5 | Included below |
| Fable authoring total | **25** | **1,305,133** |
| Astra initial label checking | **20** | **1,043,129** (proxy) |
| Initial total | **45** | **2,348,262** |

Fable measured-cost input is Gary's project observation of approximately
**33,000 total tokens/call**, including CLI context and thinking. The measured
AB1 authoring prompt (`curation/source-curator-prompt.txt`) is **2,537 UTF-8
bytes**, SHA-256
`3753aec14c7f32bca5b304391d2df20ad01e594406b613c0559a5a8ce0eb806d`.
For each actual serialized dry prompt, the estimator uses:

```text
33,000 + max(0, ceil((new_prompt_UTF8_bytes - 2,537) / 4))
```

This retains the observed CLI/thinking cost once and scales the incremental
prompt text at four bytes/token. Authoring prompts total **1,983,919 bytes**;
checking templates total **1,583,223 bytes**. It is a planning heuristic, not an
actual usage report or upper bound. No measured Astra rate is claimed: its
estimate uses the same Fable proxy. The estimator includes each byte delivery
again and assumes no cache savings.

Questions, labels, task sets and checker findings do not exist yet. As an
explicit planning allowance, 8,000 bytes per future question/label pair plus
4,000 bytes per task set adds **220,000 tokens**: pair records enter checking
once, and task sets enter gap authoring and checking. That gives an initial
planning total of **2,568,262 tokens**. Those sizes are assumptions, not model
measurements. Actual usage must be recorded from each CLI envelope, including
Claude cache creation/reads; Codex cached-input tokens are already in input.

If every checking batch is disputed, one Fable reconciliation and one fresh
Astra recheck add 40 calls: **85 semantic calls** total (45 Fable, 40 Astra).
Allowing one format repair for every output gives a structural ceiling of
**170 calls** (90 Fable, 80 Astra). Reusing the source-only check-prompt proxy
gives roughly **4,434,520 tokens** for all batches disputed, or **8,869,040**
if every output also needs a repair. These exclude unknown reconciliation and
repair feedback sizes and are not ceilings on tokens.

Every call reserves `max(call_token_reserve, ceil(prompt_bytes/2) + 12,000 +
64,000)` before dispatch. Calls stop before exceeding configured call/token
reservations or the 180,000-byte prompt cap. Missing/uncertain usage stops the
run with its reservation retained; over-reservation usage stops immediately.
No command/timeout/unknown-usage retry occurs. Schema-invalid output with known
usage gets one fresh repair; a second invalid output leaves that batch
unresolved. Native CLI usage cannot impose an exact provider reasoning cap;
post-call overages are recorded and stop subsequent calls.

Default budgets are 100 calls and 8,000,000 tokens **per invocation**, so the
maximum 120 checking calls with all repairs would stop at the default call
budget. For a later authorized run, the exact launch commands can be:

```sh
python3 scripts/fp/ab_questions.py \
  --curation research/FP/answer-benefit/curation/source-curator.json \
  --database /Users/GaryT/Documents/Work/tools/knowledge-base/data/fp/catalog.sqlite \
  --cli-versions research/FP/answer-benefit/ab2/cli-versions.json \
  --output research/FP/answer-benefit/runs/AB2-author-01 \
  --max-calls 50 --max-tokens 8000000 --execute

python3 scripts/fp/ab_label_check.py \
  --authoring research/FP/answer-benefit/runs/AB2-author-01 \
  --database /Users/GaryT/Documents/Work/tools/knowledge-base/data/fp/catalog.sqlite \
  --output research/FP/answer-benefit/runs/AB2-check-01 \
  --development path/to/explicit-development-inventory.json \
  --max-calls 120 --max-tokens 14000000 --execute
```

**These execute commands were not run.** Refresh CLI versions and verify the
graph/extraction code freeze before revealing real labels to its builders.
The development inventory has `source_ids` and `source_group_ids` arrays and must
include any works/editions used for development or calibration.

The default author command is `claude -p --model claude-fable-5-1 --tools ""`.
The checker command is `codex exec -m gpt-6-astra -c model_reasoning_effort=xhigh
-s read-only`. Recorded `commands.json` and per-call records contain full argv,
including structured-output schemas and isolation options. Commands use argv
arrays without shell evaluation. Each call gets a new empty temporary cwd;
Fable has no tools, MCP servers, persisted session or customizations; Astra
uses ephemeral read-only execution, ignores user config and disables shell,
apps and web features. Sampling/thinking settings not explicitly set remain
provider defaults and require drift disclosure in the eventual freeze.

## Checks and handoff

**100 pytest tests pass: 29 AB2 plus 71 catalog/baseline.** The manifest
validator's separate **66 synthetic self-checks pass**. Ruff and whitespace
checks pass. The full fake author/checker pipeline writes all 96 pairs, then
`validate_manifest.py.validate()` accepts those actual fake outputs in a
synthetic sealed manifest. This is contract evidence only, not semantic gold.

Tests cover initial acceptance, claim/locator/hash checks, all-scope absence
review, continuations, the prewritten tasks, reconciliation/recheck, unresolved
exclusion, one repair, budget/usage/transport stops, prompt/schema drift,
transitive question/label/edition grouping, too few groups, and development
overlap. Fake sessions assert that every cwd is empty and no graph/answer or
author-transcript fields enter packets. No model-based code review was run,
under this unit's explicit no-model-call restriction.

The final closure runs over all 96 records before exclusions, enforces at least
eight groups with every class represented, and keeps all selected works,
neighboring sections, editions and translations held out. Dry-run slot
assignment has 14 natural groups; actual closure remains pending because no
questions/labels were authored. Unresolved labels never enter checked JSONL;
any shortfall blocks a 96-question freeze. Original labels, raw checks,
validation/repair records and resolution reasons remain in `label_review`.

Reviewable artifacts:

- [Freeze packet draft](ab2/freeze-packet-draft.json): composition and shortfalls,
  four lane-role records, CLI versions, prompt/schema hashes, scope and approval
  qualifications. Artifact paths in this retained copy are repository-relative.
- [Dry-run report](ab2/dry-run-report.json): counts, estimates and exact prompt
  byte measurements/hashes from both real-curation dry commands.
- [Scope ledger](ab2/scope-ledger.json): ordered units/parents, hashes,
  preserved-read completion and the historical processing/omission states.
- [Held-out draft](ab2/held-out-draft.json): the 96 planned slot dependencies
  and whole-work holdout; it explicitly awaits actual reference closure.
- [Prompt files](ab2/prompts/author.txt) and [output schemas](ab2/schemas/author.json).

Full source-only dry packets and command inventories are under
`/tmp/fp-AB2-20261021-final-author` and `/tmp/fp-AB2-20261021-final-check`.
The retained scope/holdout files are copied from the authoring output. The
retained freeze draft is copied from checking with artifact paths rebased to
the repository and empty checked-label inventories removed. The report combines
the two emitted summaries and the stated arithmetic; repeat the commands above
to regenerate the original packets. There is no real approved freeze or study
manifest in this unit.
