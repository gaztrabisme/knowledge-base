# P5Fd figure-trial runner — coordinator commands

Owner: P5F coordinator. Build-only handoff, 2026-10-21. The commands below are
operational instructions, not evidence that a model, probe or trial has run.
The approved packet remains `P5F/packet.json`, SHA-256
`a79d3c568f5c8798494a793fb59724c069935a1131cf21979af685bed660bfdb`.

## Inputs and booking

Run in `/Users/GaryT/Documents/Work/tools/knowledge-base-wt/P5F`. The main
checkout supplies its interpreter, immutable text catalog and original PDFs;
all outputs below stay in this worktree. The representation manifest must point
to the local copy of the completed `p5f-library-3` database and blobs, with
generation SHA-256 `2eed3e999cf9843b1e2520ef6db88b84785af737a5f83997e8aaf7ad88fda330`.

The supplied embedding booking ended on 2026-10-19. Before answering, obtain an
actual Bob-booked, coordinator-approved **current trial** window, with the same
booking-record fields as `P5F/gpu-window.json`, including provenance and host
`bppc`. Store it at `/private/tmp/p5fd-trial-window.json`. Never synthesize an
approval or booking. Both arms must fit that one window, after packet approval.
The original embedding receipt is copied unchanged; `embedding_gpu_window` and
`trial_gpu_window` record the separate booking identities. The runner checks the
current window before each question and reserves the full 60 seconds.

Set these shell variables; replace the model ID after the probe. Put the endpoint
credential into the key file using your existing credential workflow; its content
is never printed or stored in the artifacts. Omit `--api-key-file` for an endpoint
that needs no authentication.

```sh
cd /Users/GaryT/Documents/Work/tools/knowledge-base-wt/P5F
P5FD_PY=/Users/GaryT/Documents/Work/tools/knowledge-base/.venv/bin/python
P5FD_ENDPOINT=http://127.0.0.1:8000/v1
P5FD_MODEL=REPLACE_WITH_CHOSEN_VISION_MODEL_ID
P5FD_KEY=/private/tmp/p5fd-answer-api-key
P5FD_OUT="$PWD/research/FP/units/P5F/trial-p5fd-1"
P5FD_WINDOW=/private/tmp/p5fd-trial-window.json
```

The live text collection is explicitly `developer_knowledge_v11` on local Qdrant
port 6333. Query encoding uses the pinned 768-dimensional CPU Gemma checkpoint
from the text gate. It loads once before timed answers. No ordinary search alias,
ranking module, collection or source asset is written.

## One-request vision probe

```sh
"$P5FD_PY" scripts/fp/run_figure_trial.py \
  --endpoint "$P5FD_ENDPOINT" --model "$P5FD_MODEL" \
  --api-key-file "$P5FD_KEY" --probe-vision
```

This sends exactly one small PNG data URL and asks for its central shape and
color. The image varies independently of the question text. Inspect `response`
and `expected_detail`; exit 0 requires both `accepts_images:true` and
`describes_detail:true`. A 200 response alone is insufficient. This single probe
does not certify trial-answer quality or tool calling. Every endpoint request,
including this probe, omits sampling, thinking, seed and output-token parameters.
For oMLX, record/freeze its server-side model settings before the two arms.

## Figure connection and the two arm runs

In a separate terminal, keep the read-only figure Qdrant tunnel open:

```sh
ssh -N -L 6334:127.0.0.1:6333 bppc
```

Then run these two commands with identical configuration. Control can access
preserved figures only through text hits; treatment additionally exposes explicit
figure retrieval. Only the question text is sent to the answer model, without
gold answers, labels or question IDs.

```sh
"$P5FD_PY" scripts/fp/run_figure_trial.py \
  --endpoint "$P5FD_ENDPOINT" --model "$P5FD_MODEL" --api-key-file "$P5FD_KEY" \
  --output-dir "$P5FD_OUT" --arm control --seed 20261021 \
  --window-record "$P5FD_WINDOW" \
  --text-qdrant-url http://127.0.0.1:6333 \
  --figure-qdrant-url http://127.0.0.1:6334

"$P5FD_PY" scripts/fp/run_figure_trial.py \
  --endpoint "$P5FD_ENDPOINT" --model "$P5FD_MODEL" --api-key-file "$P5FD_KEY" \
  --output-dir "$P5FD_OUT" --arm treatment --seed 20261021 \
  --window-record "$P5FD_WINDOW" \
  --text-qdrant-url http://127.0.0.1:6333 \
  --figure-qdrant-url http://127.0.0.1:6334
```

