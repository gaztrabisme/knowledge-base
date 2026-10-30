# P6i — bounded graph scope frozen offline

Owner: coordinator / Gary. Prepared 2026-10-19 in worktree `P6g`, branch
`unit/fp-P6g`, starting commit `3eff53e`. Changes remain uncommitted.

**Status: frozen, extraction pending the transport-bound record.**

## Frozen result

[P6-selection.json](P6-selection.json) selects the exact 14 works and 48 sections
from AB1's checked `source-curator.json`, in their original order. Four explicitly
listed continuation parents make 52 extraction parents. Each section has a
subscope retaining its curator context and claim boundary. The three figure-trial
books contain all their frozen catalog parents, in catalog order. Every medium
is `book`. Requirements are empty because this unit was not given a topic/predicate
requirement set and must not invent study labels.

| Membership | Parents | M3 source tokens |
|---|---:|---:|
| 14 answer-benefit works / 48 sections | 52 | 64,465 |
| Understanding Deep Learning | 276 | 379,435 |
| Generative Deep Learning | 182 | 119,310 |
| Strengthening Deep Neural Networks | 121 | 99,172 |
| Total | 631 | 662,382 |

The frozen result is [P6-scope.md](P6-scope.md), SHA-256
`c68d973b97a9c8afb3e79f67675977c18181300132f9562ec3da124b9d83c5da`.
Its computed provider-token cap is **6,141,862**. Estimated input is **2,230,728**;
estimated output is **1,831,562** (each displayed estimate rounded upward).
The cap is `ceil(1.25 * unrounded summed estimates) + 1,064,000`.
Source tokens use the byte-pinned M3 Qwen tokenizer with
`add_special_tokens=False`, SHA-256
`0997f410c57a1f4e53b09e4be8f4a172d90edd9564368fb0847030937229b9f3`.

The frozen profile SHA-256 is
`6792b29049065870f5c6271040a3d2c196d313dc4ec0c9bb4179787f4b022e61`.
The CLI pin was refreshed to the installed binary; the scope-code pin changed
for pending-review freezing. The M3 prompt, validator, M6C adapter, calibration
and source-tokenizer byte pins remain unchanged.

## Decisions and limits

- Grounded in `knowledge_base/graph/OPERATIONS.md`, the freezer and extraction
  implementation, AB1 curator/check records, revision manifests, registry and
  read-only SQLite catalog. No retrieval, embedding or cloud model was invoked.
- The P6i instruction fixes the trial trio. The former scope draft actually
  listed d2l-en, lbdl and understanding-deep-learning; it did not list revisions
  for the other two requested books. P6i verifies the requested IDs/revisions
  directly against the catalog rather than treating those stale candidates as
  selected membership. The selection notes record this discrepancy.
- The 2026-10-19 pi-mind decision confirms books-only answer-benefit work.
  The 2026-10-16 entry describes three cloud lanes; this unit follows the more
  specific P6i instruction and existing profile's Haiku-only lane. No fallback
  lane or mixed-media claim is added.
- Parent-granularity extraction reads full frozen parents. Leading overlap and
  trailing next-section openings remain outside the study unit's claims;
  semantic review must preserve the recorded section boundaries. Catalog gaps,
  omitted images/audio/video and locator limitations remain explicit omissions.
- The freezer now accepts a pending transport review while checking frozen
  membership structure. Extraction readiness still rejects it. Trial roles use
  the requested `figure-trial` spelling, with exactly 14 + 3 distinct sources.
- [P6-transport-bound.md](P6-transport-bound.md) specifies the exact 1M input +
  64k output, single-request, zero-retry/compaction obligation and the coordinator's
  one-live-request verification procedure. The offline CLI inspection is not a
  transport-bound attestation. Both selection and frozen scope retain false /
  `PENDING coordinator`. A passing record requires a newly frozen scope and
  approval of its new hash.

## Verification

- Offline profile freezer: exit 0. Offline scope freezer: exit 0.
- `UV_CACHE_DIR=/private/tmp/p6i-uv-cache UV_OFFLINE=1 uv run pytest -q tests -k graph`:
  **24 passed, 236 deselected**. The added regression proves pending-review
  freezing succeeds, malformed role composition still fails, frozen files cannot
  be overwritten, and even the correct scope hash cannot admit a pending job.
- Artifact checks passed: exact work/revision/section order against the curator;
  52 mapped parents including all four continuations; complete ordered membership
  for the three trial books; 631 reopened catalog identities/content hashes;
  all-book media; matching review/profile hashes; exact rational recomputation
  of the cap; extraction-readiness rejection.
- Regenerated selection, scope and CLI-inspection evidence in a temporary
  directory: all three SHA-256 values match byte-for-byte. `verify_profile`
  passes. `git diff --check` passes.
- Model-based independent review was not run under the no-cloud-model constraint;
  the checks above are mechanical evidence, not an independent semantic review.

**No network model call was made. No extraction was run. No file in the
knowledge-base main checkout was written; the shared catalog was opened read-only.**

## Reproduce

Use an output path that does not already exist. Profile repinning invalidates
prior approvals; do not rerun it casually after approval. These commands are
offline and require the installed worktree environment:

```sh
python3 -B scripts/fp/freeze_graph_profile.py \
  --cli /Users/GaryT/.local/bin/claude \
  --tokenizer /Users/GaryT/Documents/Work/tools/kbu-2026-10-07/M3/tokenizer/tokenizer.json
UV_CACHE_DIR=/private/tmp/p6i-uv-cache UV_OFFLINE=1 uv run python -B -m scripts.fp.prepare_p6_selection \
  --curator /Users/GaryT/Documents/Work/tools/knowledge-base-wt/AB1/research/FP/answer-benefit/curation/source-curator.json \
  --output /private/tmp/P6i-selection-reproduced.json
UV_CACHE_DIR=/private/tmp/p6i-uv-cache UV_OFFLINE=1 uv run python -B -m knowledge_base.graph.scope \
  --selection /private/tmp/P6i-selection-reproduced.json \
  --output /private/tmp/P6i-scope-reproduced.md \
  --tokenizer /Users/GaryT/Documents/Work/tools/kbu-2026-10-07/M3/tokenizer/tokenizer.json
shasum -a 256 /private/tmp/P6i-scope-reproduced.md
```

Artifact hashes are in [P6i-sha256.txt](P6i-sha256.txt). Reproduction scripts are
`scripts/fp/prepare_p6_selection.py` and `scripts/fp/inspect_graph_transport.py`.
Remaining coordinator actions are in [P6i-left.md](P6i-left.md).
