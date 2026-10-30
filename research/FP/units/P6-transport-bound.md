# P6 transport-bound handoff

Owner: coordinator / Gary. Prepared 2026-10-19 by P6i.
**Pending. No cloud model request or CLI inference invocation was made.**

The frozen membership is [P6-scope.md](P6-scope.md); its selection deliberately
keeps `single_request_bound_verified: false` and
`evidence_record: "PENDING coordinator"`. An offline freeze is not authorization
to extract. This document is a verification procedure, not the missing evidence.

## Exact bound to prove

For **each** invocation of `claude -p --model claude-haiku-5-5` through
`knowledge_base.graph.extract.execute` and the byte-pinned M6C adapter:

- At most **one provider inference request**, including every internal retry,
  fallback, continuation, agent turn, background request and compaction path.
- Its total provider input is at most **1,000,000 tokens**, counting
  `input_tokens + cache_creation_input_tokens + cache_read_input_tokens`.
  Count the entire actual request, including system instructions and any CLI
  overhead, with the provider's token basis. M3 source-token counts are not that
  instrument.
- Its total output is at most **64,000 provider tokens**, including any charged
  thinking/reasoning tokens. The serialized provider request must carry an
  enforced `max_tokens <= 64000`, or an equally strong documented provider limit.
- **Zero retries, zero compaction, zero model fallback or second-check calls.**
  Failure must terminate this invocation without a replacement request.

Thus one indivisible admission reserves **1,064,000 provider tokens**. A timeout
or unknown usage retains that whole reservation and stops the job. The 300-second
subprocess timeout and retrospective usage audit do not enforce a token bound.
The total scope cap is **6,141,862 tokens**; it is a calibrated forecast with
margin and one reservation of headroom, not permission to exceed a request bound.

## What was inspected offline

The profile is `knowledge_base/graph/profile.json`, SHA-256
`6792b29049065870f5c6271040a3d2c196d313dc4ec0c9bb4179787f4b022e61`.
The CLI symlink resolves to
`/Users/GaryT/.local/share/claude/versions/2.1.303`, binary SHA-256
`d2da3b003dc08b88b7230469014fe3e1dc6fe94bc8f648e89b34175d30269370`.
Only its bytes were read; the CLI was not executed.

[P6i-transport-inspection.json](P6i-transport-inspection.json) records exact
embedded-JavaScript excerpts and byte offsets, the executable hash and profile
hash. Its SHA-256 is
`f87024d7e87ce57200e7eaa02e913d070f9e708935a55324b42e00f57302bad3`.
Reproduce it without a provider request:

```sh
python3 -B scripts/fp/inspect_graph_transport.py \
  --cli /Users/GaryT/.local/bin/claude \
  --output /private/tmp/P6i-transport-inspection.json
```

`extract.execute` copies the environment and overrides these seven values from
the profile. The observations below describe code found in this exact binary;
they do not attest to live enforcement.

| Control | Pinned value | Offline observation / remaining proof |
|---|---:|---|
| `CLAUDE_CODE_MAX_CONTEXT_TOKENS` | `1000000` | `Iv()` returns this context-window override when `DISABLE_COMPACT` is enabled. This alone does not prove an exact provider-token input count or pre-dispatch rejection. Trace that guard and its counting error bound. |
| `CLAUDE_CODE_MAX_OUTPUT_TOKENS` | `64000` | `pht()` passes it through `rWe()`, which clamps positive values to the model upper limit. Verify every dispatch uses the result as `max_tokens`, without a later increase. A lower provider/model ceiling is acceptable. |
| `CLAUDE_CODE_MAX_TURNS` | `1` | `X5s()` reads a positive integer, unless a CLI turn argument overrides it. A single agent turn can still contain internal inference retries. |
| `CLAUDE_CODE_MAX_RETRIES` | `0` | `Btt()` accepts a nonnegative value, including zero; `AVr(e)` permits an explicit `e.maxRetries` override. Audit all call sites and fallback paths. |
| `CLAUDE_CODE_NONSTREAMING_TIMEOUT_RETRIES` | `0` | A timeout-retry branch compares its counter with this value. The branch also depends on timeout configuration and error type; it is not proof that every error path stops. |
| `DISABLE_AUTO_COMPACT` | `1` | `uh()` disables auto-compaction; `Xp()` returns false when that guard is true. Check all dispatch paths. |
| `DISABLE_COMPACT` | `1` | The same guard disables compaction and enables the context-window override above. Verify no separate summarization/continuation request bypasses it. |

The adapter supplies these exact arguments in addition to the executable:

