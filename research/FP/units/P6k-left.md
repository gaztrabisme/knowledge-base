# P6k handoff — 2026-10-20

Owner: coordinator / Gary. Operator: Codex. **All authorized P6k work is complete.**
Eight environment passes × all ten unchanged P6j scenarios completed; 114
inference dispatches reconciled from provider logs. Byte inspection identified
the 3072 phone-notification classifier and its summary switch. Every pin,
original argv/stdin/prompt, seven controls and 300-second timeout verified.

**No tested variable set qualifies.** The smallest useful pairs remove the
classifier and post-header/malformed stream replacement but still dispatch
twice on `max_tokens` and `thinking_only`. The disable-thinking triple has the
same counts. Every pass dispatches the oversized fixture (one or two requests,
never the required zero). No cloud model request was made; external CONNECT
attempts were refused by the original non-forwarding loopback proxy.

[Report](P6k-dispatch.md) contains all eight full tables, the exact proposed
profile JSON Patch (partial mitigation only), and a proposed adapter pre-check:
`max(ceil(2.5 * combined_M3_Qwen_tokens), known_input_JSON_bytes) + 50,000 <= 1M`.
That allows at most 380,000 combined / 379,372 source Qwen tokens with the pinned
prompt and rejects the oversized fixture at a reserve of 2,801,605. It is an
empirical conservative policy, not a proved Anthropic-token error bound.

Graph tests: **24 passed, 236 deselected**, five existing deprecation warnings,
exit 0. All changes remain **uncommitted** in this worktree. Profile, adapter,
prompt, extraction code, frozen scope and selection were not edited. No main
checkout write was made. Keep `single_request_bound_verified: false` and
`PENDING coordinator`.

No P6k probe or test remains pending. Left for a separately authorized unit:
coordinator decision on the proposed partial profile controls; implement a
versioned shared single-dispatch budget and adapter input pre-check, establish
authoritative/proved-conservative all-fields provider admission, freeze new
pins/scope, rerun the fault matrix, and obtain approval before extraction.

Evidence: [checks](P6k-checks.json), [static bytes](P6k-static.json),
[hash manifest](P6k-sha256.txt). Per-pass provider/evidence links are in the
report. Original P6j harness and assets remain unchanged.
