# P5Lg: allow idle KB servers during the search latency check

Owner: coordinator / Gary. Date: 2026-10-31.
Workspace: `knowledge-base-wt/P5Lg`, branch `unit/fp-P5Lg`.

## Scope and decisions

- Add the explicit `--allow-idle-kb-servers` opt-in. The default continues to
  refuse every KB model worker. Opted-in KB workers are allowed only at or below
  the existing Python RSS threshold (default 4 GiB; `ps` RSS is KiB).
- Keep every other tenant rule unchanged. Record the opt-in and the number of
  allowed KB servers in each health snapshot, without process arguments.
- `scripts/fp/check-latency.sh` already forwards `"$@"`; leave it unchanged.
- Grounding: repository health/parser code, callers, and offline tests; no live
  KB search because this task explicitly prohibits model calls. No new external
  API or dependency is needed. No data-tenancy, external-effect, or recovery
  invariant is introduced by this local process-classification change.
- Pattern: coordinator-direct for the bounded change. Independent model review
  is deferred under the user's no-model instruction; offline tests and local
  diff review supply verification for this handoff.

## Verification

Unchanged baseline, using the requested interpreter:

```sh
PYTHONDONTWRITEBYTECODE=1 /Users/GaryT/Documents/Work/tools/knowledge-base/.venv/bin/python -m pytest -q -p no:cacheprovider tests/test_fp_latency.py
```

Result: **53 passed, 54 subtests passed**, exit 0. The existing
`test_other_kb_server_can_hold_mps_and_is_never_allowlisted` (now named
`test_other_kb_server_can_hold_mps_and_is_refused_by_default`) reproduces the
default refusal for small KB servers using synthetic process inventories.

Six new regression tests were run before implementation and failed on the
missing opt-in/health fields and CLI forwarding. After implementation:

```sh
PYTHONDONTWRITEBYTECODE=1 /Users/GaryT/Documents/Work/tools/knowledge-base/.venv/bin/python -m pytest -q -p no:cacheprovider tests/test_fp_latency.py tests/test_fp_latency_options.py
```

Result: **81 passed, 108 subtests passed**, exit 0 (59 latency tests plus 22
latency-options tests). No host probes or live searches: process inventories,
memory readings, oMLX status, models, and timings are synthetic or mocked.

Verified contracts:

- Default KB refusal holds for module and script launch identities at both
  small and large RSS values.
- Opted-in KB workers at or below the threshold pass, including exactly 4 GiB
  and a configured 10 GiB. One KiB above 4, 2, or 0.5 GiB refuses.
- Loaded/loading oMLX, training scripts, torch, MLX, Ollama, llama.cpp, LM Studio,
  generic Python workers, and other latency checkers retain their refusals.
  Existing MCP tooling exemptions remain unchanged.
- Successful receipts contain `allow_idle_kb_servers` and `kb_servers_allowed`
  in both `health_before` and `health_after`, including false/zero defaults
  and changing allowed counts of one then two. Refused receipts count only
  exempted KB workers. Synthetic secret arguments never enter receipts.
- The CLI shares the configured health source with the live adapter (including
  its warmup check) and the before/after checks. `find_gpu_tenants` retains its
  list return type; a shared internal scan supplies the allowed count.

Additional checks passed:

```sh
ruff check --no-cache --select E9,F63,F7,F82 scripts/fp/check_latency.py scripts/fp/latency_health.py tests/test_fp_latency.py
git diff --exit-code -- scripts/fp/check-latency.sh
git diff --check
```

Local diff review found no change to other tenant predicates, RSS units,
default refusal behavior, or argument privacy. Independent model review remains
deferred under the no-model instruction. Wiki lint has only its existing seven
findings: the 652-line shared log and six undated pages; this narrow change does
not rotate or rewrite unrelated wiki history.

Changes are **uncommitted** in this worktree. No live latency check, model call,
commit, merge, push, process termination, or main-checkout write occurred.

## Next

The coordinator can run the following in this worktree on a quiet Mac. This
command was **not executed** in P5Lg:

```sh
bash scripts/fp/check-latency.sh --allow-idle-kb-servers
```

Live latency acceptance remains with the coordinator; the offline acceptance
criteria above are satisfied.
