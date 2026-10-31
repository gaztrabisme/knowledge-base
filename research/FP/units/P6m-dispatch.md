# P6m — per-invocation counting relay

Owner: coordinator / Gary. Implementer: Codex. Date: 2026-10-20.

The `claude -p` adapter now puts a loopback relay in the request path. Each
invocation has two nonrefundable upstream dispatch slots. A third attempt gets
HTTP **400** (`invalid_request_error`) and the invocation stays closed. The
repeated-output-limit fixture verifies that this status makes the pinned CLI
exit 1 without a fourth relay attempt or a third provider dispatch.

## Subscription routing established first

Before changing the adapter, [the preflight evidence](P6m-auth-evidence.json)
established that the production subscription login honours
`ANTHROPIC_BASE_URL`: `loggedIn=true`, `authMethod=claude.ai`, first-party
provider, Max subscription. API-key/token environment overrides were removed.
The loopback fake provider observed one Bearer-authenticated Messages request,
no `x-api-key`, and a successful CLI exit. Auth values and account identifiers
are absent from the evidence. [The original preflight source](P6m-auth-preflight.py)
matches its recorded harness hash. [The final-profile routing rerun](P6m-final-auth-evidence.json)
repeats the result with the finished v3 pin.

## Enforcement and receipts

`extract.execute` captures the configured upstream from `ANTHROPIC_BASE_URL`
(default `https://api.anthropic.com`), starts a fresh relay on `127.0.0.1` and
gives the CLI the relay URL. Tests configure only the local fake upstream.
The relay forwards the raw request body and auth headers unchanged; Host is
selected for upstream and connection framing is managed locally. It follows
no redirects, retries no upstream request, rejects alternate provider
selectors, and refuses non-Messages endpoints. Redirect responses are refused
so a CLI redirect cannot escape the counting path.

The existing adapter pre-check remains before CLI lookup/launch: canonical
system/messages UTF-8 bytes plus 50,000 bytes, at most 1,000,000. In addition,
**every actual full HTTP body**, including continuation history and CLI fields,
must be at most **1,000,000 wire bytes**. `max_tokens` must be an integer in
1..64,000. Invalid/ambiguous framing, invalid JSON, oversize bodies and output
limits fail closed; a refusal latches the invocation shut. The local wire tests
cover equality, one byte over, subsequent attempts, concurrency and redirects.

Under one lock the relay consumes a slot and durably writes its metadata
before connecting upstream. Each record has UTC time, body bytes, max_tokens,
ordinal, forwarded flag and status. The invocation's `run.json` row is updated
and fsynced before forwarding and after status changes. A receipt-write failure
prevents forwarding. Handler threads are cancelled and joined before execution
returns, preventing late receipt writes. Request bodies, auth headers, raw
stdout/stderr and inherited environment are never logged by the relay/probes.

The usage file and receipt now retain exact relay slot counts separately from
CLI `num_turns`. Connection failures consume a slot conservatively. Acceptance
reconciles receipt and usage metadata, byte/output envelopes and successful
HTTP statuses; CLI turns are a secondary consistency check for successful
extractions. A crash leaves an unknown, fully reserved unit and blocks automatic
retry. Every transport/guard error retains the full invocation reservation,
even when the CLI reports usage from earlier successful turns.

## Approved cap and frozen membership

The new artifacts are `profile-v3.json`, `P6-selection-v3.json` and
[P6-scope-v3.md](P6-scope-v3.md). Historical v1/v2 profile and scope bytes are
preserved. All 17 sources, 631 ordered units, 662,382 M3 source tokens, revisions,
locators, hashes, omissions and subscopes equal v1/v2. The catalog is opened
read-only; no main-checkout write is made.

The enforced total remains **6,141,862 tokens**. The **2,128,000-token**
invocation reservation is drawn from that total, never added to it. The
forecast-plus-headroom recommendation remains 7,205,862 and is stored only as
an estimate; it does not select the cap. The freezer rejects a requested cap
above Gary's approved 6,141,862. Runtime reservation/admission and acceptance
use the exact frozen cap.

## Local acceptance evidence

[The harness](../../../scripts/fp/probe_p6m_dispatch.py) reuses P6j's fixture,
source, prompt, argv, fresh temporary cwd, model and faults. Named faults affect
request one, then normal replies follow; the eleventh case changes every normal
stop reason to `max_tokens`. All eleven use subscription auth through the
production relay. The timeout remains the full **300 seconds**. The fake
upstream never caps requests or forwards externally; counting enforcement is
the production relay itself.

The evidence checker requires all eleven distinct scenarios in order, validates
their injection sequences, exact counts/outcomes and receipt/provider-log
agreement, and rejects empty or partial evidence as a PASS. Profile, scope,
CLI, fixture and harness hashes must stay unchanged across the full run.
The earlier development pass was discarded after review corrections and
refreezing; it is not acceptance evidence.

<!-- P6m:generated -->
**Eleven scenarios: PASS. Hard upstream dispatch bound: ≤2. Oversized input: 0.**

