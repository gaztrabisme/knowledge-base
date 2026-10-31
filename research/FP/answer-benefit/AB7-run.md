# AB7 — independent label-check resume (2026-10-31)

Owner: coordinator on Huy's delegation. Workspace: `knowledge-base-wt/AB1`,
branch `unit/fp-AB1`. Implementation and offline verification only; no model
calls, answer generation, graph reads, commits, merges or pushes are authorized
for this unit. The coordinator runs the live command after handoff.

## Findings before implementation

VERIFIED: `data/fp/ab6/check-live6/label_review/checker/run.json` records 64
calls and 5,612,375 cumulative charged tokens, including 3,010,905 inherited
author tokens. The check stopped at the reconciliation prompt for batch 40,
with state `prompt-size-stop`; 77 labels are accepted and 19 unresolved.

VERIFIED batch 35 cause: the packets in `calls/0050/prompt.json` and
`calls/0051/prompt.json` have **zero required atomic claims** for both
`ab2-coverage-013` and `ab2-coverage-014` (bounded `no_support` labels).
The check schema permits an empty `claim_checks` array. Decoding the retained
Codex stdout shows call 50 invented 4 and 5 claim IDs respectively; its repair,
call 51, invented 7 and 10. Neither response omitted an authored claim. The
harness correctly rejected these unexpected IDs, but its generic error,
`checker omitted atomic claims`, misdiagnosed the mismatch and the repair
repeated that unhelpful instruction. No impossible claim shape or schema
minimum caused this failure. Repair diagnostics must name expected, missing,
unexpected and duplicate IDs per qid and explicitly require `claim_checks: []`
when there are no authored claims. The strict claim equality, complete scope
read and every-passage absence-evidence gates remain in force. Prompt/schema
assets and the 77 accepted question/label records must remain unchanged.

## Key decisions

- Pattern: intrinsic-artifact gate; use hashes, replay and deterministic fake
  subprocesses to prove preservation and recovery. This is local harness
  behavior outside KB subject coverage; no KB/graph/answer query is needed.
- Recovery invariant: verify the previous artifact hashes, raw call hashes,
  packet binding, materialized items, accepted decisions and cumulative token
  ledger before copying or calling. Tests cover drift refusal and repeated
  resume. The source run is read-only and a new destination is required.
- Blinding invariant: retained historical reviews remain audit artifacts;
  fresh Astra packets contain only current unresolved records, originals,
  ledger and requirement sets. Peer findings go only to Fable.
- Further reconciliation: at most two semantic rounds per qid across the
  lineage; the second round is explicitly recorded with the reason. A second
  dispute remains unresolved on every later resume.

## Implementation and verification

Implemented `--resume-from` in `scripts/fp/ab_label_check.py`, with read-only
verification in `scripts/fp/ab_check_recovery.py`. Resume snapshots the verified
previous run into `label_review/previous-run`, pins every copied file in
`resume.json`, retains all raw checks/repairs and materialization records, and
links each qid to its item run, decision run and retained independent review in
`review-summary.json.qid_sources`. It replays validated raw stdout rather than
trusting an accepted status. New freeze-draft hashes also bind the working
items, decisions, resolutions, round ledger, summary, pending batches and
checker token ledger. A changed input, artifact, packet, review, decision or
ledger refuses before any subprocess.

Accepted items and decisions carry unchanged. The batch plan filters out every
accepted sibling. Verified pending disputes go directly to Fable; other pending
items receive an initial fresh Astra check. Each semantic reconciliation has a
round number and reason; there is at most one semantic rewrite per qid in a run
and at most two across the lineage. A failed second recheck stays unresolved and
gets no third round on later resume. The Astra recheck contains only current
question/label records, source originals, ledger and requirement sets. Review
ordering is preserved and schema-valid item/finding permutations replay safely.

The misleading atomic-claim error now lists expected, missing, unexpected and
duplicate claim IDs for each affected qid, explicitly requiring an empty check
list for zero-claim labels. No prompt or schema asset was edited. Oversized
initial, reconciliation or repair prompts are recorded in
`checker/run.json.skipped_prompts`; only their batch stays unresolved and later
batches proceed. Budget/usage stops retain their global hard-stop behavior.

The dated PLAN amendment follows the AB2 amendment and records the authorized
resume mode and further reconciliation round with the requested `approved_by`.
Independent model/subagent review is skipped because the user explicitly
prohibits model calls; verification uses fake subprocesses only.

