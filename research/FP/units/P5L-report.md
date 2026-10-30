# P5L — query latency against Gary's limit

Owner: P5L / coordinator. Started 2026-10-16 on `unit/fp-P5L`.

The 2026-10-19 P5Lb addendum below supersedes the original conservative process
guard. The 2026-10-20 P5Lc addendum supersedes the original timing and receipt
behavior. The P5Ld addendum supersedes P5Lc's search instrumentation and timing
boundaries. The earlier implementation and verification records remain historical.

## Scope and acceptance

Record Gary's choice-10 decision (warmed live `developer_knowledge` search median
at most 150 ms), reuse `scripts/bench_latency.py` for measurement, and provide
`bash scripts/fp/check-latency.sh` with a JSON receipt. Refuse a busy GPU tenant
or `memory_pressure` free below 20%. The coordinator runs the timed check in a
quiet Mac window outside the sandbox; this unit must not run it.

## Key decisions

- Pattern: coordinator-direct for one bounded checker; fake timing tests cover
  the threshold and resource refusals. Review will inspect wrong-reason passes.
- Grounded: read the existing `scripts/bench_latency.py`; preserve its real
  `hybrid_search(..., top_k=10, rerank=True)` timing and separate embed timing.
  Repository references, configuration, and resource coordination are the
  substrate for this operational task; no live KB search or new ML decision.
- The user requests this report first and prohibits `wiki/` edits. This report
  is the durable build record in place of skill-default wiki updates.
- No timed benchmark, Qdrant writes, oMLX calls, commits, merges, or pushes.
  Protected application and dependency files remain outside the edit scope.

## Implementation and decisions

- Recorded Gary's approval, date, provenance and 150 ms median limit in
  `data/bench/latency-limit-2026-10-16.json`. The reference arrays match
  `data/bench/gate-v11.json`; `data/bench/gate-v11.md` explains their method.
  Those old measurements time **embedding alone**, with oMLX busy. They inform
  the decision but are not full-search latency or P5L acceptance evidence.
- Extracted the existing warmup and timing loop into
  `scripts/bench_latency.py:measure_queries`; its original CLI uses that same
  function. No second timing implementation was added. Full search remains
  `hybrid_search(query, client, top_k=10, rerank=True)`, timed by
  `time.perf_counter` in milliseconds after the separate embed-only sample.
  The optional post-warmup guard runs outside every timed interval.
- Fixed workload: all **438** hard queries in their existing file order, once
  each. The decision records the file path and SHA-256
  `16641565b1f299716f2a4605bc273fe09b07c591f8dd3d0c66ee6e6897cb6cb1`.
  This uses the entire varied workload rather than a small prefix, and more
  observations than the 100-query references, reducing individual outlier
  influence on the median. It does not establish a confidence interval or
  guarantee repeatability under load.
- `config.py` specifies collection/model; `KB_DEVICE` is read directly by the
  embedder and search reranker. The checker selects `KB_DEVICE=cpu`, which the
  brief permits. It refuses model loaders that do not explicitly honor that
  setting, then verifies both loaded model devices are CPU after warmup.
  The receipt also records actual model devices and CPU thread count.
- The live adapter constructs a local **server-only** Qdrant client and reads
  the `developer_knowledge` alias, its physical collection and vector dimension.
  It passes that client to normal search instead of using `get_client`, whose
  embedded fallback could touch local Qdrant storage. No Qdrant write method is
  used. Alias/runtime identity is checked again after timing.
- Memory/GPU checks run before runtime setup, after warmup, and after sampling.
  Free memory below 20% refuses; exactly 20% is allowed. Missing/unparseable
  resource evidence refuses. Resident known inference services and **all other
  Python workers**, including KB servers, are treated as possible GPU tenants.
  This deliberately also refuses CPU-only Python workers whose device cannot
  be established from launch identity. Only this checker is exempt.
