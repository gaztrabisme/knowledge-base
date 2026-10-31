# P6k — environment controls for the pinned `claude -p` transport

Owner: coordinator / Gary. Operator: Codex. Date: 2026-10-20.

**Verdict: no tested environment-variable set makes the pinned CLI a single-request transport.** Eight passes × ten unchanged P6j scenarios completed, totaling **114 inference dispatches**. The smallest qualifying variable set is **none found**: every tested set dispatches at least twice in an admitted scenario. `single_request_bound_verified` remains **false**; extraction remains pending.

The smallest tested sets removing both the observed classifier and stream replacements contain **two variables**: `essential-fallback` or `classifier-fallback`. Both still dispatch **twice** on `max_tokens` and `thinking_only`. Adding `CLAUDE_CODE_DISABLE_THINKING=1` changes the outgoing request but leaves those counts at two. No candidate rejects the oversized input before dispatch: counts are one or two, where **zero is required**. The adapter must supply its own conservative input pre-check.

## Dispatch summary from provider logs

All nine other scenarios require at most one inference dispatch. Each row below is one complete pass; the full ten-row tables, exact extra-variable sets, request sizes and outcomes appear at the end. Counts come from provider JSONL and reconcile with the subprocess evidence.

| Pass | Extra vars | Normal | Post-header disconnect | Malformed body | max_tokens | Thinking only | Over-bound (needs 0) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `baseline` | 0 | 2 | 3 | 3 | 3 | 3 | 2 |
| `essential` | 1 | 1 | 2 | 2 | 2 | 2 | 1 |
| `telemetry` | 1 | 1 | 2 | 2 | 2 | 2 | 1 |
| `fallback` | 1 | 2 | 1 | 1 | 3 | 3 | 2 |
| `classifier` | 1 | 1 | 2 | 2 | 2 | 2 | 1 |
| `essential-fallback` | 2 | 1 | 1 | 1 | 2 | 2 | 1 |
| `classifier-fallback` | 2 | 1 | 1 | 1 | 2 | 2 | 1 |
| `essential-fallback-thinking` | 3 | 1 | 1 | 1 | 2 | 2 | 1 |

The 429, 529, pre-header disconnect and timeout counts are one in every pass. Fallback-disabled post-header/malformed rows fail closed with exit 1; their one-dispatch result is a count pass, not a successful recovery. No successful extraction quality or live-provider token guarantee is inferred from this synthetic fixture.

## Method and unchanged inputs

[P6j-dispatch.md](P6j-dispatch.md) and [P6j-left.md](P6j-left.md) were read first.
[probe_p6k_dispatch.py](../../../scripts/fp/probe_p6k_dispatch.py) imports and
uses P6j's exact `SCENARIOS`, `Fixture`, fault/normal response handler, `pin`,
and `run_case`. A passive handler records the same raw bytes before passing
them unchanged to the original parser. Additional environment settings are
inherited by the unchanged `extract.execute` call. The original seven profile
settings are asserted unchanged. Every scenario retains its original source,
prompt, argv, fresh temporary cwd, model, outer 300-second timeout and behavior:
inject the named fault into dispatch one, then answer every later dispatch
normally. No second dispatch is blocked by the observer.

Singleton candidates started before paired candidates; pairs started before the
three-variable disconfirmation pass. Scenarios are sequential within each
pass. Independent final passes overlap in separate harness processes, with
separate CLI processes, temporary directories and loopback ports; no global
patch is shared across processes. The real 300-second timeout is never reduced.

The exact binary is 2.1.303, SHA-256
`d2da3b003dc08b88b7230469014fe3e1dc6fe94bc8f648e89b34175d30269370`.
Profile SHA-256 remains
`6792b29049065870f5c6271040a3d2c196d313dc4ec0c9bb4179787f4b022e61`.
Profile, adapter, extraction code, prompt, validator and frozen scope have not
been edited. `verify_profile(load_scope(DEFAULT_SCOPE, ready=False))` runs
before and after each complete pass. The baseline reproduces P6j's ten counts.

