# P6j handoff — 2026-10-20

Done: steps 1 and 2 only. Pinned assets verified, ten local fixture scenarios
completed, provider log/argv/stdin/control evidence retained, failing dispatch
verdict recorded, graph tests passed 24/24. No cloud model request was made.
All changes remain uncommitted in the P6g worktree; main checkout was not written.

The bound fails: `normal`: **2 requests**; `disconnect_after_headers`: **3 requests**; `malformed_body`: **3 requests**; `max_tokens`: **3 requests**; `thinking_only`: **3 requests**; `over_bound_input`: **2 requests**.
Actual Anthropic token counting and a conservative input error bound remain
unproved; the oversized test is explicitly on the fake-provider/M3 bases.

Left for a separately authorized unit: implement and approve a versioned bounded
transport/profile covering every dispatch and an authoritative full-request
input counter, rerun the fault matrix, then complete any later coordinator
verification. Keep `single_request_bound_verified: false` and
`PENDING coordinator`. Do not extract, edit the frozen scope in place, or run
steps 3–5/cloud confirmation under this unit. No authorized P6j probe/test run
remains pending.

Evidence: [dispatch verdict](P6j-dispatch.md), [pins/invocations](P6j-evidence.json),
[provider log](P6j-provider.jsonl), [static excerpts](P6j-static.json),
[hash manifest](P6j-sha256.txt).
