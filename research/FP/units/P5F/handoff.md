# P5F coordinator handoff

## P5Fc source limits (2026-10-19)

Implementation complete; full-library execution remains **coordinator-owned**.
Start **`p5f-library-3`**, rather than resuming `p5f-library-2`: the implementation
fingerprint now includes the spawned-source supervisor, and the completion table
records timeout state. Old generations and timing ledgers were not modified.
Run this exact command **from this P5F worktree**:

```sh
/Users/GaryT/Documents/Work/tools/knowledge-base/.venv/bin/python scripts/fp/build_representation.py \
  --generation p5f-library-3 --extract --activate --home "$PWD/data/fp" \
  --source-wall-seconds 600 --source-cpu-seconds 600 --threads 4
```

Use that same command to resume an unfinished `p5f-library-3` with unchanged code
and inputs. Timed-out sources are durable completed attempts and are skipped.
Append `--retry-timeouts` only to deliberately retry them; the two source limits
can also be adjusted without changing the fingerprint. Completed generations
remain immutable. An interrupted retry retains its previous timeout until a new
source transaction commits, so a later resume without the flag still skips it.

Each source with original assets runs in one fresh `spawn` child. The parent
enforces wall and CPU deadlines, then uses SIGKILL and joins the child. Source
rows roll back; explicit cleanup also handles a commit racing with the deadline.
One asset-located `source-timeout` failure replaces the source's figures, with
null pixel fields and `stage`, `elapsed_seconds` (wall), `cpu_seconds`,
`limit_kind` and `limit_seconds`. The original chunk locators remain present with
status `not found` and reason `source-timeout`. Counts are recomputed from durable
figure rows, so resume and retry cannot accumulate duplicate failures. Previously
written content-addressed blobs may remain unreferenced, as with any interrupted
transaction. Catalog-only sources have no original extraction/native parser work
and copy their frozen chunk mappings directly.

`--max-seconds` remains capped at **14,400 CPU-s**, including killed and completed
children and the parent. The timing ledger now measures user + system CPU rather
than elapsed wall time. Live usage is sampled from macOS `proc_pid_rusage` (Mach
ticks converted using `mach_timebase_info`) or Linux `/proc`; joined usage comes
from `getrusage(RUSAGE_CHILDREN)`. A kernel `RLIMIT_CPU` backs up the live monitor.
Whole-run CPU exhaustion remains fatal/PENDING and cannot turn into a source
timeout. The existing forecast and hard-interruption ledger reconciliation stay
in force. Sources remain sequential, native thread settings follow `--threads`
(1–4), and a combined parent/child RSS guard stops at 5 GiB, reserving headroom
below the 6 GiB total constraint. Linux additionally limits child address space.

Key decisions and checks:

- Grounded in the P5Fb source/figure transaction path, failure schema and resume
  tests; verified macOS CPU units against the local SDK header and `process_time`.
  KB cite: null; the unit forbids Qdrant use, so no KB service query was made.
- Recovery invariant: `test_source_timeout_kills_child_rolls_back_continues_and_resumes`
  proves source rollback, exact failure counts, next-source completion, repeated
  resume, opt-in retry, interrupted retry, dead child PIDs and sampled RSS <6 GiB.
  It covers sleeping text/figure extraction and spinning figure extraction while
  ignoring SIGINT/SIGTERM. Additional tests cover commit/deadline races, CPU
  charged after child exit, cumulative child CPU, memory/thread guards, a busy
  progress pipe, fatal storage errors while a child is alive, and source CPU
  checkpoints surviving parent interruption.
- Independent read-only review closed the completion CPU check, atomic retry,
  progress-drain, CPU checkpoint and direct-call budget-validation findings.
  Its focused verification passed 18 tests. No remaining review blocker.