- No canonical tenant lease was found in this worktree or the inspected local
  guidance. The coordinator was asked for one; no response was available at
  implementation completion. The selected guard reads process launch identity
  without calling any model service. It ignores model names mentioned only in
  prompts/search arguments and never prints process arguments or environments.
- A run atomically invalidates any old PASS before starting, then writes its
  final receipt. An interruption therefore cannot leave the previous run as
  apparent acceptance. Library exception details are suppressed to avoid
  exposing credentials. Invalid/incomplete samples, empty results, drifted
  workloads and changing alias identity refuse rather than pass.
- Verdict uses the **unrounded** full-search median and `<= 150`. p95 is reported
  using nearest rank (`ceil(0.95*n)-1` in sorted samples); p95 is not an added
  acceptance limit. Raw full-search and isolated-embed samples are retained.

## Verification

Offline checks completed on 2026-10-16:

- `PYTHONDONTWRITEBYTECODE=1 PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 /Users/GaryT/Documents/Work/tools/knowledge-base/.venv/bin/python -m pytest tests/test_fp_latency.py -q`
  → **23 passed, 8 subtests passed**. These use fake timings, fake model/client
  modules and fake host evidence; no timed live benchmark is invoked.
- Cases cover equality at 150 ms; a value just above it; p95 reporting without
  an extra gate; busy GPU/memory refusal before timing; post-warmup CPU/memory
  enforcement; invalid/empty samples; query hash and alias drift; server-only
  client behavior; credential suppression; process-name false positives and
  generic/Framework Python workers; interrupted/stale receipts; and preservation
  of the original benchmark warmup, timing order and search options.
- `bash -n scripts/fp/check-latency.sh`, shell entry point `--help`, original
  benchmark CLI `--help`, and `git diff --check` pass.
- Independent cold code review (`latency_review`) reproduced wrong-reason-pass
  and false-refusal cases. Fixed alternate-loader GPU selection, prompt-driven
  process matching, stale PASS receipts on interruption, and Framework Python
  casing. Final review: no remaining consequential defects; reviewer separately
  ran all 23 offline tests and fake device/refusal probes.
- Initial tree was clean on `unit/fp-P5L`. Final changed paths are this report,
  the decision JSON, benchmark extraction, shell/Python checker, resource guard,
  and its tests. No protected tracked file was edited; no commit, merge or push.

## Coordinator handoff

In a quiet Mac window, outside the sandbox, run from this worktree:

```sh
bash scripts/fp/check-latency.sh
```

The wrapper uses the worktree venv or the shared main-checkout venv, then
`python3` as fallback; `FP_LATENCY_PYTHON` can select an existing runtime. It
does not install dependencies. Models must already be cached; Hugging Face
offline mode is set. Qdrant must be reachable locally with the live alias.

Default receipt: `data/bench/latency-receipt-P5L.json`. A different output file
can be selected with `--receipt /path/to/receipt.json`. Exit **0** means measured
median meets the limit, **1** means it exceeds the limit, and **2** means the run
was refused or invalid. The receipt contains timestamps, limit/workload and
instrument hashes, collection, embedder ID, device, median, p95, n, raw samples
and resource evidence; refused runs contain a reason instead of an accepted
measurement.

The process inventory is a conservative guard, not proof that every possible
native GPU workload is absent. Health snapshots also cannot rule out brief load
between them. Stop unrelated workers and wait for the owners of any reported
tenants; the checker never stops them. The coordinator still owns the quiet
window and may supply a canonical lease signal for future guard refinement.

**State: implementation and offline verification complete; live acceptance
pending coordinator execution.** No live latency value or live acceptance
receipt was produced by this unit. No timed benchmark, host resource probe,
model inference, GPU operation, oMLX call or Qdrant access was performed here.

## P5Lb addendum — narrower GPU tenant guard (2026-10-19)

Owner: P5L / coordinator. Worktree `unit/fp-P5L`, starting commit `045bbe7`.
The pre-existing untracked refusal receipt is preserved. The main checkout and
wiki are untouched; this existing unit report remains the durable build record.