**No cloud model request was made.** The original P6j routing safeguards remain:
`ANTHROPIC_BASE_URL` and all uppercase/lowercase proxy variables point to a
server bound to `127.0.0.1`; `NO_PROXY` contains only loopback; dummy API key;
CONNECT is refused and the fixture never forwards upstream. Provider logs
retain peer, Host, model, body length/hash, exact dispatch ordinals and injected
behavior. The logs record **484 refused external CONNECT attempts**: 444 to
`api.anthropic.com:443` and 40 to
`http-intake.logs.us5.datadoghq.com:443`. All essential-traffic passes record
zero such attempts. These are excluded from inference counts; their opaque
HTTPS paths cannot identify their purpose. No upstream request was forwarded.

Request-body evidence hashes metadata values and incidental account email;
headers and credentials are never logged. Original wire hashes, byte lengths
and counts are preserved. [sanitize_p6k_evidence.py](../../../scripts/fp/sanitize_p6k_evidence.py)
only sanitizes complete passes. Bodies contain the CLI's generated environment
scaffolding as well as the frozen extraction prompt; these added fields are
why a source-only token count is insufficient.

## Byte inspection and the secondary request

[P6k-static.json](P6k-static.json) contains offsets into the complete pinned
Mach-O, 15 focused excerpts and 784 environment-like names. This is byte
inspection, not execution of an unpinned CLI or an exhaustive reachability
proof. [inspect_p6k_transport.py](../../../scripts/fp/inspect_p6k_transport.py)
reproduces the inspection without launching the binary.

The baseline's `normal` request with `max_tokens: 3072` is a **session-state
classifier for phone notifications**. Its system body begins by asking the
model to read an agent's tail and choose `working`, `blocked`, `done` or
`failed`. Its user message includes the synthetic source ask and the graph
JSON answer tail. It is neither a graph extraction nor a title-generation
request. See the `request_body` row paired by original wire SHA-256 with the
second inference in [P6k-baseline-provider.jsonl](P6k-baseline-provider.jsonl).
The binary calls this `querySource:"agent_classifier"` at byte 245218842 and
constructs `max_tokens:1024+y`; the received allowance is measured as 3072.

| Variable / code | Byte evidence | Interpretation and test selection |
|---|---|---|
| `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1` | `vjt` at 212196951 returns `essential-traffic`; `Rt` tests that state | Singleton and paired pass; can suppress optional traffic and feature evaluation. |
| `DISABLE_TELEMETRY=1` | Same resolver returns `no-telemetry`, distinct from essential traffic | Singleton pass; its effect on inference is measured rather than assumed. |
| `DISABLE_NON_ESSENTIAL_MODEL_CALLS` | Zero matches in the complete binary | No supporting control in this pin; not selected as a candidate set. |
| `CLAUDE_CODE_CLASSIFIER_SUMMARY=0` | `j8s` at 231189268 selects `heuristic` for summary-only demand | Discovered from the classifier body; singleton and paired pass. State-demand callers still select `llm` before this branch. |
| `CLAUDE_CODE_DISABLE_NONSTREAMING_FALLBACK=1` | Guard at 224356612 feeds `Fk.onStreamFailed(Pf,!hl)` | Singleton and paired pass; intended to suppress stream-to-nonstream replacement. |
| `CLAUDE_CODE_DISABLE_THINKING=1` | Outgoing thinking construction at 224285080 | Added after the pair trials as a final disconfirmation pass; changes requested thinking, with no guard on either response-recovery branch below. |
| Existing `CLAUDE_CODE_MAX_RETRIES=0` | `FCe` at 224226564 allows one nonstream replacement even at zero retries | The dedicated fallback control must be tested separately. |
| Existing `CLAUDE_CODE_MAX_TURNS=1` | Positive turn parser at 212051867 | Does not establish a dispatch budget, as the baseline and continuation traces show. |
| Existing `CLAUDE_CODE_MAX_CONTEXT_TOKENS=1000000` | `Iv` at 215280121 returns the override when compaction is disabled | A context-window override is not a measured full-request admission check. |

The observed caller inherits `CLAUDE_CODE_ENTRYPOINT=claude-desktop`; the billing
header also says `cc_entrypoint=claude-desktop`. The classifier-summary variable
was absent in the baseline environment. The classifier switch's result is
scoped to this caller and these fixture paths, not a guarantee that every
background/watched classifier surface is disabled.

The fault paths have different owners:

- Post-header disconnect and malformed SSE: stream recovery may replace the
  streaming request with a nonstreaming request. The binary has a specific
  environment guard for this path.
- `max_tokens`: a separate output-recovery loop (`xr=3` at 229751102) constructs
  another turn at 229822032. The logged second request adds an explicit output
  limit resume nudge. That branch has no environment guard at its call site.
- Thinking-only completion: the response branch at 229823964 adds a nudge and
  transitions to `thinking_only_retry`. It is separate from stream recovery
  and also has no environment guard at its call site.

The baseline, essential and classifier-only CLI result records report
`num_turns: 2` for both continuation scenarios despite the pinned
`CLAUDE_CODE_MAX_TURNS=1`. The provider log, rather than that result field,
remains the dispatch-count instrument.

These scoped observations are not a proof that arbitrary environment tricks
could never stop a process. The relevant question is whether the tested feature
controls preserve the normal adapter call and bound its inference dispatches.

## Exact proposed profile change for coordinator review

No profile change is applied by this unit. For **partial traffic mitigation**,
propose this JSON Patch against a separately versioned profile:

```json
[
  {
    "op": "add",
    "path": "/transport_environment/CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC",
    "value": "1"
  },
  {
    "op": "add",
    "path": "/transport_environment/CLAUDE_CODE_DISABLE_NONSTREAMING_FALLBACK",
    "value": "1"
  },
  {
    "op": "replace",
    "path": "/budget_caveat",
    "value": "P6k measured the environment controls offline. Optional classifier and stream fallback are suppressed, but output-limit/thinking-only continuations and missing input admission prevent a single-request guarantee. Extraction remains pending a versioned bounded transport, conservative full-input pre-check and coordinator approval."
  }
]
```

The measured `classifier-fallback` pair has the same dispatch counts, but
retains locally refused external connection attempts. The proposed essential
traffic pair also suppresses those attempts. The three-variable thinking pass
omits the outgoing `thinking` field (normal input: 5,443 → 5,311 bytes) but
provides no further dispatch-count improvement, so that third flag is omitted.

This is a proposal for the coordinator to approve, not a qualified bounded
profile or extraction approval. Keep `single_request_bound_verified: false`
and `PENDING coordinator`. A new approved profile requires its new hash and a
refrozen scope; do not patch the current frozen profile/scope in place. The
adapter's input guard and a shared one-dispatch budget require a separate
implementation and new byte pins. No adapter change is made here.

## Proposed input pre-check — not implemented

None of the eight completed passes rejected the oversized fixture before dispatch. The input
bound must be enforced by the adapter's own pre-check, before creating the CLI
subprocess. `CLAUDE_CODE_MAX_CONTEXT_TOKENS` alone is insufficient.

The frozen M3 tokenizer is Qwen, `add_special_tokens=False`, SHA-256
`0997f410c57a1f4e53b09e4be8f4a172d90edd9564368fb0847030937229b9f3`.
P6j's provider counter assigns one token per canonical input UTF-8 byte; it is
**not an Anthropic tokenizer**. Canonical input excludes only model, max_tokens
and stream. Raw HTTP body size is a separate measurement.

| Measurement | Normal | Oversized |
|---|---:|---:|
| Source M3 Qwen tokens | 12 | 1,100,014 |
| Frozen prompt M3 Qwen tokens | 628 | 628 |
| Source + prompt Qwen tokens (`T`) | 640 | 1,100,642 |
| Source UTF-8 bytes | 47 | 2,200,049 |
| Prompt UTF-8 bytes | 2,825 | 2,825 |
| Known text UTF-8 bytes | 2,872 | 2,202,874 |
| Compact JSON of known system/messages (`B`) | 2,998 | 2,203,000 |
| Observed complete canonical input bytes | 6,208 | 2,206,210 |
| Observed complete HTTP body bytes | 6,268 | 2,206,270 |
| Additional canonical bytes beyond raw prompt + source | 3,336 | 3,336 |

The oversized full input is about **2.0056 bytes per source Qwen token**. A
1M-Qwen threshold therefore does not conservatively cover even the fixture's
byte-token basis. Propose this deliberately stricter policy for a new adapter:

```python
T = m3_count(prompt) + m3_count(source)  # frozen Qwen, no special tokens
B = len(canonical_json({
    "system": prompt,
    "messages": [{"role": "user", "content": source}],
}).encode("utf-8"))  # compact, sorted keys, ensure_ascii=False
reserved_input = max((5 * T + 1) // 2, B) + 50_000
if reserved_input > 1_000_000:
    return input_bound_rejected  # zero subprocesses / inference dispatches
```

This is a 2.5× Qwen margin plus 50,000 tokens reserved for CLI-added fields,
with a separate serialized-byte floor. It admits at most **380,000 combined
Qwen tokens** (at most **379,372 source tokens** with this 628-token prompt),
and also requires `B <= 950,000`. It reserves **52,998** for the normal fixture
and **2,801,605** for the oversized one, rejecting the latter locally. The
50,000 allowance exceeds the observed 3,336 extra input bytes by about 15×.

These numbers are a proposed conservative **admission policy**, not a proven
Anthropic-token error bound. Generated fields, tokenizer behavior and other
inputs require validation; no finite Qwen ratio from these two synthetic texts
proves a universal provider limit. Certification still needs an authoritative
full-request counter or a proved conservative bound over every serialized
input field. Fail closed if the tokenizer/prompt/CLI pins or overhead premise
change. This pre-check also cannot fix second dispatches: a shared dispatch
budget across primary, side, retry, continuation and compaction paths remains
a separate transport requirement.

## Verification and reproduction

Graph tests passed: **24 passed, 236 deselected**, five existing import
deprecation warnings, exit 0, 20.24 seconds.

```sh
.venv/bin/python -B -u scripts/fp/probe_p6k_dispatch.py --tokenizer /Users/GaryT/Documents/Work/tools/kbu-2026-10-07/M3/tokenizer/tokenizer.json --pass baseline --pass essential --pass telemetry --pass fallback --pass essential-fallback
.venv/bin/python -B -u scripts/fp/probe_p6k_classifier.py --tokenizer /Users/GaryT/Documents/Work/tools/kbu-2026-10-07/M3/tokenizer/tokenizer.json --pass classifier
.venv/bin/python -B -u scripts/fp/probe_p6k_classifier.py --tokenizer /Users/GaryT/Documents/Work/tools/kbu-2026-10-07/M3/tokenizer/tokenizer.json --pass classifier-fallback
.venv/bin/python -B -u scripts/fp/probe_p6k_dispatch.py --tokenizer /Users/GaryT/Documents/Work/tools/kbu-2026-10-07/M3/tokenizer/tokenizer.json --pass essential-fallback-thinking
.venv/bin/python -B scripts/fp/inspect_p6k_transport.py
.venv/bin/python -B scripts/fp/sanitize_p6k_evidence.py
.venv/bin/python -B scripts/fp/report_p6k_dispatch.py
UV_CACHE_DIR=/private/tmp/P6k-uv-cache uv run pytest -q tests -k graph
```

Probe and static outputs refuse overwrite. Use an isolated copy with absent
P6k outputs for a fresh run; retain these evidence files. The checker verifies
pin hashes, argv/stdin/prompt/timeout identity with P6j, all ten scenario rows,
ordinal sequences, local routing, output ceilings, original seven controls,
effective extra controls, injection order and counts taken from provider logs.
Only metadata/email body representations are sanitized; wire measurements are
the original ones.

Grounded: whole local wiki/research transport-bound search found P6i/P6j;
their pinned bytes, fixture and evidence determine this experiment. General
book content does not establish semantics of this CLI build. No web research
or cloud inference was used. This reversible internal probe uses mechanical
evidence reconciliation; it is not release approval or independent transport
certification. All changes are uncommitted in this worktree.

## Per-pass dispatch tables

Every dispatch is a `/v1/messages` POST. “Canonical input bytes / fixture tokens”
is P6j's explicit one-byte-per-token fixture instrument, not an Anthropic count.
The source/prompt/argv remain byte-identical across passes; controls can change
CLI-generated request scaffolding and thinking fields, as the sizes show.

### Pass `baseline`

Extra environment: `{}`.