- Final validation command (the wrapper supplies pytest's `-q`):

  ```sh
  PATH="/Users/GaryT/Documents/Work/tools/knowledge-base/.venv/bin:$PATH" PYTHONDONTWRITEBYTECODE=1 \
    bash /Users/GaryT/.codex/skills/dev/scripts/run-tests.sh --runner pytest \
      --log-dir research/FP/units/P5F/p5fc-validation \
      tests/test_fp_figure_failures.py tests/test_fp_figures.py tests/test_fp_catalog.py
  ```

  **101 passed**, 5 upstream PyMuPDF/SWIG deprecation warnings, **17.41 seconds**.
  Saved output: `p5fc-validation/tests.log`. The four changed Python files parse,
  the image-record schema validates, and whitespace checks pass.
- No library extraction, model load, GPU, Docker or Qdrant use, main-checkout
  writes, commits, merges or pushes. All P5Fc changes remain uncommitted here.
  This unit handoff is the durable record; protected wiki files remain untouched.

## P5Fb follow-up (2026-10-16)

The coordinator completed proof generation `p5f-m2-proof-3` (743 occurrences,
720 unique vectors; saved CPU receipt). Library generation `p5f-library-1`
stopped on Pillow's compressed PNG text limit. Earlier pending-proof statements
below describe the original handoff, before those coordinator runs.

P5Fb retains failed occurrences in `figures.record` with a top-level `failure`
object (`reason`, `stage`, `error_type`, `message`), the original locator, and
null `blob_path`, `blob_sha256` and `occurrence.image_asset_id`. No blob is
written for a failure. Figure reads/page summaries expose the failure; image
embedding excludes it. Healthy archive records keep their earlier shape.
Unopenable assets use exact `asset-bytes` bounds. Unloadable pages use
`pdf-page-ref`; image placement lookup failures use `pdf-image-ref` with the
page and original xref. An EPUB node with a missing/unsafe href retains its
parent resource, reading order and node occurrence with `resource:null`.

The manifest reports `failure_counts` by stable reason, plus
`counts.failed_figures` and `counts.figures_with_pixels`; `counts.figures`
includes both. Pillow limits are unchanged. A limit violation is recorded as
`pillow-text-limit` or `pillow-decompression-limit`. Other reasons identify the
operation (for example `pdf-mask-combine`, `pdf-png-encode`, `pdf-vector-render`,
`svg-render`, `image-decode`, `png-encode`, `png-decode`, `epub-image-read`).
The original exception details remain on each record.

Use a **new generation**; changed implementation fingerprints cannot resume
`p5f-library-1`. The full library rerun remains coordinator-owned:

```sh
/Users/GaryT/Documents/Work/tools/knowledge-base/.venv/bin/python scripts/fp/build_representation.py --generation p5fb-library-2 --extract --activate --home "$PWD/data/fp"
```

Read its counts and sample failures without decoding pixels:

```sh
/Users/GaryT/Documents/Work/tools/knowledge-base/.venv/bin/python - <<'PY'
import json
import sqlite3
from pathlib import Path
manifest = json.loads(Path('data/catalog-fp/generations/p5fb-library-2.json').read_text())
print(json.dumps({k: manifest[k] for k in ('generation', 'counts', 'failure_counts')}, indent=2))
path = Path(manifest['home']) / manifest['database']
with sqlite3.connect(path.resolve().as_uri() + '?mode=ro', uri=True) as db:
    for failed in (True, False):
        condition = 'IS NOT NULL' if failed else 'IS NULL'
        for (raw,) in db.execute("SELECT record FROM figures WHERE json_extract(record, '$.failure') " + condition + " LIMIT 5"):
            record = json.loads(raw)
            print(json.dumps(dict(figure_id=record['figure_id'], source_id=record['source_id'],
                locator=record['occurrence']['locator'], failure=record.get('failure'), blob_path=record['blob_path'])))
PY
```

Database/storage-integrity errors, source hash conflicts and CPU caps remain
fatal. Completed source transactions resume; failed occurrences and counts are
recovered from the database. If source text parsing is incomplete, exact chunk
mapping stays not found because uniqueness cannot be established.
Byte-identical asset copies are extracted once per source/member/scope; both
inventory paths are retained and hash-checked.

Status: implementation under verification. Fable authorship failed because its CLI
is not logged in. No original figure, embedding, retrieval or trial run was made.
The new locator-only generation is staged in this worktree because main is outside
this session's writable roots. No Docker, GPU, text collection or alias was changed.

## Freeze before figure runs

1. Authenticate the existing Claude CLI, then run from this worktree:
   `claude -p --model claude-fable-5-1 --tools Read,Bash < research/FP/units/P5F/author-prompt.txt`.
   Preserve raw output as `fable-author.txt`; parse the JSON into
   `questions-labels.json` with top-level `model: claude-fable-5-1` and `questions`.
2. Have `codex exec -m gpt-6-astra` inspect every labelled original page and figure.
   Save the exact prompt in `astra-label-prompt.txt`, raw output in
   `astra-label-raw.txt`, and `astra-label-review.json` as
   `{model:"gpt-6-astra", reconciliation_rounds:1,
   reviews:[{id, verdict:"agree"|"unresolved", reason, pages_inspected:[1,...]}]}`.
   One reconciliation round; retain unresolved questions and score them zero.
3. `python scripts/fp/trial_packet.py --freeze` checks exact original source hashes,
   24 labels, figure bounds, supporting spans and full reviewer coverage. It prints
   the immutable packet SHA-256. Gary approves this exact packet before the trial.
   Save his actual decision in `approval.json` with `approved_by:"Gary"`,
   `decision:"APPROVED"`, `packet_sha256`, `approved_at` (timezone-aware ISO), and
   `provenance` identifying the actual owner decision.
   Do not fabricate or auto-create an approval record.

## CPU preservation and proof

Use the main checkout's `.venv/bin/python` (PyMuPDF, bs4, Pillow, jsonschema,
referencing). SVG rasterization uses PyMuPDF with external references rejected.
The production generation is a
sidecar, never a copy or modification of `catalog.sqlite`.

