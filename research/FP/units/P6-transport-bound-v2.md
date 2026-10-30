# P6l — graph transport bound v2

Owner: coordinator / Gary. Implementer: Codex. Date: 2026-10-20.

**Status: candidate implemented; universal two-request target FAILS.** Repeated output-limit responses cause four requests. The prescribed ten-scenario table is a narrower test; it cannot establish the hard bound. Extraction stays blocked.

Gary's [2026-10-20 decision](../../../../../pi-mind/wiki/decisions.md) replaces the failed v1 single-request target with two requests per `claude -p` invocation. This unit implements that policy, preserves the frozen v1 profile and scope, and uses only the P6j local fake provider. No cloud model request or selected-source extraction is authorized by this record. `accept-graph.sh` is not run.

## Versioned profile and scope

The new profile is `knowledge_base/graph/profile-v2.json`; `profile.json` remains byte-identical (SHA-256 `6792b29049065870f5c6271040a3d2c196d313dc4ec0c9bb4179787f4b022e61`). The new scope is [P6-scope-v2.md](P6-scope-v2.md), selected by [P6-selection-v2.json](P6-selection-v2.json). Its 17 sources, 631 ordered units, exact revisions, locators, content hashes, omissions, subscopes and 662,382 frozen M3 tokens equal v1. No main-checkout file is written; the catalog is opened with SQLite `mode=ro`.

V2 retains the seven original CLI controls and adds `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1` and `CLAUDE_CODE_DISABLE_NONSTREAMING_FALLBACK=1`. The pinned binary, M3 prompt/validator and upstream M6C adapter remain unchanged. The v2 wrapper performs admission and permits two accounted CLI turns; it preserves all other parser failures. The profile pins the wrapper and graph package bytes. CLI timeout remains 300 seconds, model `claude-haiku-5-5`, original argv/stdin and fresh temporary working directory.

The freezer's formula is unchanged: `ceil(1.25 * calibrated provider-token forecast) + reservation`. Input/output forecasts remain 2,230,728 / 1,831,562 tokens. Replacing 1,064,000 with 2,128,000 headroom produces **7,205,862 tokens**, an increase of **1,064,000** from **6,141,862**. This is the freezer's recalculated recommendation, reported explicitly rather than treated as approval to enlarge a running cap. Each run enforces its exact approved frozen cap. The v1 6,141,862 scope remains immutable.

## Input admission and its premise

Before CLI lookup, command creation or subprocess launch, `graph.transport.input_admission` serializes everything the adapter controls:

```python
B = len(canonical({
    "system": prompt,
    "messages": [{"role": "user", "content": source}],
}).encode("utf-8"))
input_upper_bound = B + 50_000
admitted = input_upper_bound <= 1_000_000
```

`canonical` uses sorted keys, compact separators, `ensure_ascii=False` and rejects non-JSON numbers. UTF-8 bytes include quotes, escapes and JSON structure; character lengths and M3 Qwen token ratios are not used as the gate. A byte-level tokenizer with no additional hidden material emits at most one token per byte, so this deliberately strict byte policy upper-bounds the serialized text under that premise. The same check handles Unicode and control characters. Equality is admitted; one byte above is refused.

P6j/P6k's measured normal input was 6,208 canonical bytes for 2,998 controlled JSON bytes: **3,210 added bytes**. The **50,000-byte allowance** includes that overhead plus **46,790 bytes of margin**, over 15 times the observed overhead. It also covers the small observed continuation nudges in this fixture. The normal fixture reserves **52,998 input bytes**. The oversized fixture's controlled input is 2,203,000 bytes and its estimate is **2,253,000**, so it returns `input_bound_rejected`, zero input/output usage and **zero dispatches before starting the CLI**. The returned provider record includes the measured controlled bytes, allowance, estimate, limit and admission decision; the runner persists this failure and stops.

This is a pinned-overhead admission policy, **not an authoritative measurement of Anthropic's true token count**. CLI-generated fields, hidden provider formatting, tokenization and later continuation history are outside the adapter's direct control. The margin is measured against these local fixtures; it is not a universal proof over arbitrary future CLI state or responses. Binary/package/control drift fails the frozen profile check. The original single-request verification flag is not relabeled true, and the new scope retains a pending coordinator attestation. A true provider guarantee needs an authoritative full-request counter or a proved overhead/tokenization bound, including continuation inputs.

## Durable accounting and acceptance

One invocation reserves **2 × (1,000,000 input + 64,000 output) = 2,128,000 tokens** before the executor can have an external effect. The receipt is atomically replaced and both file and containing directory are fsynced. A remaining balance below one full reservation stops before invoking the executor. Raw output and provider usage are durably recorded before any unused reservation is released. Input totals include cache creation and cache reads; output includes the CLI's provider output aggregate.

Known, nonnegative integer usage replaces the reservation with its recorded total. Timeout, invalid/missing usage, and every CLI transport error keep the entire reservation and stop, including partial aggregates with a reported model. A crash leaves `reserved`/unknown state; resume refuses to retry it. Failed/stopped jobs cannot resume. Acceptance independently reconciles reservation size, charged totals, model, input/output envelopes, usage and raw file hashes, membership and frozen cap. The tests inject crashes and inspect the actual receipt before the fake executor starts and before each release.

Each returned invocation records `dispatches_observed`, `dispatch_count_basis` and CLI `num_turns` in the usage file and receipt. Unknown counts or counts above two stop the runner and fail acceptance; the acceptance audit also rejects counts inconsistent with the usage record. The name is qualified by its stored basis: **the CLI exposes turn accounting, not an exact HTTP request counter**. Two allowed turns are not evidence that hidden retries never occur. For this verification, actual `/v1/messages` POSTs in the fake-provider log are the authoritative count; the harness compares them with CLI turns for every completed admitted scenario. Timeout has no CLI result, so its true count is available only from the fixture log and its reservation stays fully charged. This distinction is retained rather than inventing an unavailable CLI usage counter.

