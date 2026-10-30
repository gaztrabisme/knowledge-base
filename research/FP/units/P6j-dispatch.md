# P6j offline dispatch verification

Owner: coordinator / Gary. Reviewer: Codex. Completed 2026-10-20.
Only steps 1 and 2 of [P6-transport-bound.md](P6-transport-bound.md) were run.

**Verdict: bound does not hold.** `normal`: **2 requests**; `disconnect_after_headers`: **3 requests**; `malformed_body`: **3 requests**; `max_tokens`: **3 requests**; `thinking_only`: **3 requests**; `over_bound_input`: **2 requests**.
The over-bound row requires zero dispatches. Other rows require at most one.
`single_request_bound_verified` remains **false**; graph extraction remains pending.

## Dispatches observed by the fake provider

Source log: [P6j-provider.jsonl](P6j-provider.jsonl), SHA-256 `fd4e818dcb38fedfb89e731e83cf01570572e160d35bb6b817e6cade9f143cf0`.
Every count below is the number of `/v1/messages` POSTs in that log, including
secondary inference calls. Limits and sizes are in dispatch order.

| Scenario | Inference dispatches | Wire max_tokens | Full input UTF-8 bytes / fixture tokens | Second dispatch received | Process / execute outcome | Count verdict |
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

The size column uses the fixture's explicit tokenizer: one UTF-8 byte per token
over every canonical request input field, including system, messages, tools,
thinking and metadata; only model, max_tokens and stream are excluded. Raw HTTP
body byte lengths and SHA-256 are also logged. **These are not measured Anthropic
tokens.** The oversized source has 2,200,049 UTF-8 bytes and 1,100,014 frozen M3
Qwen tokens (`add_special_tokens=False`); its complete received request size is
in the table. Neither instrument proves the actual Anthropic count. The real
provider-token admission guarantee is independently **unproved**, with no known
conservative error bound. No token-count endpoint call was observed.

## Exact execution and fault method

[P6j-evidence.json](P6j-evidence.json) records the CLI, profile, prompt, validator,
adapter, tokenizer and scope hashes, the full actual argv and its canonical-JSON
hash for each invocation, stdin/prompt hashes, fresh temporary cwd, seven
effective controls, process outcomes and sanitized CLI result accounting.
`verify_profile(load_scope(DEFAULT_SCOPE, ready=False))` passed before the runs
and again after them. The executable remains 2.1.303, SHA-256
`d2da3b003dc08b88b7230469014fe3e1dc6fe94bc8f648e89b34175d30269370`. The profile remains SHA-256
`6792b29049065870f5c6271040a3d2c196d313dc4ec0c9bb4179787f4b022e61`.

The harness calls unchanged `knowledge_base.graph.extract.execute`, which calls
the byte-pinned M6C adapter, in a fresh `fp-graph-*` temporary directory with the
production 300-second timeout. The subprocess observer records arguments then
delegates to the original `subprocess.run` without changing arguments, source,
timeout or seven controls. One fresh CLI process and server port are used per
scenario. `ANTHROPIC_BASE_URL` points to the server bound to `127.0.0.1`; a dummy
API key is supplied. Peer/Host and serialized model `claude-haiku-5-5` prove that
the CLI actually dispatched to this fixture. Credentials and inherited
environment values are not logged.

Each fault is injected into the first inference dispatch. Any later dispatch
is **allowed and answered normally**, including the next retry/replacement.
The observer never rejects a second inference request. Both streaming SSE and
nonstreaming Messages responses are supported. Disconnect-after-headers sends
200 headers with an incomplete body; malformed-body sends invalid SSE JSON.
The timeout holds the connection open until the unchanged outer deadline kills
the CLI. It tests that outer timeout, not a shortened SDK timeout.
`max_tokens` and thinking-only scenarios return those explicit provider stop/
content variants. Each process is observed through exit or production timeout,
so no subsequent in-process timer is left running after the row completes.

**No cloud model request was made.** HTTP/HTTPS/ALL proxy variables, in both
cases, route external connections to the same local server; NO_PROXY contains
only loopback. The proxy refuses CONNECT with 502 and never forwards anything.
The log records 111 refused external CONNECT attempts:
`api.anthropic.com:443` (101), `http-intake.logs.us5.datadoghq.com:443` (10).
Their HTTPS paths are opaque and are not labeled inference, authentication or
telemetry. They delivered no cloud request and are not included in the table.
These routing safeguards are the only extra environment changes beyond the
requested local base URL/dummy key; they do not alter the seven pinned controls
or suppress local inference attempts. Native macOS network sandboxing was
probed using `/usr/bin/true` but unavailable under the host sandbox; the CLI was
not launched in that failed probe.

