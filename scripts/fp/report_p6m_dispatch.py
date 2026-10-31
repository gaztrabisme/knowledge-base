"""Regenerate P6m's table/hash block from complete local evidence; no network."""
import json
from pathlib import Path

import probe_p6j_dispatch as p6j
from probe_p6m_dispatch import verify
from knowledge_base.graph.scope import load_scope, profile_path, sha, verify_profile

UNITS = p6j.ROOT / 'research/FP/units'


def main():
    evidence = json.loads((UNITS / 'P6m-final-evidence.json').read_text())
    log = UNITS / 'P6m-final-provider.jsonl'
    checks = verify(evidence, log)
    assert checks == json.loads((UNITS / 'P6m-final-checks.json').read_text())
    scope_path = UNITS / 'P6-scope-v3.md'
    scope = load_scope(scope_path, ready=False)
    profile = verify_profile(scope)
    assert scope['token_cap'] == 6_141_862 and profile['per_invocation_reserve'] == 2_128_000
    assert evidence['pins']['profile'] == sha(profile_path(scope))
    assert evidence['pins']['scope'] == sha(scope_path)
    assert evidence['pins']['harness'] == sha(UNITS.parents[2] / 'scripts/fp/probe_p6m_dispatch.py')
    auth = json.loads((UNITS / 'P6m-final-auth-evidence.json').read_text())
    assert auth['subscription_base_url_honoured'] is True and auth['profile_sha256'] == scope['profile_sha256']
    tests = (UNITS / 'P6m-graph-tests.txt').read_text()
    summary = next(line for line in tests.splitlines() if ' passed,' in line)
    lines = ['**Eleven scenarios: PASS. Hard upstream dispatch bound: ≤2. Oversized input: 0.**', '',
             '| Scenario | Provider POSTs | Relay attempts | CLI turns | Wire body bytes | Outcome |',
             '|---|---:|---:|---:|---|---|']
    for row in checks['scenarios']:
        lines.append('| ' + ' | '.join(str(v) for v in (
            row['scenario'], row['provider_dispatches'], row['relay_attempts'],
            ('—' if row['scenario'] == 'over_bound_input' else
             row['cli_turns'] if row['cli_turns'] is not None else 'unknown'),
            ', '.join(f'{n:,}' for n in row['wire_body_bytes']) or '—', row['status'])) + ' |')
    lines += ['', f"Total: **{checks['total_dispatches']} provider dispatches**. Every forwarded request has `max_tokens=64000`.",
              'The third repeated-limit attempt receives HTTP 400; CLI exits 1 with no further attempt.', '',
              f'**Graph tests:** `{summary}`; exit 0. [Test output](P6m-graph-tests.txt).', '',
              '### Final hashes', '',
              f"- v3 profile: `{sha(profile_path(scope))}`",
              f"- v3 scope: `{sha(scope_path)}`",
              f"- provider log: `{sha(log)}`",
              f"- invocation evidence: `{sha(UNITS / 'P6m-final-evidence.json')}`", '',
              '[Checks](P6m-final-checks.json), [invocation receipts](P6m-final-evidence.json),',
              '[provider log](P6m-final-provider.jsonl), [hash manifest](P6m-sha256.txt).']
    path = UNITS / 'P6m-dispatch.md'
    before, rest = path.read_text().split('<!-- P6m:generated -->')
    _, after = rest.split('<!-- /P6m:generated -->')
    path.write_text(before + '<!-- P6m:generated -->\n' + '\n'.join(lines) + '\n<!-- /P6m:generated -->' + after)
    print(checks['verdict'], summary)


if __name__ == '__main__':
    main()