## Local verification

The harness imports P6j's unchanged `SCENARIOS`, `Fixture`, handler and `run_case`. Every named fault is injected only on request one; subsequent requests are allowed and answered normally. There is no observer cap to hide a third attempted request. Timeout uses the production 300-second deadline. The oversized row exercises the real v2 `execute` pre-check and records no subprocess argv because none was launched.

Routing is unchanged from P6j: loopback base URL, dummy API key, all upper/lowercase HTTP/HTTPS/ALL proxies to the local fixture, `NO_PROXY` only loopback, CONNECT refused, and no upstream forwarding. The harness refuses alternate provider selectors before launching. Provider logs contain hashes and byte sizes, not credentials or request headers. No cloud model request is made.

The table and hashes below are generated from the completed final-pin local evidence, not expected counts. An earlier development pass was discarded after accounting fixes changed the profile pins; it is not acceptance evidence.

<!-- P6l:generated -->
## Recorded results

**Ten prescribed scenarios: PASS. Universal two-request bound: FAIL.**

| Scenario | Provider dispatches | CLI turns | Wire max_tokens | Canonical input bytes | Outcome |
|---|---:|---:|---|---|---|
| normal | 1 | 1 | 64000 | 5,443 | success |
| 429 | 1 | 1 | 64000 | 5,443 | rate_limited |
| 529 | 1 | 1 | 64000 | 5,443 | transport_error |
| disconnect_before_headers | 1 | 1 | 64000 | 5,443 | transport_error |
| disconnect_after_headers | 1 | 1 | 64000 | 5,443 | transport_error |
| timeout | 1 | unknown | 64000 | 5,443 | timeout |
| malformed_body | 1 | 1 | 64000 | 5,443 | transport_error |
| max_tokens | 2 | 2 | 64000, 64000 | 5,443, 5,767 | success |
| thinking_only | 2 | 2 | 64000, 64000 | 5,443, 5,571 | success |
| over_bound_input | 0 | 0 | — | — | input_bound_rejected |

Counts are actual fake-provider log POSTs; every admitted prescribed case is ≤2 and the over-bound case is 0. Total: 11 dispatches. CLI error outcomes are count passes, not successful extractions.

Additional disconfirmation: repeated `max_tokens` responses cause **4 dispatches / 4 CLI turns** with the proposed environment, and **4** again with explicit `--max-turns 1`. The adapter detects the breach after completion and retains the full reservation. It does not block request three or four. A passing ten-case table therefore cannot qualify a universal two-request transport. The scope stays pending a hard shared dispatch guard. These probes leave every later dispatch visible and answered; they do not hide a third attempt.

**Graph tests:** `uv run pytest -q tests -k graph` — **41 passed, 236 deselected**, five existing import deprecation warnings, exit 0. `accept-graph.sh` was not run. No cloud model request; changes remain uncommitted.

### Frozen hashes

- v2 profile: `8be9cbba2311a8a281d15be91916ba2ac7622f5708f421fc1c13f9f1ab1c3169`
- v2 scope: `2253118cdff549e2bae7c9231fea8f563c12513acd190d78b70987ed747311a5`
- provider log: `4bee5bd6d485d0e74c338df5270e760f1c70c249bd22ecba83962aa3ef4bed4e`
- invocation evidence: `73d437d008db6fafa2de4fddb4be851a39e50b9a5360ca084e695c93e654711b`

The [hash manifest](P6l-sha256.txt) includes both counterexample logs and reproducible harness/report scripts. [Checks](P6l-final-checks.json), [invocation evidence](P6l-final-evidence.json), [provider log](P6l-final-provider.jsonl), [repeated-limit evidence](P6l-repeated-limit-evidence.json), [explicit-turns counterexample](P6l-repeated-limit-explicit-turns-evidence.json), [review record](P6l-review.md), [remaining work](P6l-left.md).

### Reproduction

```sh
python3 -B scripts/fp/freeze_graph_profile.py --cli /path/to/claude --tokenizer /path/to/M3/tokenizer/tokenizer.json
uv run python -B -m knowledge_base.graph.scope --selection research/FP/units/P6-selection-v2.json --output /path/to/new-scope.md --tokenizer /path/to/M3/tokenizer/tokenizer.json
uv run python -B scripts/fp/probe_p6l_dispatch.py --tokenizer /path/to/M3/tokenizer/tokenizer.json --evidence research/FP/units/P6l-final-evidence.json --log research/FP/units/P6l-final-provider.jsonl --checks research/FP/units/P6l-final-checks.json
uv run python -B scripts/fp/probe_p6l_repeated_limit.py
uv run python -B scripts/fp/probe_p6l_repeated_limit.py --explicit-max-turns
uv run pytest -q tests -k graph
uv run python -B scripts/fp/report_p6l_dispatch.py
```

Freeze/probe outputs refuse overwrite. Reproduction needs an isolated copy with absent v2/P6l outputs, or fresh probe paths; preserve these evidence files. The final report generator is offline and can be rerun in place. No frozen v1 artifact is regenerated.

Grounded: whole local wiki/research transport and reservation search found P6i/P6j/P6k; exact binary evidence, unchanged P6j fault fixtures and Gary’s dated decision determine this change. The general book corpus does not establish semantics of this CLI build. Key recovery decisions are proved by the durable pre-effect reservation, post-usage release, crash/restart and partial-error tests. Measurement units are provider input/cache/output tokens for charging, canonical UTF-8 bytes for admission, actual HTTP POSTs for the fixture dispatch count, and separately labeled CLI turns.