```text
-p --model claude-haiku-5-5 --tools ""
--strict-mcp-config --mcp-config '{"mcpServers":{}}'
--safe-mode --disable-slash-commands --no-session-persistence
--system-prompt <literal unchanged M3 prompt bytes> --output-format json
```

The frozen original source text is stdin. Each invocation gets a fresh temporary
working directory. These restrictions remove ordinary tool/MCP follow-up work;
they do not establish that provider retries or output continuations are disabled.
The adapter adds no `--max-turns` flag; the pinned environment sets the turn cap.
`--max-budget-usd` is a money control, not this token bound, and is not supplied.
Changing flags, adapter bytes, environment controls, provider transport or binary
requires a versioned profile/scope change and approval; do not silently modify the
probe to make it pass.

## One-request verification procedure (coordinator only; not run)

One successful short response cannot prove a worst-case bound. Establish the
pre-dispatch and retry guarantees first, then use **one live inference request**
as the wire-level confirmation. This procedure never runs `extract-graph.sh`,
never loops over the selected units, and never writes an extraction receipt.

1. **Pin the evidence.** Rehash the CLI, profile, prompt, validator, adapter and
   M3 tokenizer; run `verify_profile(load_scope(path, ready=False))`. Capture
   the resolved model/provider identity and the seven effective controls without
   logging credentials or the full inherited environment. Record the actual
   argv and stdin/prompt hashes. Use the same `execute` entry point, temporary
   working directory, 300-second timeout and inherited settings as production.
   A mock route or observer must be shown to exercise the same dispatch logic.

2. **Prove dispatch guards offline.** Trace all inference call sites from this
   exact command, including SDK retries, explicit retry overrides, streaming to
   nonstreaming fallback, context recovery, max-output continuation, thinking-only
   replies, hooks and compaction. Identify the actual input counter and prove
   that its conservative upper bound includes all request fields and never
   undercounts the provider. Rejection must occur before dispatch above 1M.
   With a local provider fixture, test boundary inputs and inject 429/529,
   disconnects before and after response headers, timeout, malformed response and
   output-limit stops. Count dispatches: zero for over-bound input; at most one
   for each admitted invocation. Test the *next* rejected attempt too, so an
   observer that blocks retries does not disguise a retry attempt as a pass.
   These local fixture requests are not cloud model requests. If a guard or any
   path cannot be proved, stop here with the review still false.

3. **Prepare a single synthetic input.** Use the unchanged M3 prompt and an
   offline-created, non-study synthetic source with many extractable facts.
   Count the entire serialized provider input with the verified provider counter;
   choose a size within both the 1M input bound and the provider's combined
   input/output context window. Retain its hash and count. Aim to exhaust the
   output allowance so the provider's `max_tokens` stop can be observed. This
   input never becomes a selected source or a study label.

4. **Observe one invocation.** Use a provider/SDK wire observer capable of seeing
   every inference dispatch, serialized model and token limit, provider request
   ID, response usage and stop reason. Permit no more than one live inference
   request as a test safeguard; record any attempted second dispatch as **FAIL**,
   even if blocked. Authentication, telemetry and token-count calls must be
   distinguished from inference calls, with no unobserved inference route.
   Invoke `knowledge_base.graph.extract.execute(prompt, synthetic_text, profile)`
   exactly once in a small coordinator harness and save its return value outside
   the graph run directory. Do not call `run()` or the full extraction shell.
   Do not retry this test if the response fails or usage is unknown.

5. **Judge and retain.** Require exactly one observed inference dispatch to
   `claude-haiku-5-5`, verified input <=1,000,000, serialized and provider-enforced
   output limit <=64,000, known input/cache/output usage within those limits,
   and zero attempted retry, fallback, continuation or compaction calls. Retain
   the provider's output-limit stop as the boundary witness; if output does not
   reach that stop, only the static/provider guarantee can prove the ceiling.
   A small usage number by itself is **inconclusive**. The offline rejection and
   error-path evidence plus the provider guarantee must cover future invocations,
   not merely this successful sample. A safety observer's one-call limit is not
   proof that the unobserved CLI would make only one call.

Write a dated coordinator record with reviewer, exact hashes, dispatch-count
trace, input-count instrument and error bound, serialized output limit,
provider-enforcement evidence, offline fault results, response usage/stop reason,
and a pass/fail/inconclusive verdict. Hash the record. Only a passing complete
record can replace `PENDING coordinator` and set the review to true. Freeze to a
new output path and obtain Gary's approval of that new scope hash before any
extraction. If the CLI/provider cannot prove these properties, leave extraction
pending and use a separately versioned, approved bounded transport change.
