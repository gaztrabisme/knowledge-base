# P6 — bounded cloud extraction scope (pending curator selection)

Owner: coordinator / Gary. Prepared by P6g, 2026-10-17. **Not frozen; no extraction authorized.**

The required 14-work curator selection is absent from the inspected answer-benefit
plan and catalog artifacts. The original diversity target remains 2 books,
2 courses, 8 papers and 2 repositories (48 selected units); the current frozen
catalog contains books only. Do not substitute M3's sample or choose held-out test
sources in this implementation unit. The coordinator supplies the approved curator
selection and confirms the three trial books. Candidate trial IDs and revisions
below are exact catalog observations, not selected sources.

Use Haiku `claude-haiku-5-5`, the model reported by M6C's frozen 48-unit run.
The unchanged M3 prompt SHA-256 is
`e86dedec04583e9d30540a4e688788619bb5ba7a17f849a89c026c3cc5fc100e`;
the byte-identical M6C adapter SHA-256 is
`1343025ec6caaa3833cd1c573bbb2714df7a4dea667a1a9594bc72713c1f4b24`.
The complete profile hash is in the JSON block. This replaces P6's obsolete
template/GPU prerequisites. No template rerun or cloud request was made here.

## Token cap recommendation and stop rule

M6C run `20261016T161252Z-haiku-d113ee31` reported 202,859 input and
152,474 output tokens over 73,215 paired M3 source tokens. Input includes cache
creation and reads. Use the per-medium pairs in `P6g-calibration.json`, rather
than mixing tokenizers or treating output tokens as source tokens:

| Medium | Source tokens | Input tokens | Output tokens | Input/source | Output/source |
|---|---:|---:|---:|---:|---:|
| book | 11,976 | 40,332 | 33,115 | 3.367735 | 2.765114 |
| course | 11,903 | 38,611 | 25,204 | 3.243804 | 2.117449 |
| paper | 7,928 | 36,724 | 44,980 | 4.632190 | 5.673562 |
| code | 41,408 | 87,192 | 49,175 | 2.105680 | 1.187572 |

For each frozen unit, count source tokens with the pinned M3 Qwen tokenizer,
without special tokens. Estimate provider input and output separately, by medium.
Recommend `ceil(1.25 × summed estimated input + 1.25 × summed estimated output)
+ 1,064,000` total provider tokens. The 25% margin covers forecast uncertainty;
the final term permits admission of the last indivisible request. Neither is a
measured worst-case guarantee. The three **candidate** books alone have 1,596
frozen parent units / 1,238,193 M3 source tokens. Their conditional estimate is
4,169,907 input + 3,423,745 output, recommending **10,556,064 tokens**.
The final 17-work cap is **pending** the actual bounded membership; do not use the
trial-only figure to authorize a 17-work run.

Before each request, durably reserve 1,064,000 tokens (1M input + 64k output,
one turn, no retries or compaction). Release the unused reserve only after known
provider usage is recorded. Stop before the remaining cap cannot cover that
reservation. Unknown usage retains the whole reservation and stops. A crash
leaves an unresolved reservation and cannot trigger an automatic retry. An
unexpected model, transport failure, per-request envelope breach or total cap
breach stops and fails acceptance. Raw responses and provider accounting remain
available; all unattempted required units remain pending/unknown. No scope
expansion, Luna check or Qwen fallback is automatically authorized by this cap.

M6C reports usage after completion, so its original command alone cannot enforce
a hard token ceiling. This package adds inspected CLI environment controls, but
has not tested them against a live provider. **The coordinator must supply a
transport-bound verification record for this exact profile before the job can
start.** If that bound cannot be established, change to a proven bounded
transport, freeze a new version, and seek approval of the new hash. Do not pass a
statistical estimate as a hard bound.

## Freeze and approval

`knowledge_base.graph.scope` freezes an explicit selection without choosing it.
See `knowledge_base/graph/OPERATIONS.md` for the selection shape and commands.
It refuses to overwrite an existing scope. Put the final file before Gary;
`--approved-scope` must equal the SHA-256 of those exact bytes. Any membership,
revision, profile, transport-bound or cap edit requires a new approval hash.

```json
{
  "schema_version": "fp-graph-scope/v1",
  "status": "pending-selection",
  "scope_id": "fp-P6g-bounded/v1",
  "snapshot": "fp-P6g/v1",
  "context": {
    "owner_scope": "gary",
    "project_scope": "fp",
    "privacy_scope": "owner-private"
  },
  "pending": [
    "Curator selection of 14 answer-benefit works, exact catalog revisions and ordered unit locators is not present in this checkout.",
    "Confirm which three deep-learning trial books and selected units; the candidates below are not an authorization.",
    "Coordinator verification that the pinned CLI/provider enforces the single-request token envelope; record its evidence before freezing.",
    "Final token cap requires the selected units; approve the resulting frozen scope SHA-256 before any extraction."
  ],
  "sources": [],
  "units": [],
  "token_cap": null,
  "profile_sha256": "1e100512f4ee472a16fe17fb558c846060929cd0e4356e087eb4187c32cd3d38",
  "calibration_sha256": "d8bcce02db0122b27b92421f1542c674deac0a6c9f7da7af484daaa984e8d813",
  "requested_composition": {
    "answer_benefit_works": 14,
    "deep_learning_trial_books": 3
  },
  "proposed_trial_candidates": [
    {
      "source_id": "book:d2l-en",
      "title": "Dive into Deep Learning",
      "source_revision": "sha256:88c98c7e2df23648e7405d093bc5c017474b0e47087fca695bb5ef41a6e4b5f3",
      "parent_units": 1253,
      "source_tokens": 786733,
      "selection_status": "candidate only; not confirmed"
    },
    {
      "source_id": "book:lbdl",
      "title": "The Little Book of Deep Learning (Fleuret)",
      "source_revision": "sha256:746df8b3494ea3307553b20b824002f2d03198e26ccd09d3c0b4de343beab219",
      "parent_units": 67,
      "source_tokens": 72025,
      "selection_status": "candidate only; not confirmed"
    },
    {
      "source_id": "book:understanding-deep-learning",
      "title": "Understanding Deep Learning (Prince)",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "parent_units": 276,
      "source_tokens": 379435,
      "selection_status": "candidate only; not confirmed"
    }
  ],
  "provisional_trial_only_budget": {
    "source_tokens": 1238193,
    "units": 1596,
    "estimated_tokens_in": 4169907,
    "estimated_tokens_out": 3423745,
    "recommendation": 10556064
  },
  "transport_bound_review": null
}
```
