# Branch log: unit/fp-P1g5

- 2026-10-30 FP P1g5: traced the sole initial strict-artifact mismatch to owner
  commits `aec5a58` and `a88491a`; added exact `.gitignore` and separate checker
  instrument amendments without refreshing the frozen lock. The connected
  Mac/bppc gate passed with the isolated pinned runtime. Tests are in progress.
  [Evidence and handoff](../research/FP/units/P1g5-run.md). No model call or
  main-checkout write; changes uncommitted.
- 2026-10-30 FP P1g5 completion: 97 distinct tests passed (17 new amendment
  cases, 80 existing baseline cases), including strict-hash discrimination
  for all 219 unrelated locked artifacts. The final connected check exited 0
  after the path-confinement regression. Ruff, verifier Bandit and diff checks
  passed. Wiki lint reports only the existing log cap and six undated pages.
  Uncommitted work is ready for coordinator review; use the report's pinned
  `FP_PYTHON` because the default jsonschema version differs from the baseline.