Alternatively copy bppc's completed SQLite once, before the window:

```sh
mkdir -p data/fp/trial-inputs
scp 'bppc:kb-work/p5f-embed/data/fp/gpu-image-vectors.sqlite' data/fp/trial-inputs/gpu-image-vectors.sqlite
```

In **both** arm commands replace the last `--figure-qdrant-url ...` line with:

```sh
  --figure-state "$PWD/data/fp/trial-inputs/gpu-image-vectors.sqlite"
```

Do not mix the two backends between arms. SQLite is opened read-only, checked
against the receipt's byte hash and fingerprint, and loaded into a NumPy cosine
index with the preserved occurrences. Qdrant uses only collection
`fp_gemma_images_p5f_978efe96a982`, filtering its fingerprint and owner scope.
The run records the backend, receipt/state hash, generation, collection and
Qdrant descriptor hash or local state path. Qdrant is queried over HTTP; no
embedded Qdrant store or exclusive local database lock is used.

Maximum answering time: **24 × 2 × 60 s = 2,880 s = 48 minutes**, plus query-model
and index initialization, output accounting and any worker restarts. Plan at least
an hour of booked time with the query encoder and endpoint already available.
The protocol ceiling remains 60 seconds; a small watchdog reserve ensures a
deadline can be recorded before that ceiling. A warm spawned worker handles
questions sequentially. The parent kills it if native code ignores the inner
timer, records the interrupted call, and initializes a replacement for the next
question. A timed-out question is never retried.

Budgets are cumulative per question, including repeated hits/reads: 10 text hits,
10 image hits in treatment, 10 page reads, 12 figure reads. All tool, image decode,
network/body-read and answer-parse latency is inside the question clock. There is
also a matched 64-request safety ceiling per answer. Page PNGs render at 2 px/PDF
point; figure PNGs retain the archive's native raster or 2 px/point crop pixels.

## Blind review and recomputed scoring

```sh
"$P5FD_PY" scripts/fp/score_trial_reviewers.py \
  --trial-dir "$P5FD_OUT" --max-calls 192 --max-tokens 2000000 --call-seconds 120

"$P5FD_PY" scripts/fp/score_figure_trial.py --trial-dir "$P5FD_OUT"
```

Each of the 48 anonymous answers is sent separately to each reviewer, then to
each reviewer once more with both initial judgments: **192 CLI invocations**.
All initial judgments finish before reconciliation begins. Commands use
`claude -p --model claude-fable-5-1 --tools ""` and
`codex exec -m gpt-6-astra -c model_reasoning_effort=xhigh -s read-only`, with JSON
usage output and additional tool/config/session isolation. Each process has an
empty temporary working directory. Codex shell, JS, web and multi-agent tools
are disabled; user config/MCP and project instructions are excluded. Fable's
tools/MCP/settings are disabled. Any Codex tool event invalidates the review.

Only the coordinator reads the key. Reviewers receive an anonymous ID, the answer
and citations, the corresponding frozen question/gold facts/spans, and original
locator/overlap checks. They receive no key, arm, tool trace, timestamps, question
ID, endpoint or local paths. The scoring script independently rechecks reachability,
original locators and revision/figure support. Disagreement after the single
round scores zero; unresolved labels also score zero.

The reviewer call ceiling is checked before invocation. The token budget checks
prompt UTF-8 bytes conservatively before admission and charges CLI-reported input,
cache and output tokens afterward. Missing usage is fatal. A completed call that
overshoots the remaining token allowance is recorded and stops the review before
another invocation; it never produces a complete score artifact. The CLI does not
provide a shared hard token cancellation boundary during an in-flight request.
Timeouts kill the process group; failed calls and malformed scores are not retried.
At the configured timeout, review alone has an upper bound of **384 minutes**,
plus process overhead. Typical review duration depends on the two services; the
48-minute answering allowance does not include this separate scoring phase.

