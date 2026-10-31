# Branch log: unit/fp-P1g6

- 2026-10-31 FP P1g6: repeated the merged-main baseline failure with the
  existing pinned runtime. Traced all three new strict-artifact mismatches to
  P5Lg owner commit `d2c2bf3` (merge `887b69b`); extended the existing verifier
  for a bound exact-file batch and separately approved the new checker bytes.
  Original approval records and frozen baseline/inventory remain unchanged.
  All local hashes pass; local Qdrant and SSH connections are sandbox-denied.
  [Findings, exact fingerprints and coordinator command](../research/FP/units/P1g6-run.md).
  No model call, main-checkout write, commit, merge or push.
- 2026-10-31 FP P1g6 verification: all 109 tests pass (29 exact-approval and
  80 existing baseline cases), including altered bytes, tampered/rebound
  records and all other locked-artifact hash probes. Ruff, verifier Bandit,
  independent mechanical digest checks and diff whitespace checks pass.
  Wiki lint exits 0 with seven existing findings. Connected Mac/bppc
  verification remains for the coordinator outside the sandbox; no connected
  PASS is claimed. Changes remain uncommitted.
