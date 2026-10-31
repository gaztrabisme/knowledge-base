# AB9 live wiring — build record

Owner: coordinator. Worktree: `knowledge-base-wt/AB8`, branch `unit/fp-AB8`.
Implementation complete, fake verification recorded below; no live acceptance claimed. No model/bppc calls, real labels,
graph output, commit, merge or push. Synthetic fixtures only.

Pattern: coordinator-direct under the user's no-model-call constraint; independent
agent review is deferred for that reason. The local method is PLAN.md,
APPROVAL.md and AB8-run.md. No model-backed KB search is permitted in this unit.

## Key decisions and invariants

- Authorization: one private client and active 6,000-token budget per question/arm;
  control cannot list or dispatch graph tools. Proving tests: AB9 real gateway
  loopback fixture and private binding validation.
- Effects/recovery: reserve each attempt before its first model request; interrupted
  attempts become terminal crashes. Session cutoffs preserve the frozen schedule,
  never retry or skip an unfinished reservation. Proving test: split/resumed schedule.
- Units: visible answer tokens use the pinned model tokenizer, evidence uses the
  gateway's pinned tiktoken renderer, reasoning uses elapsed time (600 seconds).
  Proving test: streaming output cancellation and cumulative visible accounting.
- Engine sources inspected: the coordinator's `strata-serve` scratch copy. Config
  sampling supports seed 42. Merge is config, shared Chat settings, request non-null
  values. `/props` reports the merged defaults, including seed and n_predict.
  No config sampling output-token default exists; absent request max uses context.
- The scratch copy's *engine relay* preserves sampling, while pi-mind's *agent
  relay* removes it. Both remain unchanged. The runner omits these request fields.
- Gateway read at pi-mind commit `ba27fa1a40805deb5df3d5d5a1398a3e3693aa87`:
  configurable index pin, graph bridge read-only, exact per-client allow-lists.

## Delivered behavior

`ab_answers.py` now starts the pinned AB9 authority or connects with
`--connect-gateway` in the driver (omit `--start-gateway` on the Python CLI).
`ab_gateway_authority.mjs` uses the accepted gateway's own `ReadStore.openBudget`
to allocate all 194 client budgets (192 study, two preflight) before serving.
Existing budgets are verified, never reset. This also covers answers that make
zero tool calls. Private authority configuration, launch, routes and mapping are
hash-bound to the public configuration; session admission checks actual files,
commits and virgin budgets for unstarted attempts. MCP initialization precedes
each client's first use. No administration or backend route becomes a model tool.

Preflight checks both advertised schema lists, renderer/cumulative accounting,
omitted selector, wrong selector, adapter bypass, all five direct control graph
denials, graph readiness, both native contexts and two identical synthetic relay
requests. It writes `answers/admission.json`, including full probe outputs,
effective `/props`, config digest, seed, visible cap and reasoning time limit.
It requires the coordinator's independently accepted sandbox/reviewer isolation
receipt. An interrupted/failed initial preflight blocks that output directory;
inspect it before preparing a new study, without deleting evidence to hide it.
Normal later sessions reuse admission, check effective settings/pins/budgets again,
and append session start/end records. A model attempt is never retried.

`ab_prepare.py` writes four self-contained pin inventories, sanitized configuration,
frozen native tokenizer/source closure, native reviewer transports with versions
read using only `claude --version` / `codex --version`, and an engine-switch bundle.
It preserves historical curator/checker asset/version pins; CLI drift across roles
is rejected instead of rewriting history. It hashes the coordinator-supplied
checkpoint inventory and copies it; it makes no claim to have independently read
the remote checkpoint. The coordinator supplies that inventory's provenance.
The checked folder's questions and check summary are read by preparation; labels
are first read by the existing freeze builder in the coordinator's live workflow.
Preparation runs the native encoder without an engine to retain both synthetic
capacity proofs before freeze, using the declared --max-context. Admission checks
them again against the actual server context; every study request is checked too.

The output cap is cumulative visible assistant text across turns. Full provider
usage and reasoning text are retained separately when supplied; cancellation can
leave final provider usage absent. The terminal records the visible-token basis,
no reasoning-token limit, 600-second reasoning/attempt time limit and observed
monotonic elapsed seconds. Native total completion tokens are not misreported as
visible answer tokens. `output_cap_reached` is a terminal failure in both analyses.
The checker re-encodes delivered text and complete native prompts and reproduces
the new receipt policy; it does not require the false legacy claim that the relay
preserves request generation settings. Legacy AB8 synthetic fixtures still work.