## Artifacts, interruption and build verification

The two runs write the handoff's `answer-prompt.txt`, `anonymous-answers.json`,
`blind-key.json`, `calls.jsonl` and `trial-run.json`; review writes
`fable-scores.json` and `astra-scores.json`. The completed `trial-run.json.files`
has exactly the handoff's eight hashes, including copies of the GPU receipt and
current trial window. Until both arms and both reviews exist, the artifact set is
PENDING and the acceptance scorer rejects it.

Coordinator-only `model-calls.jsonl` preserves raw chat responses/usage and HTTP
call timings, with the key redacted. `tool-attempts.jsonl`, `answer-attempts.jsonl`
and `answer-status.jsonl` retain dispatch, timeout, error and exhaustion evidence;
`review-calls.jsonl` and `review-run.json` retain exact review prompts, raw replies,
usage and budget state. Their hashes are retained separately in
`trial-run.json.audit_files`, keeping the required eight-file map exact.
Call start/completion events share an ID/sequence. The
required `calls.jsonl` contains one final record per actual tool invocation, with
consecutive zero-based sequence numbers per answer. Non-success records carry an
explicit status and expose no hits. Anonymous answer fields retain the exact
handoff shape; randomized IDs and answer order use the recorded seed, and answer
text strips arm/tool names. The private key has mode 0600.

An already attempted arm or review cannot be silently repeated. An interruption
leaves its files and attempt records for coordinator disposition. Do not delete
these records or reuse this output directory to replace an answer. The second arm
can be started separately if it has never been attempted and configuration/hashes
are unchanged. No fake reviewer outputs or automatic approval records are created
by production commands.

Build decisions: local protocol/code contracts are the grounding source; KB cite
null because build-only forbids embedding/model calls. Timeout units are monotonic
wall seconds and milliseconds, with timezone-aware UTC answer timestamps.
`test_parent_watchdog_kills_uninterruptible_tool_and_finishes_call_log` proves the
native-call deadline and recorded failure state. State/hash tests prove read-only
index integrity; paired-run tests prove matched configuration and visible refusal
of silent retries. Independent model review is deferred under the explicit
no-model-call constraint; fake review exercises the runner, not answer quality.

Offline verification, using only fakes for answer/reviewer models and query
encoding:

```sh
FP_PYTHON="$P5FD_PY" PYTHONDONTWRITEBYTECODE=1 "$P5FD_PY" -m pytest -q \
  tests/test_fp_trial_runner.py tests/test_fp_trial_tools.py \
  tests/test_fp_figures.py tests/test_fp_figure_failures.py \
  tests/test_fp_catalog.py
```

The fake OpenAI-compatible server uses an in-memory HTTP transport because this
build sandbox forbids binding listening sockets. Tests exercise real request
serialization/data URLs, real PDF/PNG decoding and read-only SQLite, plus fake
reviewer executables. The 48-answer/192-invocation fixture passes the actual
`score_figure_trial.check_trial` entry point used by `check_representation.py`,
including paired counts, citation support, artifact hashes and the fixed pass rule.

Final focused validation: **128 passed** (27 new runner/index cases and 101
existing figure/catalog cases), **25.73 seconds**, with five upstream
PyMuPDF/SWIG deprecation warnings. Log: `/private/tmp/p5fd-validation/tests.log`.
All eight changed/new source, test and runbook files passed syntax/whitespace
checks. No actual model call, live retrieval, probe, GPU job, main-checkout write
or project commit was made. The packet hash above was recomputed unchanged.

The unrelated `tests/test_fp_baseline.py` suite requires jsonschema **4.23.0**
under its frozen runtime gate; the required main-checkout interpreter currently
has **4.26.0**. An expanded run reached **127 passed / 60 blocked failures**, all
60 stopping at `changed baseline: validator.jsonschema` before their cases ran.
Neither the baseline pin nor the main environment was changed to bypass this
gate. The unchanged HEAD version of `baseline_runtime.py` independently reproduced
the identical failure. No locally cached 4.23.0 package was found. Run that suite separately after
its pinned runtime is available; it is not included in the focused command above.

## 2026-10-31 — P5Fr recovery change and next attempt