```
python scripts/fp/build_representation.py --generation p5f-m2-proof-1 --proof-m2 --extract --home /Users/GaryT/Documents/Work/tools/knowledge-base/data/fp
python scripts/fp/embed_figures.py --cpu-proof-m2 --manifest data/catalog-fp/generations/p5f-m2-proof-1.json --state data/fp/m2-image-vectors.sqlite --receipt research/FP/units/P5F/cpu-proof-receipt.json
python scripts/fp/build_representation.py --generation p5f-library-1 --extract --activate --home /Users/GaryT/Documents/Work/tools/knowledge-base/data/fp
```

The extractor forecasts remaining time after four sources and stops if total CPU
work would exceed 14,400 seconds. It also checks the wall clock per figure. It emits
elapsed seconds; unfinished transactions roll back and completed source rows resume
only with the same inputs/code fingerprint. A completed generation cannot be edited.
Unreferenced content-addressed blobs from interrupted work are safe to reuse.

PDF extraction follows M2 raster placements and caption-led vector regions; it is
a heuristic candidate census, not a completeness claim. Captions with multiple
eligible blocks are marked ambiguous. EPUB spine image nodes preserve each placement,
including repeated images; resource offsets count Unicode code points in bs4 text,
without script/style nodes. EPUBs have resource locators rather than invented PDF
pages, rectangles or rotations. Original hashes qualify their separate source
revisions; P2 catalog revisions continue to identify frozen indexed text.

## Booked GPU job

The coordinator books Bob's bppc GPU window. No Docker is needed. Copy this code,
the frozen packet and generation/blobs to bppc; adapt the manifest's `home` only to
the actual storage location and retain its database SHA-256. The booking record
`gpu-window.json` contains `id`, `host:"bppc"`, `booked_with:"Bob"`,
`coordinator_approved:true`, `starts_at`, `ends_at` (timezone-aware ISO timestamps),
plus booking provenance. It must describe an actual booking.
The GPU job verifies all approved packet bytes and reviewer coverage but does not
reopen Mac-only original paths. Freeze, CPU proof and final acceptance validate
the actual originals on the Mac; no edit of the approved originals descriptor is needed.

```
python scripts/fp/embed_figures.py --gpu-window WINDOW_ID --window-record research/FP/units/P5F/gpu-window.json --manifest data/catalog-fp/representation.json --state data/fp/gpu-image-vectors.sqlite --receipt research/FP/units/P5F/gpu-receipt.json
```

