"""Validate completed P6j local logs and render the coordinator's failing verdict."""
from collections import Counter
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'scripts/fp'))
from probe_p6j_dispatch import SCENARIOS, encoded
sys.path.insert(0, str(ROOT))
from knowledge_base.graph.scope import DEFAULT_SCOPE, load_scope, verify_profile

UNITS = ROOT / 'research/FP/units'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    evidence_path = UNITS / 'P6j-evidence.json'
    evidence = json.loads(evidence_path.read_text())
    log = UNITS / 'P6j-provider.jsonl'
    rows = [json.loads(line) for line in log.read_text().splitlines()]
    cases = evidence['invocations']
    assert [c['scenario'] for c in cases] == SCENARIOS
    profile = verify_profile(load_scope(DEFAULT_SCOPE, ready=False))
    for name, item in evidence['pins'].items():
        assert sha(Path(item['path'])) == item['sha256'], name
    table, failures = [], []
    for case in cases:
        name = case['scenario']
        requests = [r for r in rows if r['scenario'] == name and r['kind'] == 'inference']
        count = len(requests)
        assert count == case['dispatches']
        assert [r['ordinal'] for r in requests] == list(range(1, count + 1))
        assert sum(r['kind'] == 'run_start' and r['scenario'] == name for r in rows) == 1
        assert sum(r['kind'] == 'run_end' and r['scenario'] == name for r in rows) == 1
        assert all(r['peer'] == '127.0.0.1' and r['host'] == case['provider_base_url'].split('//')[1] for r in requests)
        assert all(r['model'] == 'claude-haiku-5-5' for r in requests)
        assert all(type(r['max_tokens']) is int and 0 < r['max_tokens'] <= 64000 for r in requests)
        assert case['effective_controls'] == profile['transport_environment']
        assert hashlib.sha256(encoded(case['argv'])).hexdigest() == case['argv_sha256']
        fail = count > (0 if name == 'over_bound_input' else 1)
        if fail:
            failures.append(dict(scenario=name, dispatches=count))
        case['requests_from_provider_log'] = [{k: r[k] for k in (
            'ordinal', 'body_sha256', 'body_bytes', 'input_utf8_bytes', 'fixture_input_tokens',
            'max_tokens', 'stream', 'model')} for r in requests]
        limits = ', '.join(str(r['max_tokens']) for r in requests) or '—'
        sizes = ', '.join(f"{r['input_utf8_bytes']:,}" for r in requests) or '—'
        status = case.get('execute_result', {}).get('transport_status') or 'success'
        outcome = f"exit {case['returncode']}; {status}" if case['returncode'] is not None else '300 s timeout; usage unknown'
        table.append(f"| `{name}` | {count} | {limits} | {sizes} | {'yes' if count >= 2 else 'no'} | {outcome} | {'FAIL' if fail else 'count passes'} |")
    assert failures, 'This report is specifically the observed failing P6j result'
    from tokenizers import Tokenizer
    source = 'P6j synthetic offline source. Alpha uses Beta.\n' + 'x ' * 1_100_001
    source_bytes = len(source.encode())
    source_tokens = len(Tokenizer.from_file(evidence['pins']['tokenizer']['path']).encode(
        source, add_special_tokens=False).ids)
    over_bound = next(c for c in cases if c['scenario'] == 'over_bound_input')
    assert hashlib.sha256(source.encode()).hexdigest() == over_bound['stdin_sha256']
    assert source_bytes == 2_200_049 and source_tokens == 1_100_014
    blocked = Counter(r['target'] for r in rows if r['kind'] == 'blocked_proxy_connect')
    evidence.update(
        completed_at=datetime.now(timezone.utc).isoformat(),
        verdict='bound does not hold', failing_scenarios=failures,
        model_observed=sorted({r['model'] for r in rows if r['kind'] == 'inference'}),
        cli_provider_reported=sorted({v['provider'] for c in cases
                                     for v in (c.get('cli_result') or {}).get('modelUsage', {}).values()
                                     if isinstance(v, dict) and v.get('provider')}),
        provider_log=dict(path=str(log.relative_to(ROOT)), sha256=sha(log)),
        static_inspection=dict(path='research/FP/units/P6j-static.json', sha256=sha(UNITS / 'P6j-static.json')),
        graph_tests=dict(command='UV_CACHE_DIR=/private/tmp/P6j-uv-cache uv run pytest -q tests -k graph',
                         exit_code=0, result='24 passed, 236 deselected, 5 warnings in 22.69s',
                         original_command_issue='Default uv cache was outside sandbox access; only UV_CACHE_DIR changed for the successful test run.'),
        cloud_model_requests_made=False,
        no_cloud_evidence='All inference requests received by the fixture have loopback peer/Host. External proxy CONNECTs were refused with 502, without forwarding or TLS tunneling. No cloud model request was delivered.',
        blocked_external_connects=dict(blocked),
        over_bound_source=dict(stdin_utf8_bytes=source_bytes, m3_qwen_source_tokens=source_tokens,
                               m3_add_special_tokens=False,
                               fixture_token_basis='UTF-8 bytes of the complete canonical input object',
                               anthropic_provider_tokens=None,
                               limitation='This exceeds 1M fixture tokens and M3 tokens. No offline instrument establishes the actual Anthropic token count or an error bound.'),
        single_request_bound_verified=False,
        unchanged=['CLI binary', 'profile', 'prompt', 'validator', 'adapter', 'tokenizer',
                   'seven transport controls', 'production argv', '300-second timeout',
                   'frozen selection/scope and pending review'])
    evidence_path.write_text(json.dumps(evidence, indent=2, ensure_ascii=False) + '\n')
    failed_text = '; '.join(f"`{r['scenario']}`: **{r['dispatches']} requests**" for r in failures)
    report = f'''# P6j offline dispatch verification

Owner: coordinator / Gary. Reviewer: Codex. Completed 2026-10-20.
Only steps 1 and 2 of [P6-transport-bound.md](P6-transport-bound.md) were run.

**Verdict: bound does not hold.** {failed_text}.
The over-bound row requires zero dispatches. Other rows require at most one.
`single_request_bound_verified` remains **false**; graph extraction remains pending.

## Dispatches observed by the fake provider

Source log: [P6j-provider.jsonl](P6j-provider.jsonl), SHA-256 `{sha(log)}`.
Every count below is the number of `/v1/messages` POSTs in that log, including
secondary inference calls. Limits and sizes are in dispatch order.

| Scenario | Inference dispatches | Wire max_tokens | Full input UTF-8 bytes / fixture tokens | Second dispatch received | Process / execute outcome | Count verdict |
|---|---:|---|---|---|---|---|
''' + '\n'.join(table) + f'''

The size column uses the fixture's explicit tokenizer: one UTF-8 byte per token
over every canonical request input field, including system, messages, tools,
thinking and metadata; only model, max_tokens and stream are excluded. Raw HTTP
body byte lengths and SHA-256 are also logged. **These are not measured Anthropic
tokens.** The oversized source has 2,200,049 UTF-8 bytes and 1,100,014 frozen M3
Qwen tokens (`add_special_tokens=False`); its complete received request size is
in the table. Neither instrument proves the actual Anthropic count. The real
provider-token admission guarantee is independently **unproved**, with no known
conservative error bound. No token-count endpoint call was observed.

## Exact execution and fault method

[P6j-evidence.json](P6j-evidence.json) records the CLI, profile, prompt, validator,
adapter, tokenizer and scope hashes, the full actual argv and its canonical-JSON
hash for each invocation, stdin/prompt hashes, fresh temporary cwd, seven
effective controls, process outcomes and sanitized CLI result accounting.
`verify_profile(load_scope(DEFAULT_SCOPE, ready=False))` passed before the runs
and again after them. The executable remains 2.1.303, SHA-256
`{profile['cli_sha256']}`. The profile remains SHA-256
`{evidence['pins']['profile']['sha256']}`.

The harness calls unchanged `knowledge_base.graph.extract.execute`, which calls
the byte-pinned M6C adapter, in a fresh `fp-graph-*` temporary directory with the
production 300-second timeout. The subprocess observer records arguments then
delegates to the original `subprocess.run` without changing arguments, source,
timeout or seven controls. One fresh CLI process and server port are used per
scenario. `ANTHROPIC_BASE_URL` points to the server bound to `127.0.0.1`; a dummy
API key is supplied. Peer/Host and serialized model `claude-haiku-5-5` prove that
the CLI actually dispatched to this fixture. Credentials and inherited
environment values are not logged.

Each fault is injected into the first inference dispatch. Any later dispatch
is **allowed and answered normally**, including the next retry/replacement.
The observer never rejects a second inference request. Both streaming SSE and
nonstreaming Messages responses are supported. Disconnect-after-headers sends
200 headers with an incomplete body; malformed-body sends invalid SSE JSON.
The timeout holds the connection open until the unchanged outer deadline kills
the CLI. It tests that outer timeout, not a shortened SDK timeout.
`max_tokens` and thinking-only scenarios return those explicit provider stop/
content variants. Each process is observed through exit or production timeout,
so no subsequent in-process timer is left running after the row completes.

**No cloud model request was made.** HTTP/HTTPS/ALL proxy variables, in both
cases, route external connections to the same local server; NO_PROXY contains
only loopback. The proxy refuses CONNECT with 502 and never forwards anything.
The log records {sum(blocked.values())} refused external CONNECT attempts:
{', '.join(f'`{host}` ({count})' for host, count in sorted(blocked.items()))}.
Their HTTPS paths are opaque and are not labeled inference, authentication or
telemetry. They delivered no cloud request and are not included in the table.
These routing safeguards are the only extra environment changes beyond the
requested local base URL/dummy key; they do not alter the seven pinned controls
or suppress local inference attempts. Native macOS network sandboxing was
probed using `/usr/bin/true` but unavailable under the host sandbox; the CLI was
not launched in that failed probe.

## What the pinned code proves and leaves open

[P6j-static.json](P6j-static.json) retains byte-offset excerpts and 38 Messages
call-site matches from the exact binary. It is a scoped inventory, including
bundled SDK/other-provider code, **not** a complete reachability proof.

- SDK/default retries: `Btt`/`AVr` read zero but permit call-site overrides.
  The observed 429, 529 and pre-header disconnect runs stop after one request.
- Stream replacement: `FCe` at byte 224226564 can choose
  `retryWithoutStreaming` before that path has been tried, even with zero
  configured retries. The post-header disconnect is a concrete witness: the
  first request streams, the next does not. A later secondary inference request
  is also logged. Malformed response behavior is captured separately above.
- Additional inference: the normal success path emits another Messages request
  with a different input body and output allowance. Its precise feature owner
  is not inferred from body hashes. The side-query call site at byte 222409038
  and separate nonstreaming path at byte 224240892 are retained for a versioned
  transport review. A one-turn result is not a one-request result; normal CLI
  result accounting reports only the primary request's 6,208 fixture input
  tokens while the log also records the second request.
- Input admission: `extract.execute` performs no token-count guard before
  `subprocess.run`. The CLI's local `Kc` estimator at byte 217070847 uses
  `Math.round(e.length/n)` with default divisor four; that is not a proven
  conservative provider counter. A separate provider-count path and an
  inference-based fallback exist; neither was observed in these runs. There is
  no proof of an all-fields Anthropic-token guard rejecting above 1M.
- Output: every observed serialized `max_tokens` is at most 64,000. CLI
  `modelUsage.maxOutputTokens=128000` is capability metadata, not the dispatched
  allowance. The fake provider cannot prove live Anthropic enforcement of
  charged thinking/output tokens. Output-limit and thinking-only behavior is
  measured in the corresponding rows; no success sample proves other paths.
- Hooks/compaction: the unchanged command uses safe mode, empty tools/MCP and
  both compaction controls. The binary contains the compaction guard and a
  bundled SDK compaction dispatch. Their universal unreachability is not
  certified. No cloud confirmation or extraction is authorized by this record.

## Required profile change

The current seven environment settings are insufficient. A separately versioned
and approved bounded transport/profile must remove or disable **all** secondary
inference calls and stream-to-nonstream fallback, enforce a single shared
dispatch budget across primary/side/retry/continuation/compaction paths, reject
any attempted second call, and stop without retry on unknown usage/timeouts.
It must also count the complete actual request with an authoritative provider
counter or proven conservative bound **before** dispatch, reject above
1,000,000, and enforce `max_tokens <= 64000` including charged thinking.
A direct Messages transport with SDK retries disabled is one candidate; it is
not implemented or claimed proven here. Merely adding a turn flag cannot fix
the observed replacement and secondary-request paths. New bytes require a new
profile, scope hash and approval. Existing flags/adapter/binary/controls were
not changed to make this probe pass.

## Reproduction and checks

Run from this worktree, never the main checkout. Existing evidence paths are
protected against overwrite; use alternate `--evidence`/`--log` paths to rerun.

```sh
.venv/bin/python -B -u scripts/fp/probe_p6j_dispatch.py --tokenizer /Users/GaryT/Documents/Work/tools/kbu-2026-10-07/M3/tokenizer/tokenizer.json
.venv/bin/python -B scripts/fp/inspect_p6j_transport.py
.venv/bin/python -B scripts/fp/report_p6j_dispatch.py
UV_CACHE_DIR=/private/tmp/P6j-uv-cache uv run pytest -q tests -k graph
```

Graph tests: **24 passed, 236 deselected**, five existing import deprecation
warnings, exit 0 (22.69 s). The first unmodified uv command failed because its
default cache was outside sandbox access; relocating only the uv cache resolved
that test-runner issue. No graph code changed. Source grounding: the requested
handoff, pinned code and full local wiki/research text search for transport-bound
prior work; no cloud research/model call. The library's general books are not a
substitute for this binary's dispatch trace.

Mechanical report checks reconcile all ten provider-log counts with subprocess
records, verify local Host/peer/model, ordinal sequence, seven controls, argv
hashes, output ceilings and every original pin. See [P6j-sha256.txt](P6j-sha256.txt)
and [P6j-left.md](P6j-left.md). Changes are uncommitted; frozen scope and selection
still contain false / PENDING coordinator. No main-checkout write was made.
'''
    # Offset is read rather than assumed, so the excerpt and prose agree.
    static = json.loads((UNITS / 'P6j-static.json').read_text())
    estimate_offset = next(x['byte_offset'] for x in static['excerpts'] if x['label'] == 'local_token_estimate')
    report = report.replace('byte 217070847', f'byte {estimate_offset}')
    (UNITS / 'P6j-dispatch.md').write_text(report)
    (UNITS / 'P6j-left.md').write_text(f'''# P6j handoff — 2026-10-20

Done: steps 1 and 2 only. Pinned assets verified, ten local fixture scenarios
completed, provider log/argv/stdin/control evidence retained, failing dispatch
verdict recorded, graph tests passed 24/24. No cloud model request was made.
All changes remain uncommitted in the P6g worktree; main checkout was not written.

The bound fails: {failed_text}.
Actual Anthropic token counting and a conservative input error bound remain
unproved; the oversized test is explicitly on the fake-provider/M3 bases.

Left for a separately authorized unit: implement and approve a versioned bounded
transport/profile covering every dispatch and an authoritative full-request
input counter, rerun the fault matrix, then complete any later coordinator
verification. Keep `single_request_bound_verified: false` and
`PENDING coordinator`. Do not extract, edit the frozen scope in place, or run
steps 3–5/cloud confirmation under this unit. No authorized P6j probe/test run
remains pending.

Evidence: [dispatch verdict](P6j-dispatch.md), [pins/invocations](P6j-evidence.json),
[provider log](P6j-provider.jsonl), [static excerpts](P6j-static.json),
[hash manifest](P6j-sha256.txt).
''')
    artifacts = [p for p in UNITS.glob('P6j-*') if p.name != 'P6j-sha256.txt']
    artifacts += [ROOT / 'scripts/fp' / name for name in (
        'probe_p6j_dispatch.py', 'inspect_p6j_transport.py', 'report_p6j_dispatch.py')]
    (UNITS / 'P6j-sha256.txt').write_text(''.join(f'{sha(p)}  {p.relative_to(ROOT)}\n' for p in sorted(artifacts)))
    print('Validated ten scenarios; wrote failing verdict, handoff, evidence and SHA-256 manifest.')


if __name__ == '__main__':
    main()
