# AB8 build and offline verification

Owner: coordinator. Workspace: `knowledge-base-wt/AB8`, branch `unit/fp-AB8`.
Status: offline implementation and verification; live execution blocked by the
generation-settings conflict described below. No live study, model call or bppc call.
Only synthetic questions, labels and gateway responses are used in this unit.
No real AB6 labels or graph output have been opened. Changes stay uncommitted.

## Authority and method

Read PLAN.md and APPROVAL.md in full. The user fixes Swift 1.5
(`swift-1.5-iq3_s`, Qwen), zero lookup losses, two prescribed reviewers,
one reconciliation and books only. The final freeze is approved by
**coordinator on Huy's delegation (2026-10-31)**, with
`human_reviewed_freeze: false`; this unit does not issue a real freeze.
The delegation evidence must retain both sentences verbatim.

Pattern: intrinsic-artifact gate. Coordinator-direct implementation and synthetic
verification honor the explicit prohibition on model calls, which also prevents
independent model review. The project knowledge search found the authoritative
local method in PLAN.md and AB0-report.md; no generic bootstrap implementation
is substituted. The full KB retrieval-service gate was not run because its
embedding/model path would violate this unit's fake-only constraint.
Crash/restart invariant: persist an attempt before effects and
never repeat it; the interrupted record becomes terminal or blocks grading.
Budget identity invariant: one operator-bound ID per question and arm, metered
by gateway metadata, with no backend/file route exposed to the model.

## Confirmed live blocker

Read pi-mind `packages/gateway/README.md`, tokenizer, server, budget-delivery
implementation, and `sandbox/agent/model_input.py` plus `relay.py` (code only).
`model_input.py` validates client function tools and rejects fetch/media routes.
`relay.py` removes `temperature`, `seed`, `max_tokens` and
`max_completion_tokens` before forwarding. The specified URL cannot currently
enforce temperature 0 and a 1,024-token output limit. Seed support is also not
established. Per the brief, that live path must stop; do not weaken the relay or
claim requested parameters are effective. The inspected gateway main release
also advertises graph operations as unavailable: the coordinator must supply the
accepted graph-enabled gateway pin and fixture receipts.

## Verification and handoff

Implemented `ab_freeze.py`, `ab_answers.py`, `ab_score.py`, `ab_analysis.py`,
`ab_check.py`, the read-only authority exporter `ab_audit.py`, shared disk
contracts `ab_study.py`, native reviewer wrapper `ab_reviewer.py`, frozen answer/scoring/reconciliation prompts and grade
schema, and `check-answer-benefit.sh`. The schema accepts only the two exact
approval identities; delegated approval requires both quotations and the false
human-review disclosure. The builder never approves a real freeze as Gary.

The answer engine is tested through injected fake model/gateway adapters. Its
CLI deliberately stops before network access under the current conflicting URL;
it does not yet wire private gateway bindings to the engine. This is a stopped
live integration, not a completed live runner. The builder also refuses a
configuration that leaves `live_settings_conflict` unresolved.

The scorer reserves tokens durably before each call, preserves raw/validated
records, locks every initial review before reconciliation, and never repeats a
reserved or completed call. A lost/invalid review blocks grading rather than
becoming a grade. Live scoring audits the sealed answer records, admission and
authority accounting before any reviewer invocation. `ab_reviewer.py` supplies the native transport for both
prescribed cloud CLIs, using AB2's existing tool-disable/config-isolation flags,
fresh temporary working directories, exact CLI version checks and nonpersistent
sessions. Tests inject fake CLI results; neither real reviewer CLI was invoked.
The parent kills the whole wrapper process group on timeout. The native wrapper
reserves before calls and detects usage overruns after provider completion;
provider-side hard token enforcement is **not established**. A coordinator-tested
hard-limit wrapper may be substituted and pinned if required to prevent rather
than detect a single-call overrun. A wrapper's returned isolation fields alone are not
independent proof: its code, settings, CLI version and acceptance receipts must
be pinned and tested by the coordinator before freezing.