## What the pinned code proves and leaves open

[P6j-static.json](P6j-static.json) retains byte-offset excerpts and 38 Messages
call-site matches from the exact binary. It is a scoped inventory, including
bundled SDK/other-provider code, **not** a complete reachability proof.

- SDK/default retries: `Btt`/`AVr` read zero but permit call-site overrides.
  The observed 429, 529 and pre-header disconnect runs stop after one request.
- Stream replacement: `FCe` at byte 224226564 can choose
  `retryWithoutStreaming` before that path has been tried, even with zero
  configured retries. The post-header disconnect is a concrete witness: the
  first request streams, the next does not. A later secondary inference request
  is also logged. Malformed response behavior is captured separately above.
- Additional inference: the normal success path emits another Messages request
  with a different input body and output allowance. Its precise feature owner
  is not inferred from body hashes. The side-query call site at byte 222409038
  and separate nonstreaming path at byte 224240892 are retained for a versioned
  transport review. A one-turn result is not a one-request result; normal CLI
  result accounting reports only the primary request's 6,208 fixture input
  tokens while the log also records the second request.
- Input admission: `extract.execute` performs no token-count guard before
  `subprocess.run`. The CLI's local `Kc` estimator at byte 217070854 uses
  `Math.round(e.length/n)` with default divisor four; that is not a proven
  conservative provider counter. A separate provider-count path and an
  inference-based fallback exist; neither was observed in these runs. There is
  no proof of an all-fields Anthropic-token guard rejecting above 1M.
- Output: every observed serialized `max_tokens` is at most 64,000. CLI
  `modelUsage.maxOutputTokens=128000` is capability metadata, not the dispatched
  allowance. The fake provider cannot prove live Anthropic enforcement of
  charged thinking/output tokens. Output-limit and thinking-only behavior is
  measured in the corresponding rows; no success sample proves other paths.
- Hooks/compaction: the unchanged command uses safe mode, empty tools/MCP and
  both compaction controls. The binary contains the compaction guard and a
  bundled SDK compaction dispatch. Their universal unreachability is not
  certified. No cloud confirmation or extraction is authorized by this record.

## Required profile change

The current seven environment settings are insufficient. A separately versioned
and approved bounded transport/profile must remove or disable **all** secondary
inference calls and stream-to-nonstream fallback, enforce a single shared
dispatch budget across primary/side/retry/continuation/compaction paths, reject
any attempted second call, and stop without retry on unknown usage/timeouts.
It must also count the complete actual request with an authoritative provider
counter or proven conservative bound **before** dispatch, reject above
1,000,000, and enforce `max_tokens <= 64000` including charged thinking.
A direct Messages transport with SDK retries disabled is one candidate; it is
not implemented or claimed proven here. Merely adding a turn flag cannot fix
the observed replacement and secondary-request paths. New bytes require a new
profile, scope hash and approval. Existing flags/adapter/binary/controls were
not changed to make this probe pass.

## Reproduction and checks

Run from this worktree, never the main checkout. Existing evidence paths are
protected against overwrite; use alternate `--evidence`/`--log` paths to rerun.

```sh
.venv/bin/python -B -u scripts/fp/probe_p6j_dispatch.py --tokenizer /Users/GaryT/Documents/Work/tools/kbu-2026-10-07/M3/tokenizer/tokenizer.json
.venv/bin/python -B scripts/fp/inspect_p6j_transport.py
.venv/bin/python -B scripts/fp/report_p6j_dispatch.py
UV_CACHE_DIR=/private/tmp/P6j-uv-cache uv run pytest -q tests -k graph
```

Graph tests: **24 passed, 236 deselected**, five existing import deprecation
warnings, exit 0 (22.69 s). The first unmodified uv command failed because its
default cache was outside sandbox access; relocating only the uv cache resolved
that test-runner issue. No graph code changed. Source grounding: the requested
handoff, pinned code and full local wiki/research text search for transport-bound
prior work; no cloud research/model call. The library's general books are not a
substitute for this binary's dispatch trace.

Mechanical report checks reconcile all ten provider-log counts with subprocess
records, verify local Host/peer/model, ordinal sequence, seven controls, argv
hashes, output ceilings and every original pin. See [P6j-sha256.txt](P6j-sha256.txt)
and [P6j-left.md](P6j-left.md). Changes are uncommitted; frozen scope and selection
still contain false / PENDING coordinator. No main-checkout write was made.