The coordinator approves this runner behavior change on Huy's delegation dated
2026-10-31. It changes the runner behavior tested by the original trial protocol;
the frozen questions, labels and limits remain the approved packet. Neither prior
attempt is rerun or relabeled. Their directories remain immutable evidence.

Outcome counts supplied in the P5Fr brief, without answer content:

| Attempt | Answer records | Complete | Budget exhausted | Other outcomes |
| --- | ---: | ---: | ---: | --- |
| `trial-p5fd-1` | Not supplied | Not supplied | Not supplied | Per-status counts not supplied; stopped on the now-fixed server setting |
| `trial-p5fd-2` (Gemma 4 12B) | 48 | 0 | 25 | 23 remaining; reported as mostly `error`, exact split not supplied |

These counts come from the coordinator's task brief, not a reread of either
protected trial directory. Exact missing counts await coordinator input.

Correctable tool refusals now return a short `role=tool` error reply so the model
can correct the call or answer from evidence already obtained. Every refused call
is retained in `calls.jsonl` as `budget_exhausted`, or `error` with its exception
name, with no returned evidence and no backend invocation. Successful recovery
ends as `complete`, preserving the answer and citations. Both arms use the same
loop. Limits remain 10 text hits, 10 image hits, 10 page reads, 12 figure reads,
60 seconds including decoding and 64 model requests. Clock/request ceilings and
infrastructure/final-JSON failures keep their existing statuses. The scorer skips
unsuccessful calls before enforcing tool availability on successful calls; refused
unknown tools or control figure searches therefore do not invalidate an answer.

2026-10-31 (P5Fs): If a final reply without tool calls fails `final_answer_json`
or the answer-shape checks, both arms now retain that assistant reply and append
a fixed user request to restate it as the required JSON without new facts or
citations beyond the evidence already shown. At most one repair request follows,
with no tools or generation parameters and a strict `response_format` JSON
schema allowing only `text` and `citations`; each citation requires the three
string identity fields and integer `page`, with no extra keys. The repair is
logged in `model-calls.jsonl`, consumes one of the same 64 requests and stays
inside the same 60-second question clock. Invalid repair replies remain `error`;
valid first replies need no repair. Downstream citation validation is unchanged,
and fake runs containing repair calls are accepted by the existing scorer.
Only fake endpoints were exercised; no model or bppc call was made. Verification
and findings are in [P5Fs-run.md](P5Fs-run.md).

The **next attempt must use `research/FP/units/P5F/trial-p5fd-3`**. Override the
historical example variable above before using the arm commands:

```sh
P5FD_OUT="$PWD/research/FP/units/P5F/trial-p5fd-3"
```

First exercise one unrelated practice question, in one named arm, through the
real answer loop and worker watchdog. The rehearsal directory is required, must
be empty and outside every trial directory, and must not use `--output-dir`.
Trial question text is refused, including case/whitespace/Unicode variants and
text embedded in a longer prompt. Probe and rehearsal are separate modes.

```sh
"$P5FD_PY" scripts/fp/run_figure_trial.py \
  --endpoint "$P5FD_ENDPOINT" --model "$P5FD_MODEL" --api-key-file "$P5FD_KEY" \
  --arm control \
  --rehearsal-question "Describe the visual evidence for a practice topic unrelated to the trial questions." \
  --rehearsal-dir /private/tmp/p5fr-rehearsal-20261031 \
  --text-qdrant-url http://127.0.0.1:6333 \
  --figure-state "$PWD/data/fp/trial-inputs/gpu-image-vectors.sqlite"
```

The same manifest/original-root/text-gate and index options as the real trial are
available. Rehearsal validates the frozen packet and real tool setup, without
creating a trial booking, trial attempt, blind key or anonymous trial answers.
It does not use the trial booking-window gate. It prints JSON with `status`,
`tool_counts` (attempt counts, including refusals), final `text` and `citations`;
it saves `rehearsal-result.json` and call/status audits only in the rehearsal
directory. Exit 0 requires `complete`; other outcomes exit 2. A rehearsal can
make real endpoint/retrieval calls when the coordinator runs it; **no live
rehearsal or model/bppc call was made in unit P5Fr**.

Build findings and offline verification are recorded in [P5Fr-run.md](P5Fr-run.md).