### Real-input dry verification (no model calls)

`python data/fp/ab7/verify_resume.py` ran the actual CLI entry point with
`subprocess.run` patched to raise on any attempt. It independently reopened the
preserved catalog and wrote `data/fp/ab7/dry-resume-final2`, never `check-live7`.
Receipt: `data/fp/ab7/verification.json`.

- Zero subprocess attempts; 77 accepted / 19 unresolved carried forward.
- Prior tokens: **5,612,375**; cap 9,000,000; remaining **3,387,625**.
- Exactly batches **35, 38, 40–47** pending. Eight initial-check packets cover
  batch 35 and 41–47. Batch 38 sends only `ab2-gap_review-017` to round 2;
  batch 40 sends `-005` / `-019` to their first reconciliation using call 64's
  verified dispute. Accepted `-003` from batch 38 is absent from all packets.
- Questions, labels, all 96 working items and decisions are byte-identical to
  `check-live6` in the dry output. Closure covers all 96 qids.
- All **498** prior-run files and **159** author-run files are unchanged.
  The read-only main-checkout catalog retains SHA-256
  `128bebd4731169b35fd6974e2576cf99e66a345ff36f26961120b650dfd07d88`.

### Fake-command verification

The 17 new AB7 cases pass, including accepted-byte preservation, drift in rows,
working items, decisions, raw stdout, prompt packets, schemas, review records,
resolutions and the token ledger; exact unresolved selection/blinding;
oversized initial and reconciliation prompts with later batches continuing;
cumulative reservation refusal; the extra round and second-failure exclusion;
zero/missing-claim repair diagnostics; nested-output refusal; and reordered
valid model records. Receipt: `data/fp/ab7/pytest-ab7.txt` (also `/tmp/fp-AB7-new-tests-final.txt`).

The manifest validator passes **66 offline synthetic checks**. Ruff passes;
`git diff --check` passes. A development full-suite run hit an OS-level
`Errno 28: No space left on device` while saving a fake author ledger; it had
129 passing tests. The affected test passed immediately on its own. The final
focused run in a separate `/private/tmp/fp-AB7-final-tests` directory passes
**all 131 focused AB tests** in 141.13 seconds. Receipt:
`data/fp/ab7/pytest.txt` (also `/tmp/fp-AB7-pytest-final.txt`). No real model executable was launched,
no answers or graph outputs were read or produced, and all changes remain
uncommitted.

## Coordinator live command — not run by AB7

Run from `/Users/GaryT/Documents/Work/tools/knowledge-base-wt/AB1`:

```sh
python3 scripts/fp/ab_label_check.py \
  --authoring data/fp/ab6/author-live6 \
  --resume-from data/fp/ab6/check-live6 \
  --database /Users/GaryT/Documents/Work/tools/knowledge-base/data/fp/catalog.sqlite \
  --output data/fp/ab6/check-live7 \
  --max-tokens 9000000 \
  --max-prompt-bytes 300000 \
  --check-token-reserve 150000 \
  --execute
```

Default native commands retain the pinned Fable/Astra models and fresh isolated
process flags. No prior-token override is needed or permitted: resume derives
it from the verified previous checker ledger. `check-live7` must be new. A
blocked summary or any unresolved qid keeps the 96-question study unfrozen.


Final check commands:

```sh
python -m pytest tests/test_fp_ab.py tests/test_fp_ab_recovery.py tests/test_fp_ab4.py tests/test_fp_ab5.py tests/test_fp_ab6.py tests/test_fp_ab7.py -q --disable-warnings --durations=5 --basetemp=/private/tmp/fp-AB7-final-tests
python3 research/FP/answer-benefit/validate_manifest.py --self-test
ruff check scripts/fp/ab_check_recovery.py scripts/fp/ab_codex_schema.py scripts/fp/ab_label_check.py scripts/fp/ab_common.py scripts/fp/ab_questions.py scripts/fp/ab_recovery.py tests/test_fp_ab.py tests/test_fp_ab_recovery.py tests/test_fp_ab4.py tests/test_fp_ab5.py tests/test_fp_ab6.py tests/test_fp_ab7.py tests/fixtures/ab2/fake_lane.py
git diff --check
```

Receipts for Ruff and manifest self-tests are retained in
`data/fp/ab7/ruff.txt` and `data/fp/ab7/manifest-self-test.txt`. No prompt/schema
assets changed. The live `data/fp/ab6/check-live7` directory has not been created.