The analysis uses precisely the 10,000 draws from Python Random(42), groups in
lexicographic order, question weights, order statistics 249 and 9749, one primary
48-item endpoint and a gross-loss lookup veto in both analyses. The disagreement
mask is applied last. It reports initial/final agreement, remaining categories,
failure IDs, category transitions and question IDs, group/class/medium views,
arm guesses and limitations. CLI analysis requires the same input audit as the
final check before calling validity passed. A valid result with no benefit is a
successful check; the direction of the result never controls the exit status.

The full synthetic check uses the actual freeze builder, answer engine, scorer,
authority export, analysis and checker, with fake transports and a temporary
SQLite authority. It reproduces a no-benefit result and rejects a changed result.
The shell CLI has no synthetic override and rejects that fictional admission.
The test-only Python injection cannot certify a live study.

Final focused verification: **61 AB8 tests passed in 17.98 seconds**:
`python3 -m pytest -q tests/test_fp_ab8.py`. The earlier compatibility command
`python3 -m pytest -q tests/test_fp_ab8.py tests/test_fp_ab.py` passed **67 tests**
(38 then-current AB8 cases plus 29 existing AB2 cases), before adding native
wrapper and additional failure/privacy cases. All subprocess model behavior in
those tests is fake. `validate_manifest.py --self-test`: **71 passed**, offline
synthetic metadata. Python compilation, shell syntax, strict Codex schema-subset
validation and `git diff --check` passed. Ruff found four unused imports; they
were removed and the focused lint was rerun. No tests or production files owned
by AB7 were edited. No commit, merge, push, live service/model/bppc call, real
label read or graph-output inspection was performed.
No approval of real snapshot availability, semantic labels, isolation or
chronology is fabricated. Independent model review is deferred under the user's
explicit no-model-call instruction; these are coordinator-authored tests.

## Inputs the coordinator must prepare

`--configuration` is sanitized JSON with the frozen `protocol`, both OpenAI
function-tool schema lists in `tools.control` / `tools.treatment`, identical
ordinary definitions, `answer_instructions` equal to `ab8/answer.txt`,
`memory_writes: false`, `image_reads: 0`, `hyde_passage: ""`, and
`snapshots` with `source_snapshot`, `index_snapshot`, `graph_snapshot` and
`privacy_scope`. Python must match the executing three-part version. Preserve
the checked curator/checker lane assets and CLI versions. Each answer-reviewer
lane lists score.txt then reconcile.txt and grade.schema.json with exact local
hashes/lengths. Supply `reviewer_transports[lane]` with `argv` (an argument array,
never a shell string), prescribed `model_id`, `isolation_accepted: true` and
`timeout_seconds`, plus `cli_version` equal to its frozen lane version, backed
by independently tested wrapper/policy artifacts. The live checker reproduces
the prescribed native command, parsed CLI JSON and token usage from raw output.
For the supplied native wrapper, argv is `[<pinned-python>,
<absolute-AB8-root>/scripts/fp/ab_reviewer.py, "--lane", <lane>,
"--cli-version", <exact-frozen-cli-version>, "--timeout", "1800"]`; use a parent
timeout of at least 1845 seconds to include the version check and teardown.
Do not set `live_settings_conflict: false` unless the effective settings conflict
has actually been resolved and approved before any answer.

The four pin arguments are JSON inventories with nonempty `files` arrays of
`{path, sha256, bytes}`. Paths are relative to the inventory's directory.
Dependencies are copied locally under `pins/<role>/`. Include source originals,
revisions, catalog storage, baseline search/query-embedding/reranker configuration,
checkpoint/runtime/chat template, accepted gateway implementation/tokenizer/relay,
adapter and reviewer wrapper/policy files, and original fixture receipts.
Mutable path strings are insufficient. The graph inventory additionally has
`acceptance` exactly `{known_present_cases:12, false_absences:0,
incomplete_cases:12, correct_unknowns:12, invalid_locators:0,
silent_truncation:false}`; the original receipt must be a hashed dependency.
The builder retains the entire checked folder, including originals, scope ledger,
requirements, label checks, author originals and resolution logs. It does not
infer semantic acceptance from a model score or inspect a graph to author gold.

Runtime artifacts outside the freeze include an admission receipt with the
manifest digest, delegated provenance, timestamp after registration, effective
settings, pinned preflight/isolation receipts in `proof_inventory`, and the
capability outcomes required by `ab_check.audit_inputs`. Actual gateway authority
rows are exported read-only from `reads.sqlite`; all study deliveries must match
the rendered hashes and charges, including consumed-but-lost deliveries. Missing
accounting fails the check. Sealing follows that export, before scoring.

