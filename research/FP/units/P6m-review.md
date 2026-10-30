# P6m independent review

Owner: coordinator / Gary. Date: 2026-10-20.

Scope: dispatch relay, adapter, durable accounting, acceptance, freezer, probes
and tests. The initial review brief targeted: bypass of the relay; lost/late receipt
writes; partial usage releasing reservations; fabricated/partial acceptance;
changed input or auth bytes; cap enlarged by doubled headroom.

One independent read-only reviewer session inspected the implementation and ran
only local HTTP/parser tests. It made no CLI/model request and no edits. Its
final verdict: **no must-fix issues remain**. Final full graph tests and the
eleven-case CLI probe are coordinator-run mechanical acceptance gates, recorded
in [P6m-dispatch.md](P6m-dispatch.md).

Verified findings and dispositions:

- **Fixed, blocking:** `ThreadingHTTPServer` defaults to daemon handlers, so
  shutdown could return before a handler's final receipt update. Set explicit
  non-daemon handlers, cancel active sockets, join writers, and add a paused
  handler regression. The reviewer reproduced the prior race locally.
- **Fixed, blocking:** an empty/partial invocation list could yield PASS.
  Require the exact eleven names/order, injection sequences, counts/outcomes,
  and pin stability. Partial development runs emit PARTIAL; negative tests
  reject incomplete and incorrectly injected evidence.
- **Fixed, advisory:** shutdown could miss a not-yet-connected upstream object.
  Add closing checks, bounded connect, socket registration/cancellation and
  `auto_open=0` to prevent an implicit reconnect after cancellation.
- **Fixed, advisory:** the concurrency test inferred admission from the last
  record, which could be a pending second request during a first-request finish
  callback. Move the durable-slot assertion to the fake upstream's append.
- **Fixed, advisory:** the rerun auth probe attributed the fixed v2 profile
  hash despite using the current scope. Use `profile_path(scope)` and retain
  the original preflight source with its exact historical hash.

Redirect rejection was also inspected: a Location response cannot send the
CLI outside the counting path. The final reviewer rerun reported 18 local
relay/parser tests passing. No review permission gate or unresolved finding
was imposed. This is an internal reversible change with a mechanical acceptance
contract; no broader multi-model judgment gate is claimed.