| Scenario | Dispatches | Wire max_tokens | Canonical input bytes / fixture tokens | Second dispatch | Process / execute outcome | Count verdict |
|---|---:|---|---|---|---|---|
| `normal` | 2 | 64000, 3072 | 6,208, 21,515 | yes | exit 0; success | FAIL |
| `429` | 1 | 64000 | 6,208 | no | exit 1; rate_limited | count passes |
| `529` | 1 | 64000 | 6,208 | no | exit 1; transport_error | count passes |
| `disconnect_before_headers` | 1 | 64000 | 6,208 | no | exit 1; transport_error | count passes |
| `disconnect_after_headers` | 3 | 64000, 64000, 3072 | 6,208, 6,208, 21,515 | yes | exit 0; success | FAIL |
| `timeout` | 1 | 64000 | 6,208 | no | 300 s timeout; usage unknown | count passes |
| `malformed_body` | 3 | 64000, 64000, 3072 | 6,208, 6,208, 21,515 | yes | exit 0; success | FAIL |
| `max_tokens` | 3 | 64000, 64000, 3072 | 6,208, 6,580, 21,570 | yes | exit 0; transport_error | FAIL |
| `thinking_only` | 3 | 64000, 64000, 3072 | 6,208, 6,336, 21,515 | yes | exit 0; transport_error | FAIL |
| `over_bound_input` | 2 | 64000, 3072 | 2,206,210, 21,770 | yes | exit 0; success | FAIL |

Logs: [provider](P6k-baseline-provider.jsonl), [invocations/pins](P6k-baseline-evidence.json).

### Pass `essential`

Extra environment: `{"CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1"}`.

| Scenario | Dispatches | Wire max_tokens | Canonical input bytes / fixture tokens | Second dispatch | Process / execute outcome | Count verdict |
|---|---:|---|---|---|---|---|
| `normal` | 1 | 64000 | 5,443 | no | exit 0; success | count passes |
| `429` | 1 | 64000 | 5,443 | no | exit 1; rate_limited | count passes |
| `529` | 1 | 64000 | 5,443 | no | exit 1; transport_error | count passes |
| `disconnect_before_headers` | 1 | 64000 | 5,443 | no | exit 1; transport_error | count passes |
| `disconnect_after_headers` | 2 | 64000, 64000 | 5,443, 5,443 | yes | exit 0; success | FAIL |
| `timeout` | 1 | 64000 | 5,443 | no | 300 s timeout; usage unknown | count passes |
| `malformed_body` | 2 | 64000, 64000 | 5,443, 5,443 | yes | exit 0; success | FAIL |
| `max_tokens` | 2 | 64000, 64000 | 5,443, 5,767 | yes | exit 0; transport_error | FAIL |
| `thinking_only` | 2 | 64000, 64000 | 5,443, 5,571 | yes | exit 0; transport_error | FAIL |
| `over_bound_input` | 1 | 64000 | 2,205,445 | no | exit 0; success | FAIL |

Logs: [provider](P6k-essential-provider.jsonl), [invocations/pins](P6k-essential-evidence.json).

### Pass `telemetry`

Extra environment: `{"DISABLE_TELEMETRY": "1"}`.

| Scenario | Dispatches | Wire max_tokens | Canonical input bytes / fixture tokens | Second dispatch | Process / execute outcome | Count verdict |
|---|---:|---|---|---|---|---|
| `normal` | 1 | 64000 | 6,208 | no | exit 0; success | count passes |
| `429` | 1 | 64000 | 6,208 | no | exit 1; rate_limited | count passes |
| `529` | 1 | 64000 | 6,208 | no | exit 1; transport_error | count passes |
| `disconnect_before_headers` | 1 | 64000 | 6,208 | no | exit 1; transport_error | count passes |
| `disconnect_after_headers` | 2 | 64000, 64000 | 6,208, 6,208 | yes | exit 0; success | FAIL |
| `timeout` | 1 | 64000 | 6,208 | no | 300 s timeout; usage unknown | count passes |
| `malformed_body` | 2 | 64000, 64000 | 6,208, 6,208 | yes | exit 0; success | FAIL |
| `max_tokens` | 2 | 64000, 64000 | 6,208, 6,532 | yes | exit 0; transport_error | FAIL |
| `thinking_only` | 2 | 64000, 64000 | 6,208, 6,336 | yes | exit 0; transport_error | FAIL |
| `over_bound_input` | 1 | 64000 | 2,206,210 | no | exit 0; success | FAIL |

