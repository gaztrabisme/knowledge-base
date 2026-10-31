# P6m remaining work

Owner: coordinator / Gary. Date: 2026-10-20.

Implementation, subscription-routing preflight, v3 freeze and independent review
are complete. All eleven final-pin scenarios pass (13 provider POSTs total;
each invocation ≤2; oversized 0; third-attempt HTTP 400 fatal without retry),
and all 52 graph tests pass. Evidence is in [P6m-dispatch.md](P6m-dispatch.md).
No P6m implementation or local-verification work remains. No cloud model request, main-checkout write or
commit. The approved total is 6,141,862; the doubled reservation comes from it.

Before selected-source extraction, the coordinator still needs to attest the
exact v3 transport/profile and Gary needs to approve the exact new scope hash.
The scope retains a false attestation and pending status; no extraction
approval is inferred. The byte gate measures every serialized body, including
continuations, but does not certify Anthropic tokenization or hidden provider
formatting. Any stronger token-envelope claim needs an authoritative counter
or a proved full-request premise.

No selected-source extraction, graph-quality/C078 real-source acceptance or
publication is part of this local relay unit. Existing later-phase work remains
pending. Re-run the local probe suite after any CLI/transport/profile drift.