The job rechecks the window while embedding and uploading. It stores one normalized
768-coordinate float32 vector per scope/blob in transactional SQLite and resumes
only with matching model/checkpoint/generation. Qdrant writes are restricted to
`fp_gemma_images_p5f_<fingerprint>` and UUIDs derived from occurrence IDs. Text
collections and aliases are never modified. `knowledge_base.figure_search` is an
explicit callable; no ordinary text-ranking module imports it.

## Trial recording and scoring

Use the frozen protocol's matched prompts, budgets and answer model. Save:

- `answer-prompt.txt`: identical answer instructions for both arms.
- `anonymous-answers.json`: 48 objects `{answer_id,text,started_at,ended_at,citations:[{figure_occurrence_id,source_revision,source_id,page}]}`.
  Timestamps are timezone-aware ISO; the full answer, tool and decoding wall time
  must fit the matched budget and actual booked window after Gary's approval.
- `blind-key.json`: `{answer_id:{question_id,arm:"control"|"treatment"}}`, retained
  by the coordinator and hidden from both reviewers until scoring is finished.
- `fable-scores.json` and `astra-scores.json`:
  `{model,blind:true,scores:[{answer_id,initial_score:0|1,final_score:0|1,reason}]}`.
  Reviewers each score every answer; retain initial and final scores from exactly
  one reconciliation round. Remaining disagreement scores zero.
- `calls.jsonl`: each call has `answer_id`, consecutive zero-based `sequence`,
  `tool`, `elapsed_ms`. Tool names are `text_search`, `figure_search`, `page_read`,
  `figure_read`. Searches have `results:[{source_id,locator,...}]`; image hits also
  have `figure_occurrence_id,source_revision`; text hits have
  `chunk_id,point_id,source_revision`. Page reads carry `source_id,locator`; figure reads
  carry `figure_occurrence_id,source_revision`. Control has no figure_search calls.
- `trial-run.json`: `packet_sha256`, `reconciliation_rounds:1`, `answer_model`,
  `randomization_seed`, `text_collection:"developer_knowledge_v11"`,
  `text_snapshot_sha256`, and `files` mapping the SHA-256 of exactly
  `gpu-receipt.json`, `gpu-window.json`, `anonymous-answers.json`, `blind-key.json`,
  `fable-scores.json`, `astra-scores.json`, `calls.jsonl`, `answer-prompt.txt`.

`python scripts/fp/score_figure_trial.py` recomputes the pass rule, paired
wins/losses/ties, exact-figure access@10, page hits@10 and invalid locators. It checks
text and figure-search top tens separately; their union is labelled any-tool page
access and is never reported as a ten-result ranking. It checks
call budgets and that control page/figure reads were reachable from text hits.
Scores represent the two reviewers' correctness and support judgments; the checker
independently validates source/revision/figure/page citations and artifact hashes.
The coordinator must maintain genuine blinding and preserve raw reviewer responses;
JSON alone cannot prove a reviewer did not see the reveal key.

## Delivery and final check

`EvidenceReader` selects the sidecar through `data/catalog-fp/representation.json`.
An explicitly supplied P2 database continues to read P2 unless `representation`
is explicitly passed. Page-mapped reads emit `mind/evidence-read@2` with `figures`.
`FigureReader.enrich_hit` requires the actual hit text's SHA-256 (ordinal v11
chunk IDs alone cannot prove unchanged content), then adds locators and summaries after
text ranking. It is the gateway integration seam: `search.py`, `index.py`, config,
and the existing MCP server are untouched. `evidence.figure_read` is an unregistered
MCP-compatible callable. P4b owns the authenticated envelope and must accept EPUB's
archive-locator shape as well as PDF locators. Do not claim gateway wiring is done.

Run `bash scripts/fp/check-representation.sh` with Qdrant available. Exit codes:
0 PASS, 1 FAIL, 2 PENDING. It validates every new locator against the original,
every occurrence and blob, all trial-subject figure-page delivery, frozen trial
approval, the M2 CPU proof, booked GPU results and the live v11 text gate. The
permanent home check must pass; a worktree-only generation is explicitly pending.
