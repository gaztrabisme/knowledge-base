# P6i handoff — remaining coordinator work

2026-10-19. The offline P6i acceptance checks pass; no extraction was attempted.

1. Verify the exact pinned CLI/provider bound using
   [P6-transport-bound.md](P6-transport-bound.md). Retain and hash the evidence.
   Until then, keep `single_request_bound_verified: false` and
   `evidence_record: "PENDING coordinator"`.
2. If the bound is proved, place the passing record in a new selection, freeze to
   a new scope file and obtain Gary's approval of its exact SHA-256. If it cannot
   be proved, use a separately versioned and approved transport change.
3. Extraction, graph build, semantic review and independent C078 source labels
   remain coordinator work after approval. This unit authorizes none of them.

Current frozen scope: 631 parents, 662,382 M3 source tokens, cap 6,141,862
provider tokens. SHA-256:
`c68d973b97a9c8afb3e79f67675977c18181300132f9562ec3da124b9d83c5da`.