The driver uses `set -euo pipefail`. It stops after a paused answer session and
cannot fall through to export/scoring. It skips completed answers, audits/seals
them, prints the scoring estimate, executes the two pinned reviewer transports,
then analyzes and checks. It never raises a scoring cap on resume. An incomplete
review reservation remains a hard stop under AB8's no-repeat policy.

## Coordinator input contract

Choose an existing Python environment containing **tiktoken 0.14.0**, Jinja2,
regex and the manifest dependencies (jsonschema, attrs, jsonschema-specifications,
referencing, rpds-py); put that environment's `python3` on PATH for all commands.
Node is pinned at freeze too (this build used v24.16.0). No dependency install or
real CLI version command was run in this unit. The developer Python here lacks
tiktoken; tests inject its version/counter. The gateway's existing interpreter
was inspected with `-B`: its tiktoken metadata is 0.14.0, without a model import.

Named paths below are coordinator inputs, not values inferred from this unit:

- `AB9_CHECKED`: complete accepted checked-label folder, outside prohibited AB6
  label paths. `AB9_PI_ROOT` / `AB9_PI_COMMIT`: accepted pi-mind checkout and full
  commit (observed `ba27fa1a40805deb5df3d5d5a1398a3e3693aa87`). `AB9_KB_ROOT` /
  `AB9_KB_COMMIT`: accepted KB runtime checkout/full commit, read-only to preparation.
- `AB9_GRAPH_DB` and `AB9_GRAPH_RECEIPT`: accepted graph database and JSON with
  `snapshot`, `database_sha256`, and `acceptance` exactly
  `{known_present_cases:12,false_absences:0,incomplete_cases:12,correct_unknowns:12,
  invalid_locators:0,silent_truncation:false}`. Extra original receipt fields remain.
  The database is copied/hashed as opaque bytes; no graph query authors labels.
- `AB9_ENGINE_CONFIG`: the normal engine JSON copy; `AB9_ENGINE_ROOT`: the **full
  pinned Strata source checkout**, with `serve/server.py`, all Python/frontend
  dependencies and `tools/strata_tokenizer.py`; `AB9_TOKENIZER`: matching directory
  with vocab.json, merges.txt, token_type.json, chat_template.jinja. The supplied
  scratch excerpt establishes sampling behavior but lacks the full frontend and
  tokenizer implementation. It cannot stand in for this runtime input.
- `AB9_CHECKPOINT_HASHES`: coordinator-generated JSON `files` array with checkpoint
  paths, SHA-256 and byte lengths, plus retained build/provenance metadata.
- `AB9_INPUTS`: JSON described next; `AB9_PACKET` and `AB9_PRIVATE`: **disjoint**
  new output directories. `AB9_PRIVATE` contains the 194 mode-0600 key files,
  gateway.json, bindings.json and authority state. Never put it inside a freeze.

`AB9_INPUTS` has these fields (paths to dependencies are absolute):

```text
configuration: AB8 configuration candidate with complete protocol/model provenance,
  reviewer historical lane/asset records, snapshots, model_route (approved relay URL),
  and exact tools.control/treatment
pin_inputs.source_snapshot: [{path: /read-only/original-or-catalog, name: relative-copy-name}, ...]
pin_inputs.baseline: [{path: /read-only/v10-index-or-search-dependency, name: relative-copy-name}, ...]
isolation_acceptance: /coordinator/accepted-isolation.json
engine_status_argv: ["ssh","bppc","docker","exec","pi-mind-s1-engine",
  "/opt/venv/bin/python","/opt/ab9/engine-status.py"]
gateway: {source_root, catalog_db, catalog_records, source_owner, source_project,
  python, port, kb:{command,args,cwd?,env?}, release_id?, source_scopes?}
```

The configuration candidate is the explicit AB8 input contract in AB8-run.md,
not a manifest or an invented approval. Tool lists must be the gateway's exact
OpenAI function schemas, including their order. Ordinary definitions must match
across arms. Snapshot IDs must be actual accepted values; index must name
`developer_knowledge_v10` (v11 rejected). Source/baseline lists must enumerate
originals, catalog/storage, index bytes/revisions, query embedding/reranker,
chat/build locks and their dependencies. Include v10 settings and checkpoint
provenance, not just mutable paths. Preparation adds runtime gateway/contracts,
relay, graph-library and engine/tokenizer dependencies automatically.

`accepted-isolation.json` must have true `sandbox_isolation`, `reviewer_isolation`,
`no_bypass`, and a verified `files` inventory of the tested wrapper/policies and
receipts relative to its directory. This is an operator acceptance record, not
generated proof. The native reviewer wrapper detects token overruns after a call;
provider-side prevention of a final single-call overrun is not established by
this unit. Any required stronger wrapper/ceiling needs coordinator acceptance.