### Key decisions and reproduction

- Pattern: coordinator-direct for the bounded guard change, with independent
  cold review of wrong-reason quiet results and credential handling.
- Grounded: existing checker, tests, refusal receipt and Huy's machine rule in
  the P5Lb brief. This is a host-specific operational policy, not a new ML or
  retrieval decision; no live KB/model query was needed.
- The unchanged suite passed 23 tests. An offline reproduction with oMLX,
  subagent MCP, KB MCP, pyright and resource_tracker launch identities returned
  all six as tenants, confirming the reported name-only false refusals.
- oMLX now requires `models_loaded > 0` or `models_loading > 0` from authenticated
  `GET http://127.0.0.1:8000/api/status`. The key is read from
  `~/.omlx/settings.json` at `auth.api_key` and never returned or printed. One
  status read serves every oMLX PID in a snapshot. Missing/invalid counters,
  settings or HTTP results refuse with an explicit unknown-occupancy reason.
  A fixed localhost HTTP connection refuses redirects and never uses a proxy.
- Generic Python workers count only above `--python-rss-gb` (default 4 GiB),
  excluding the documented MCP/tooling launch identities. `ps` RSS is KiB;
  comparisons use `GiB * 1024**2`, strictly greater than the threshold. This
  is the requested proxy for residency, not direct GPU device attribution.
- Known LM Studio, MLX and training identities remain tenants at any RSS.
  Python options with separate values and existing executable paths containing
  spaces preserve classification. Arbitrary prompt/search arguments do not
  influence matching. The threshold reaches the before, after-warmup and after
  health snapshots. Memory-pressure parsing and the 20% refusal boundary remain
  unchanged.

### Verification and remaining acceptance

- `PYTHONDONTWRITEBYTECODE=1 PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 FP_PYTHON=/Users/GaryT/Documents/Work/tools/knowledge-base/.venv/bin/python /Users/GaryT/Documents/Work/tools/knowledge-base/.venv/bin/python -m pytest tests/test_fp_latency.py -q`
  → **34 passed, 31 subtests passed**. Tests include all 20 receipt PIDs with
  the process families identified by the brief and synthetic small RSS values;
  the receipt contains no original argv/RSS, so those values are fixtures.
  Cases cover idle 0/0 status, loaded/loading refusal, 10 GiB Python refusal,
  tooling allowlisting, RSS boundaries/configuration, status failure and
  authentication, invalid counters, HTTP errors/redirects and secret suppression.
- `git diff --check` and read-only health CLI `--help` pass. AST comparisons
  confirm `parse_memory_pressure` and `require_quiet` are unchanged.
- Independent cold review found and reproduced Python option parsing, spaced
  executable parsing and bearer redirect issues. All were fixed and re-probed;
  final review reports no remaining material findings in scope.
- The required read-only command was attempted from this Mac worktree:

  ```text
  $ python3 scripts/fp/latency_health.py
  REFUSED: cannot read memory_pressure or GPU tenant process inventory
  ```

  Exit 2. A separate read-only probe confirmed `memory_pressure` exits 0 and
  `/bin/ps` raises `PermissionError` (errno 1). A separate read-only
  localhost probe also returned `PermissionError` (errno 1). No tenant list or
  live quiet verdict could be obtained here. The coordinator must rerun this
  read-only command outside the sandbox to complete host verification.
- `check-latency.sh` was not run. No benchmark, model load, process termination,
  main-checkout write, commit, merge or push was performed. Changes remain
  uncommitted for the coordinator; live latency acceptance still needs its
  booked quiet slot.

## P5Lc addendum — incremental stage timings and run budget (2026-10-20)

Owner: P5L / coordinator. Worktree `unit/fp-P5L`, starting commit `ba02d68`.
The existing untracked `data/bench/latency-receipt-P5L.json` is preserved. This
report remains the unit's durable build record; no main-checkout or wiki edits.

### Key decisions and behavior

