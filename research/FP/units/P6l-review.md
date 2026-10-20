# P6l code review

Owner: coordinator / Gary. Date: 2026-10-20. Implementer: root Codex.
Independent read-only reviewer: `review_p6l`; two review passes. No reviewer
file edits or CLI/model requests. This is internal code review, not independent
provider certification or extraction approval.

Pre-registered weaknesses: reservation release after incomplete usage;
crash/restart state; turn-vs-dispatch counting; byte admission versus later
continuation input; a narrow fault harness appearing to prove a universal bound.

Verified findings and disposition:

- **P1, fixed:** a failed continuation could retain a model and partial usage.
  Every transport error now marks charged usage unknown, preserving diagnostic
  aggregates while retaining the full 2,128,000-token reservation. Regression:
  `test_graph_failed_continuation_with_model_keeps_partial_usage_unknown`.
- **P2, fixed:** the offline acceptance Python entry point omitted the new
  transport test module. It now includes it. `accept-graph.sh` was not run.
- **Rate-limit regression, fixed:** clearing the inherited v1 two-turn failure
  also cleared a distinct rate-limit status. The override now applies only to
  the inherited `transport_error`; the two-turn `429 rate limited` test retains
  its failure and unknown usage.
- **Universal bound, open / blocker:** repeated output-limit responses cause
  four requests, including with explicit `--max-turns 1`. The final logs retain
  this disconfirmation. Post-completion detection cannot prevent dispatches.
  The proposed switches and ten original scenarios do not qualify the target.
- **Input premise, open:** the guard counts controlled canonical UTF-8 bytes
  plus measured CLI overhead margin. Later response history and true Anthropic
  tokenization remain outside a proved universal bound. The report and pending
  scope preserve this limitation.

The review found the expected accounting and false-green seams. Code fixes are
covered by the graph suite; empirical transport evidence is reconciled to
provider logs. No release or universal transport-bound claim is made.