| Scenario | Provider POSTs | Relay attempts | CLI turns | Wire body bytes | Outcome |
|---|---:|---:|---:|---|---|
| normal | 1 | 1 | 1 | 5,503 | success |
| 429 | 1 | 1 | 1 | 5,503 | rate_limited |
| 529 | 1 | 1 | 1 | 5,503 | transport_error |
| disconnect_before_headers | 1 | 1 | 1 | 5,503 | transport_error |
| disconnect_after_headers | 1 | 1 | 1 | 5,503 | transport_error |
| timeout | 1 | 1 | unknown | 5,503 | timeout |
| malformed_body | 1 | 1 | 1 | 5,503 | transport_error |
| max_tokens | 2 | 2 | 2 | 5,503, 5,827 | success |
| thinking_only | 2 | 2 | 2 | 5,503, 5,631 | success |
| over_bound_input | 0 | 0 | — | — | input_bound_rejected |
| repeated_output_limit | 2 | 3 | 3 | 5,503, 5,827 | dispatch_limit_rejected |

Total: **13 provider dispatches**. Every forwarded request has `max_tokens=64000`.
The third repeated-limit attempt receives HTTP 400; CLI exits 1 with no further attempt.

**Graph tests:** `52 passed, 236 deselected, 5 warnings in 29.75s`; exit 0. [Test output](P6m-graph-tests.txt).

### Final hashes

- v3 profile: `f6d96d1afec5f75c7f54c07f9b76bc12b37ef2a4d7b18fbee68f5a6a2e94c3f7`
- v3 scope: `6e8a6fdb5865f92cb10b7157734b369872058a60bb8cd996a3b1de3ddea3b19b`
- provider log: `8be990765a151c0dfabb5ff88672ec5c629af4bbe139fb88331e659cf21af018`
- invocation evidence: `7f008d39826d2f025c5a6b2060d7d4c0ac873edf7e287562a7acafa9efe8bfd0`

[Checks](P6m-final-checks.json), [invocation receipts](P6m-final-evidence.json),
[provider log](P6m-final-provider.jsonl), [hash manifest](P6m-sha256.txt).
<!-- /P6m:generated -->

The table counts actual `/v1/messages` POSTs in the fake provider JSONL.
Relay attempts include refusals. Error rows are count passes, not successful
graph extractions. The repeated-limit row's CLI may report three turns while
only two requests reached the provider; relay dispatches are the authoritative
instrument here.

**No cloud model request was made.** Base URLs and every upper/lowercase
HTTP/HTTPS/ALL proxy route only to loopback. Proxy CONNECT is refused, alternate
provider selectors are rejected, and the fake provider never forwards upstream.
No selected-source model extraction or `accept-graph.sh` was run. Changes remain
uncommitted in `unit/fp-P6g`.

This is a full serialized **byte** gate, not an Anthropic tokenizer measurement
or a claim about hidden provider formatting. Coordinator transport attestation
and Gary's exact new scope-hash approval remain separate prerequisites for
selected-source extraction; the scope's attestation remains false. See
[P6m-left.md](P6m-left.md) and [the independent review](P6m-review.md).

## Reproduction and key decisions

```sh
.venv/bin/python -B scripts/fp/probe_p6m_auth.py --prefix /private/tmp/P6m-auth-rerun
.venv/bin/python -B scripts/fp/probe_p6m_dispatch.py --prefix /private/tmp/P6m-rerun
.venv/bin/python -B -m pytest -q tests -k graph
.venv/bin/python -B scripts/fp/report_p6m_dispatch.py
```

Probes refuse to overwrite existing outputs. Freeze from an isolated copy with
absent v3 outputs using `freeze_graph_profile.py` and `graph.scope`, the new v3
selection, the pinned CLI and M3 tokenizer. Original v1/v2 files are not regenerated.
The prepared `.venv` is used because uv's default external cache is outside the
worktree's writable sandbox.

Pattern: simulation/probe first, followed by direct implementation and an
independent read-only review. A local wiki/research search found P6i/P6j/P6k/P6l;
those pinned observations and Gary's decision ground this change. General-book
KB cite: null for this exact CLI build's auth/dispatch semantics; no KB inference
tool was invoked under the fake-provider-only restriction.

Key invariant decisions and proving tests: preserve auth/entity bytes
(`test_graph_relay_preserves_bytes_auth_and_atomically_caps_parallel_dispatches`);
persist a slot before external effects and fail closed on write failure
(`test_graph_relay_persistence_failure_prevents_upstream_effect`); leave crash
state unknown and block retry
(`test_graph_live_dispatch_receipt_is_durable_before_effect_and_survives_crash`);
join all receipt writers (`test_graph_relay_exit_joins_handler_before_returning_final_receipt`);
gate measurements in full wire UTF-8 bytes and upstream dispatch slots, and
charge provider input/cache/output tokens. The eleven-case checker and its
negative tests distinguish incomplete or uninjected fixtures from a PASS.