## Live sequence for the coordinator — blocked at the settings conflict

There is **no runnable live study under the currently inspected relay**. Do not
change the method or weaken it to make the sequence pass. Resolve and approve
the generation policy first, finish the stopped live binding/preflight integration
in `ab_answers.py`, and validate actual reviewer isolation/token enforcement.
The commands below fix the interface and order for that later execution; the
current answer command exits 1 before any model/key/network access. They have
not been run against study data by AB8.

Set `AB8_CHECKED` to the complete AB7 checked-label folder and `AB8_PACKET` to
the coordinator's sanitized pin/configuration folder. Set `AB8_MODEL_URL`,
`AB8_MODEL_KEY_FILE`, `AB8_GATEWAY_BINDINGS`, `AB8_GATEWAY_DB` and
`AB8_ADMISSION` to the later private model route/key, unique operator-bound
gateway client map, authority database and accepted admission receipt. Every
client must have its own active_budget `{id, cap:6000}`; request metadata only
selects that existing ID. None of these private files belongs in the freeze.

```sh
cd /Users/GaryT/Documents/Work/tools/knowledge-base-wt/AB8
AB8_RUN=data/fp/ab8/live-2026-10-31
AB8_FREEZE=freezes/answer-benefit-2026-10-31
AB8_MANIFEST="$AB8_FREEZE/manifest.json"
python3 research/FP/answer-benefit/validate_manifest.py --self-test
python3 scripts/fp/ab_freeze.py build \
  --checked "$AB8_CHECKED" --configuration "$AB8_PACKET/configuration.json" \
  --source-snapshot "$AB8_PACKET/source/inventory.json" \
  --baseline "$AB8_PACKET/baseline/inventory.json" \
  --graph-snapshot "$AB8_PACKET/graph/inventory.json" \
  --gateway-contract "$AB8_PACKET/gateway/inventory.json" --output "$AB8_FREEZE"
AB8_DIGEST="$(python3 -c 'import hashlib,pathlib,sys; print(hashlib.sha256(pathlib.Path(sys.argv[1]).read_bytes()).hexdigest())' "$AB8_MANIFEST")"
python3 scripts/fp/ab_freeze.py register --manifest "$AB8_MANIFEST" \
  --expected-sha256 "$AB8_DIGEST" --receipt "$AB8_RUN/registration.json"
python3 research/FP/answer-benefit/validate_manifest.py "$AB8_MANIFEST" \
  --expected-sha256 "$AB8_DIGEST"
python3 scripts/fp/ab_answers.py --manifest "$AB8_MANIFEST" \
  --expected-sha256 "$AB8_DIGEST" --receipt "$AB8_RUN/registration.json" \
  --model-url "$AB8_MODEL_URL" --model-key-file "$AB8_MODEL_KEY_FILE" \
  --gateway-bindings "$AB8_GATEWAY_BINDINGS" --output "$AB8_RUN/answers"
# STOP HERE with the current code/relay. The following requires the resolved live integration.
python3 scripts/fp/ab_audit.py --manifest "$AB8_MANIFEST" \
  --expected-sha256 "$AB8_DIGEST" --answers "$AB8_RUN/answers" \
  --database "$AB8_GATEWAY_DB" --admission "$AB8_ADMISSION"
python3 scripts/fp/ab_score.py --manifest "$AB8_MANIFEST" \
  --expected-sha256 "$AB8_DIGEST" --receipt "$AB8_RUN/registration.json" \
  --answers "$AB8_RUN/answers" --output "$AB8_RUN/scoring" --max-tokens 32000000 \
  --call-ceiling 120000
# Review the printed estimate before explicitly invoking the coordinator's live window.
python3 scripts/fp/ab_score.py --manifest "$AB8_MANIFEST" \
  --expected-sha256 "$AB8_DIGEST" --receipt "$AB8_RUN/registration.json" \
  --answers "$AB8_RUN/answers" --output "$AB8_RUN/scoring" --max-tokens 32000000 \
  --call-ceiling 120000 --execute
python3 scripts/fp/ab_analysis.py --manifest "$AB8_MANIFEST" \
  --expected-sha256 "$AB8_DIGEST" --receipt "$AB8_RUN/registration.json" \
  --answers "$AB8_RUN/answers" --scoring "$AB8_RUN/scoring" --output "$AB8_RUN/result.json"
bash scripts/fp/check-answer-benefit.sh --manifest "$AB8_MANIFEST" \
  --expected-sha256 "$AB8_DIGEST" --receipt "$AB8_RUN/registration.json" \
  --answers "$AB8_RUN/answers" --scoring "$AB8_RUN/scoring" --result "$AB8_RUN/result.json"
```