## Exact coordinator sequence (not executed here)

Append `amendment-AB9.md` to PLAN.md **before freeze** as requested by the brief.
Use agreed source/model/isolation inputs; review the resulting packet under the
existing delegated approval, with `human_reviewed_freeze: false`.

```sh
cd /Users/GaryT/Documents/Work/tools/knowledge-base-wt/AB8
python3 scripts/fp/ab_prepare.py \
  --inputs "$AB9_INPUTS" --checked "$AB9_CHECKED" \
  --output "$AB9_PACKET" --private "$AB9_PRIVATE" \
  --pi-root "$AB9_PI_ROOT" --pi-mind-commit "$AB9_PI_COMMIT" \
  --kb-root "$AB9_KB_ROOT" --kb-commit "$AB9_KB_COMMIT" \
  --graph-database "$AB9_GRAPH_DB" --graph-receipt "$AB9_GRAPH_RECEIPT" \
  --engine-config "$AB9_ENGINE_CONFIG" --engine-root "$AB9_ENGINE_ROOT" \
  --tokenizer "$AB9_TOKENIZER" --checkpoint-hashes "$AB9_CHECKPOINT_HASHES"
```

For the inspected normal engine config, the exact study file is also delivered
at `ab9/engine-ab12.json`. The preparation bundle is authoritative for its frozen
hash. It changes **only** sampling to temperature 0, top_p 1, top_k 1, seed 42.
The additional compose file binds it read-only at `/opt/sandbox/engine-ab12.json`
and changes only the engine command/config mounts; normal engine.json is untouched.
`start-ab12.sh` is the accepted start.sh with only the extra compose override
inserted. It retains GPU vacancy checks, disconnected/paused initial start,
firewall policies, GPU 0, read-only mounts, capability restrictions and cleanup.
It includes compose.gpu.yaml through the original `--gpu-window` branch.

```sh
# Mac, before the agreed GPU window:
scp "$AB9_PACKET/runtime/engine-ab12.json" "$AB9_PACKET/runtime/compose.ab12.yaml" \
  "$AB9_PACKET/runtime/start-ab12.sh" "$AB9_PACKET/runtime/engine-status.py" \
  bppc:pi-mind-sandbox/
# Coordinator only, during that window; use the accepted S1 deployment:
ssh bppc 'cd ~/pi-mind-sandbox && bash stop.sh && bash start-ab12.sh --gpu-window'
ssh bppc docker exec pi-mind-s1-engine /opt/venv/bin/python /opt/ab9/engine-status.py

# Mac. The URL is the existing agent-relay route, not a direct engine bypass.
# Its key file stays outside AB9_PACKET and the freeze.
AB9_FREEZE=freezes/answer-benefit-2026-10-31-ab9
AB9_RUN=data/fp/ab9/live-2026-10-31
bash scripts/fp/ab_run_study.sh \
  --packet "$AB9_PACKET" --private "$AB9_PRIVATE" --checked "$AB9_CHECKED" \
  --freeze "$AB9_FREEZE" --run "$AB9_RUN" \
  --model-url "$AB9_MODEL_URL" --model-key-file "$AB9_MODEL_KEY_FILE" --until 20:50
```

Run the **same driver command** in subsequent agreed daytime windows. Local time
must be Asia/Ho_Chi_Minh; `--until` never rolls an expired time to tomorrow, and
rejects times after 20:50. Use an earlier deadline to leave additional setup/
shutdown margin. The 20:50 latest start cutoff reserves the 600-second attempt
bound before 21:00; cancellation propagation through real relays must be checked
in live acceptance. The runner bounds retained text and its connection lifetime,
not an unmeasured guarantee about downstream GPU cancellation latency.

If using an already running authority, start it with the exact `start_argv` from
private bindings (the AB9 launcher) and add `--connect-gateway` to the driver.
The driver exports `AB9_PRIVATE/authority/reads.sqlite` read-only after all answers.
No graph tool is available to control clients even when called directly by name.

```sh
# Quiet the study stack at the end of the window, before 21:00:
ssh bppc 'cd ~/pi-mind-sandbox && bash stop.sh'
# Return to the untouched normal config in the NEXT agreed GPU window:
ssh bppc 'cd ~/pi-mind-sandbox && bash start.sh --gpu-window'
# Or switch directly back during an agreed window:
ssh bppc 'cd ~/pi-mind-sandbox && bash stop.sh && bash start.sh --gpu-window'
```

