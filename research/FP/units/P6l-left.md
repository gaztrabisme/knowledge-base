# P6l remaining work

Owner: coordinator / Gary. Date: 2026-10-20.

The v2 candidate, byte pre-check, durable doubled reservation, usage/turn audit,
scope refreeze and prescribed ten-scenario harness are implemented. V1 is
preserved and the final evidence is in [P6-transport-bound-v2.md](P6-transport-bound-v2.md).
Changes are uncommitted. No cloud model request; `accept-graph.sh` is not run.

**The hard two-provider-request requirement is not achieved.** Repeated
`max_tokens` replies produce four requests; explicit `--max-turns 1` also
produces four. The adapter detects this after completion and keeps the full
reservation. The ten original fault scenarios (fault once, then normal) pass
their count checks, but cannot overrule this counterexample.

Still required before extraction:

1. Enforce a shared dispatch guard before request three can reach any provider
   across CLI recovery, background and retry paths. A local guard around
   `claude -p` is a candidate; it is additional transport work, not implemented
   here. An optional scope question was sent to Gary while the independent
   evidence was completed. No answer is inferred from elapsed time.
2. Bound every continuation input, including accumulated output, with an
   authoritative provider counter or a proved conservative full-input premise.
   The 50,000-byte measured margin alone is not a universal proof.
3. Version/refreeze changed transport assets, rerun these ten cases **and** the
   retained repeated-limit counterexamples, and obtain coordinator attestation
   plus Gary's exact scope-hash approval. The current scope review is false.

The freezer's unchanged forecast-plus-headroom calculation produces a candidate
cap of **7,205,862**, up **1,064,000** from v1's **6,141,862**. This was reported
explicitly; no running job or approval is transferred to the larger cap. If
Gary requires the original numerical cap for a later job, its separately frozen
scope must explicitly retain it. Unattempted units remain pending.