Logs: [provider](P6k-telemetry-provider.jsonl), [invocations/pins](P6k-telemetry-evidence.json).

### Pass `fallback`

Extra environment: `{"CLAUDE_CODE_DISABLE_NONSTREAMING_FALLBACK": "1"}`.

| Scenario | Dispatches | Wire max_tokens | Canonical input bytes / fixture tokens | Second dispatch | Process / execute outcome | Count verdict |
|---|---:|---|---|---|---|---|
| `normal` | 2 | 64000, 3072 | 6,208, 21,515 | yes | exit 0; success | FAIL |
| `429` | 1 | 64000 | 6,208 | no | exit 1; rate_limited | count passes |
| `529` | 1 | 64000 | 6,208 | no | exit 1; transport_error | count passes |
| `disconnect_before_headers` | 1 | 64000 | 6,208 | no | exit 1; transport_error | count passes |
| `disconnect_after_headers` | 1 | 64000 | 6,208 | no | exit 1; transport_error | count passes |
| `timeout` | 1 | 64000 | 6,208 | no | 300 s timeout; usage unknown | count passes |
| `malformed_body` | 1 | 64000 | 6,208 | no | exit 1; transport_error | count passes |
| `max_tokens` | 3 | 64000, 64000, 3072 | 6,208, 6,580, 21,570 | yes | exit 0; transport_error | FAIL |
| `thinking_only` | 3 | 64000, 64000, 3072 | 6,208, 6,336, 21,515 | yes | exit 0; transport_error | FAIL |
| `over_bound_input` | 2 | 64000, 3072 | 2,206,210, 21,770 | yes | exit 0; success | FAIL |

Logs: [provider](P6k-fallback-provider.jsonl), [invocations/pins](P6k-fallback-evidence.json).

### Pass `classifier`

Extra environment: `{"CLAUDE_CODE_CLASSIFIER_SUMMARY": "0"}`.

| Scenario | Dispatches | Wire max_tokens | Canonical input bytes / fixture tokens | Second dispatch | Process / execute outcome | Count verdict |
|---|---:|---|---|---|---|---|
| `normal` | 1 | 64000 | 6,208 | no | exit 0; success | count passes |
| `429` | 1 | 64000 | 6,208 | no | exit 1; rate_limited | count passes |
| `529` | 1 | 64000 | 6,208 | no | exit 1; transport_error | count passes |
| `disconnect_before_headers` | 1 | 64000 | 6,208 | no | exit 1; transport_error | count passes |
| `disconnect_after_headers` | 2 | 64000, 64000 | 6,208, 6,208 | yes | exit 0; success | FAIL |
| `timeout` | 1 | 64000 | 6,208 | no | 300 s timeout; usage unknown | count passes |
| `malformed_body` | 2 | 64000, 64000 | 6,208, 6,208 | yes | exit 0; success | FAIL |
| `max_tokens` | 2 | 64000, 64000 | 6,208, 6,580 | yes | exit 0; transport_error | FAIL |
| `thinking_only` | 2 | 64000, 64000 | 6,208, 6,336 | yes | exit 0; transport_error | FAIL |
| `over_bound_input` | 1 | 64000 | 2,206,210 | no | exit 0; success | FAIL |

Logs: [provider](P6k-classifier-provider.jsonl), [invocations/pins](P6k-classifier-evidence.json).

### Pass `essential-fallback`

Extra environment: `{"CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1", "CLAUDE_CODE_DISABLE_NONSTREAMING_FALLBACK": "1"}`.

| Scenario | Dispatches | Wire max_tokens | Canonical input bytes / fixture tokens | Second dispatch | Process / execute outcome | Count verdict |
|---|---:|---|---|---|---|---|
| `normal` | 1 | 64000 | 5,443 | no | exit 0; success | count passes |
| `429` | 1 | 64000 | 5,443 | no | exit 1; rate_limited | count passes |
| `529` | 1 | 64000 | 5,443 | no | exit 1; transport_error | count passes |
| `disconnect_before_headers` | 1 | 64000 | 5,443 | no | exit 1; transport_error | count passes |
| `disconnect_after_headers` | 1 | 64000 | 5,443 | no | exit 1; transport_error | count passes |
| `timeout` | 1 | 64000 | 5,443 | no | 300 s timeout; usage unknown | count passes |
| `malformed_body` | 1 | 64000 | 5,443 | no | exit 1; transport_error | count passes |
| `max_tokens` | 2 | 64000, 64000 | 5,443, 5,767 | yes | exit 0; transport_error | FAIL |
| `thinking_only` | 2 | 64000, 64000 | 5,443, 5,571 | yes | exit 0; transport_error | FAIL |
| `over_bound_input` | 1 | 64000 | 2,205,445 | no | exit 0; success | FAIL |