Use `set -e` in an unattended coordinator script so the intentionally failing
answer command cannot fall through to later steps. Do not overwrite a registered
freeze or raise a locked scoring cap to salvage a result. Reusing commands skips
completed records; an interrupted review reservation blocks, never repeats.

## Planning estimates and their methods

Answers: reserve **32 hours plus operator/setup/audit overhead** for 192 sequential
attempts at the 600-second maximum. A mean of 2–5 minutes would take 6.4–16 hours,
but those are scenarios, not measured Swift throughput. AB8 measured no bppc rate.
Estimate by `192 × mean elapsed seconds / 3600`; timeout-bound study work is
`192 × 600 / 3600 = 32` hours. No concurrency or automatic retries are assumed.

Scoring: **384 initial calls, at most 384 reconciliation calls**. The executable
estimator sums the actual blind-prompt UTF-8 byte lengths, divides by 3.5, and
adds 2,048 output tokens/call; worst case repeats every call and adds two 2,048
token note/grade reserves per reconciliation. With 20–60 KB packets this is about
**3.0–7.4 million initial tokens, 7.6–16.3 million worst case**, before unmeasured
CLI/system/reasoning overhead. The project-reported AB2 proxy of 33,000 total
tokens/call instead gives **12.672 million initial / 25.344 million for 768
calls**. That observation is not a measured Astra scoring rate. The command uses
a **32 million total cap** with 120,000 reserved before each call; the accepted
wrapper must enforce its ceiling. Overrun/unknown usage invalidates grading.
The real packet estimate must be printed before the first live scoring call;
AB8 cannot compute it without opening the protected real labels.

## Requirements not met or not established live

1. Effective temperature 0, optional seed 42, output cap 1,024 through the stated
   URL: contradicted by the relay. No live answers or final real freeze issued.
   The CLI binding, native-tokenizer hook, gateway initialization and preflight
   admission integration are deliberately stopped at that conflict.
2. Real active-budget binding, all-route/no-bypass proof, gateway renderer and
   exact tiktoken accounting, native full-context/no-clipping verification, memory
   and backend isolation: tested with fakes only. `synthetic_preflight` covers
   cumulative calls, missing selector, wrong selector, adapter bypass rejection
   and both context requests, but does not itself prove a real sandbox, complete
   route matrix or gateway exhaustion. Tests exercise exhaustion separately.
3. Accepted graph-enabled gateway, real source/index/model/checkpoint/chat-template
   pins, common-text eligibility, held-out groups and graph/C078 fixture receipts:
   not inspected or accepted by AB8. The inspected main gateway advertises graph
   unavailability. Inventory hashes alone do not establish semantic acceptance.
4. Actual Fable 5.1 / Codex Astra fresh cloud CLI execution, provider-default
   settings/revision drift, provider-side hard total-token enforcement and sandbox
   denial of mapping/other-lane access: require live acceptance of the supplied
   native wrapper or a stronger pinned replacement. The supplied wrapper detects
   an overrun and stops further calls; it cannot promise an unmeasured provider
   will never exceed a reservation on its final call. No real wrapper receipt or
   reviewer-call result was fabricated.
5. Live chronology/registration, full real authority delivery audit, the 192
   answers and 384 initial grades plus required regrades, and the final live
   decision/check: cannot exist before the live blockers are resolved. The check
   validates retained logs/pins and fails absent proofs; it cannot independently
   establish external approval identity or provider internals from JSON flags.
6. Independent code/model review: not run, honoring the no-model-call constraint.
   The tests and local review here are not represented as independent review.