No command above was sent to bppc by this unit. The normal launcher/config and
relay/compose sources in pi-mind were read only. No deployment policy was weakened.

## Verification and remaining live evidence

The full fake live-entry test uses actual preparation, freeze/registration, live
orchestration, 194 allocated private identities/budgets, preflight, 192 sequential
answers, resume, read-only authority export, sealing and answer audit. All engine,
gateway and status transports in that orchestration are explicit fakes. Separate
tests use the actual gateway server/SDK with a synthetic catalog/KB on loopback,
and a fake HTTP engine behind a parameter-stripping relay.

This sandbox denies loopback `bind/listen` with EPERM. Two named tests skip for
that reason; the always-running in-memory fake relay/cap tests still exercise
the stream contract. Coordinator rerun, requiring no model or bppc:

```sh
python3 -m pytest -q tests/test_fp_ab9.py \
  -k 'real_gateway_loopback or fake_engine_via_parameter_stripping_relay'
```

Actual accepted snapshot bytes, graph receipt provenance, label semantics,
full native encoder imports/template parity, real relay preflight, real CLI
versions/isolation, remote checkpoint hashes and cancellation propagation remain
coordinator-run evidence. No JSON flag generated in this fake-only unit certifies
those external facts. Preparation requires the full engine source and tokenizer
closure because the supplied scratch directory is an excerpt. Independent model
code review was not run under the explicit no-model-call constraint. Manual local
review found and fixed missing zero-read budget rows and an unconstrained private
launcher/identity mapping; new tests bind those cases.

## Estimates and measurement methods

No Swift throughput, bppc latency or live reviewer rate was measured. The answer
upper-bound scenario remains **192 × 600 / 3600 = 32 hours**, plus preflight,
setup, session shutdown and audits. Two preflight calls can each use up to 600
seconds, limited further by that day's stop time. At assumed means of 2–5 minutes,
answers would take 6.4–16 hours; these are arithmetic scenarios, not observations.
Day count is `ceiling(remaining sequential hours / booked usable daytime hours)`.
Local native encoding, file hashing and operator status SSH add unmeasured cost.

Scoring remains **384 initial / at most 384 reconciliation calls**. The driver
prints AB8's byte-based estimate before execution: UTF-8 prompt bytes / 3.5 plus
2,048 output tokens per call; worst case repeats all initial calls with peer-note
reserves. The cap is 32,000,000 total with 120,000 reserved per call, never raised
on resume. Actual large-packet estimates require the coordinator's real frozen
labels and are intentionally not computed here. AB8-run.md retains the earlier
scenario arithmetic and provider-limit caveat.

## Final verification record

- Final focused command: `python3 -m pytest -q tests/test_fp_ab8.py tests/test_fp_ab9.py`:
  **108 passed, 2 skipped in 27.65 seconds** (61 AB8, 47 passing AB9 cases and
  the two named socket skips). The last added regression proves MCP initialization
  and tool delivery share the remaining attempt deadline instead of resetting it.
- Broader compatibility command before that final handshake tightening:
  `python3 -m pytest -q tests/test_fp_ab8.py tests/test_fp_ab9.py tests/test_fp_ab.py`:
  **136 passed, 2 skipped in 137.89 seconds**, including all 29 existing AB2 cases.
  The final focused rerun above includes the deadline fix and its additional case.
- `python3 research/FP/answer-benefit/validate_manifest.py --self-test`:
  **71 offline synthetic checks passed**. No real manifest was approved/registered.
- Ruff on all touched Python modules/new tests, Python compilation, both Node
  syntax checks, driver/engine-launcher shell syntax and `git diff --check` passed.
- Synthetic freeze inspection searched every frozen file for all **194 generated
  private key values** and found none. Both private configuration hashes, all four
  inventories and reviewer transport/version pins are verified in the tests.
- The engine sampler test executes only extracted config-validation and sampling
  serialization functions from the supplied server.py, with unrelated projection/
  bias helpers faked. It proves config seed 42 is accepted and emitted to the
  engine protocol, without constructing an engine or generating a token.
- The full fake live-entry path reproduced admission, all 192 zero-read answers,
  resume without another model attempt, authority export, seal and answer audit.
  Other tests cover cumulative output across tool turns, stream close/cancel,
  reasoning exclusion/deadline, visible/reasoning repeat mismatch, policy/identity/
  route/graph-byte drift, pre-freeze native checks and driver fail-fast/pause.

All changes remain **uncommitted** in the requested AB8 worktree. No model or
bppc call, actual AB6 label read, graph-output inspection, commit, merge or push
was performed. Main knowledge-base, AB1 and pi-mind were not written.