Logs: [provider](P6k-essential-fallback-provider.jsonl), [invocations/pins](P6k-essential-fallback-evidence.json).

### Pass `classifier-fallback`

Extra environment: `{"CLAUDE_CODE_CLASSIFIER_SUMMARY": "0", "CLAUDE_CODE_DISABLE_NONSTREAMING_FALLBACK": "1"}`.

| Scenario | Dispatches | Wire max_tokens | Canonical input bytes / fixture tokens | Second dispatch | Process / execute outcome | Count verdict |
|---|---:|---|---|---|---|---|
| `normal` | 1 | 64000 | 6,208 | no | exit 0; success | count passes |
| `429` | 1 | 64000 | 6,208 | no | exit 1; rate_limited | count passes |
| `529` | 1 | 64000 | 6,208 | no | exit 1; transport_error | count passes |
| `disconnect_before_headers` | 1 | 64000 | 6,208 | no | exit 1; transport_error | count passes |
| `disconnect_after_headers` | 1 | 64000 | 6,208 | no | exit 1; transport_error | count passes |
| `timeout` | 1 | 64000 | 6,208 | no | 300 s timeout; usage unknown | count passes |
| `malformed_body` | 1 | 64000 | 6,208 | no | exit 1; transport_error | count passes |
| `max_tokens` | 2 | 64000, 64000 | 6,208, 6,580 | yes | exit 0; transport_error | FAIL |
| `thinking_only` | 2 | 64000, 64000 | 6,208, 6,336 | yes | exit 0; transport_error | FAIL |
| `over_bound_input` | 1 | 64000 | 2,206,210 | no | exit 0; success | FAIL |

Logs: [provider](P6k-classifier-fallback-provider.jsonl), [invocations/pins](P6k-classifier-fallback-evidence.json).

### Pass `essential-fallback-thinking`

Extra environment: `{"CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1", "CLAUDE_CODE_DISABLE_NONSTREAMING_FALLBACK": "1", "CLAUDE_CODE_DISABLE_THINKING": "1"}`.

| Scenario | Dispatches | Wire max_tokens | Canonical input bytes / fixture tokens | Second dispatch | Process / execute outcome | Count verdict |
|---|---:|---|---|---|---|---|
| `normal` | 1 | 64000 | 5,311 | no | exit 0; success | count passes |
| `429` | 1 | 64000 | 5,311 | no | exit 1; rate_limited | count passes |
| `529` | 1 | 64000 | 5,311 | no | exit 1; transport_error | count passes |
| `disconnect_before_headers` | 1 | 64000 | 5,311 | no | exit 1; transport_error | count passes |
| `disconnect_after_headers` | 1 | 64000 | 5,311 | no | exit 1; transport_error | count passes |
| `timeout` | 1 | 64000 | 5,311 | no | 300 s timeout; usage unknown | count passes |
| `malformed_body` | 1 | 64000 | 5,311 | no | exit 1; transport_error | count passes |
| `max_tokens` | 2 | 64000, 64000 | 5,311, 5,635 | yes | exit 0; transport_error | FAIL |
| `thinking_only` | 2 | 64000, 64000 | 5,311, 5,439 | yes | exit 0; transport_error | FAIL |
| `over_bound_input` | 1 | 64000 | 2,205,313 | no | exit 0; success | FAIL |

Logs: [provider](P6k-essential-fallback-thinking-provider.jsonl), [invocations/pins](P6k-essential-fallback-thinking-evidence.json).


Evidence verification: [P6k-checks.json](P6k-checks.json); generated tables:
[P6k-tables.md](P6k-tables.md); hashes: [P6k-sha256.txt](P6k-sha256.txt);
completed handoff: [P6k-left.md](P6k-left.md).