- Pattern: coordinator-direct implementation with offline fake-searcher tests
  and independent cold review. Grounded: the existing benchmark, search path,
  decision file, unit report and tests. This is operational instrumentation of
  the existing pipeline, with no new ML decision or live KB search.
- Invariant: a completed query's JSONL row is flushed before the next search;
  `test_profiled_search_writes_each_line_before_next_query_and_reports_progress`
  reads the file from inside the next fake search. An expired budget never
  returns PASS, including expiry on the final query, proved by
  `test_budget_on_final_query_still_cannot_pass`.
- `hybrid_search` accepts an optional `timings_ms` output dictionary. Its embed
  time measures its actual query embedding. Retrieval includes sparse encoding,
  dense/sparse prefetch, Qdrant fusion and result assembly. Rerank measures the
  cross-encoder path and cutoff. The caller still times the complete search,
  including parent deduplication and small instrumentation overhead. All raw
  values use `time.perf_counter` in milliseconds, without rounding.
- The FP gate opts into stage profiling through the shared `measure_queries`
  instrument. It no longer runs a second isolated embed for every measured
  query. The existing standalone benchmark CLI retains its isolated-embed
  behavior. Both paths retain warmup and the normal full search with
  `top_k=10, rerank=True`; no retrieval or ranking policy changed.
- A receipt at `example.json` gets a sibling `example.timings.jsonl`. Each row
  has `query_index` (one-based), `query`, `embed_ms`, `retrieval_ms`, `rerank_ms`,
  `total_ms` and `result_count`. The receipt names it as `timings_file`. Rows are
  flushed immediately, outside timed intervals, and include an empty-result
  diagnostic before that run refuses. A new valid run truncates its sidecar.
- Every 25 completed queries stdout reports `n/measured workload`, running
  median and nearest-rank p95 for total, embed, retrieval and rerank, with flush.
  Final stdout and JSON receipt report the same statistics. Existing
  `median_ms`, `p95_ms`, `embed_median_ms` and raw-array fields are retained;
  added summaries are `embed_p95_ms`, `retrieval_median_ms`, `retrieval_p95_ms`,
  `rerank_median_ms` and `rerank_p95_ms`. The receipt also hashes the checker
  and instrumented search implementation.
- `--max-seconds` defaults to **2400** (40 minutes), including setup, warmup,
  measurement and post-run validation. Finite positive budgets are required.
  A monotonic deadline and POSIX timer stop active Python work on expiry,
  returning **2** with status **INCOMPLETE**, the measured `n`, raw samples and
  per-step median/p95. With no completed queries, `n=0` and summaries are null.
  The active unfinished query is excluded. Normal full runs still PASS only
  when the unrounded total median is `<=150 ms`; FAIL remains exit **1**.
- Python can defer signal handling while a native extension is running until
  it returns. The 2400-second default leaves five minutes in the stated
  45-minute slot, but this is not an external hard process watchdog. No live
  timing or native-call interruption claim is made by these offline tests.
- Cold review reproduced a worker-thread signal race in an initial OS-mask
  approach. The final Python handler records expiry and defers its exception
  only during the brief journal/column commit; it checks the deadline
  immediately afterward. The worker-thread and same-thread regression tests
  require a complete row and equally sized partial arrays.

### Verification and handoff

- Baseline: **34 passed, 31 subtests passed**. Added fake-searcher tests cover
  incremental visibility, progress, stage summaries, active-query and warmup
  expiry, zero-sample statistics, invalid budgets, final-query expiry, signal
  restoration and row consistency with an existing worker thread. A separate
  test loads the actual search implementation with fake model/client modules
  and a controlled clock to verify embed/retrieval/rerank timing boundaries.
- Verification command:

  ```sh
  PYTHONDONTWRITEBYTECODE=1 PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 \
    FP_PYTHON=/Users/GaryT/Documents/Work/tools/knowledge-base/.venv/bin/python \
    /Users/GaryT/Documents/Work/tools/knowledge-base/.venv/bin/python \
    -m pytest tests/test_fp_latency.py -q
  ```

  Result: **44 passed, 36 subtests passed**.
