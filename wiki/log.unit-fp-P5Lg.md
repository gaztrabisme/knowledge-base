# Branch log: unit/fp-P5Lg

- 2026-10-31 FP P5Lg: added the explicit idle-KB-server opt-in, bounded by the
  existing Python RSS threshold. Health snapshots record the flag and allowed
  KB count without process arguments; default KB refusal and all other tenant
  rules remain intact. The shell wrapper is unchanged. All 81 focused tests
  and 108 subtests pass, as do targeted Ruff and diff checks.
  [Evidence and coordinator handoff](../research/FP/units/P5Lg-run.md).
  Live acceptance and independent model review remain with the coordinator.
  No model call, live check, main-checkout write, commit, merge, or push;
  changes are uncommitted.
