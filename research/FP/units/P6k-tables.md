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