- Independent cold review reran the threaded reproduction after the fix:
  INCOMPLETE/exit 2, one journal row, all five arrays length one and correct
  stage statistics. Review reports no remaining material findings and
  independently reproduced the 44-test result.
- `git diff --check`, Python checker `--help`, existing benchmark CLI `--help`
  and `bash -n scripts/fp/check-latency.sh` pass. The shell entry point itself
  was not executed. All test receipts and sidecars were written in temporary
  directories; no live receipt was generated or replaced.
- Changes remain uncommitted. No live search, benchmark, model load, Qdrant
  access, host probe, oMLX call, process termination, merge or push was run.
  The coordinator still owns the booked quiet slot and live acceptance.

## P5Ld addendum — benchmark-local stage timings (2026-10-20)

Owner: P5L / coordinator. Worktree `unit/fp-P5L`; P5Lc changes were already
uncommitted at entry. This report remains the durable build record.

### Decisions and implementation

- Pattern: coordinator-direct with deterministic fake-clock tests and a
  mechanical protected-file gate. The shared timing loop is one bounded change;
  parallel implementation would overlap the same files. Grounded: the existing
  benchmark, search implementation, unit report and tests; no additional KB
  theory or ML decision is involved.
- Restored `knowledge_base/search.py` byte-for-byte from HEAD, removing every
  P5Lc timing addition. The production search API has no timing parameter.
- `scripts/bench_latency.py:profile_search_steps` temporarily wraps the search
  module's `embed_texts`, `text_to_sparse_vector` and `_rerank`, plus the supplied
  client's `query_points`, inside the checker process. Each wrapper records
  `time.perf_counter` deltas in milliseconds, accumulating repeated calls and
  resetting stage counters for each measured query. The FP live adapter supplies
  its actual search module to this shared benchmark instrument.
- Retrieval now sums sparse encoding and Qdrant's dense/sparse fused query.
  Python prefetch construction, result assembly, parent deduplication and wrapper
  overhead remain in total latency. No residual subtraction is used. The real
  search test proves 1 ms embed, 5 ms retrieval, 4 ms rerank and 15 ms total with
  a 5 ms parent-deduplication fixture; an extra query adds a second sparse encode
  for 7 ms retrieval. An empty result records zero rerank time.
- Hooks are installed after warmup and restored on normal completion, stage or
  journal-callback errors, and budget interruption. Inherited client methods
  return to being inherited, with no instance override left behind. The ordinary
  benchmark CLI retains its isolated-embed measurements and existing arguments.
- Preserved P5Lc's flushed per-query JSONL, progress every 25 queries, per-step
  summaries, `--max-seconds`, INCOMPLETE receipts and deadline/journal regression
  coverage. The pre-existing untracked receipt is unchanged.

### Verification and handoff

- Baseline: **44 passed, 36 subtests passed**. Final P5L suite:

  ```sh
  PYTHONDONTWRITEBYTECODE=1 PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 \
    FP_PYTHON=/Users/GaryT/Documents/Work/tools/knowledge-base/.venv/bin/python \
    /Users/GaryT/Documents/Work/tools/knowledge-base/.venv/bin/python \
    -m pytest tests/test_fp_latency.py -q
  ```

  Result: **47 passed, 41 subtests passed**. Tests use fake search modules or
  load the unchanged search implementation with fake dependencies; no test
  passes a timing-output argument. Added checks cover per-query counter reset,
  repeated sparse encoding, hook identity restoration after errors and budget
  expiry, and inherited client-method restoration.
- `git diff --quiet knowledge_base/search.py knowledge_base/config.py
  knowledge_base/embedder.py knowledge_base/index.py` exits **0**. All four
  protected files are byte-identical to HEAD. `git diff --check` passes.
- Changes remain uncommitted. `check-latency.sh` was not run. No live benchmark,
  model load, Qdrant access, host probe or receipt replacement was performed.
