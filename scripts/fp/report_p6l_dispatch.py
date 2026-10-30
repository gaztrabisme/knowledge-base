"""Reconcile final P6l logs/pins and generate the report table and hash manifest."""
import json
from pathlib import Path

from probe_p6l_dispatch import UNITS, verify
from knowledge_base.graph.scope import DEFAULT_SCOPE, REPO, load_scope, sha, verify_profile


def main():
    profile = verify_profile(load_scope(DEFAULT_SCOPE, ready=False))
    evidence = json.loads((UNITS / 'P6l-final-evidence.json').read_text())
    checks = verify(evidence, UNITS / 'P6l-final-provider.jsonl')
    assert checks == json.loads((UNITS / 'P6l-final-checks.json').read_text())
    for pin in evidence['pins'].values():
        assert sha(pin['path']) == pin['sha256'], pin['path']
    assert evidence['provider_log']['sha256'] == sha(UNITS / 'P6l-final-provider.jsonl')
    old = load_scope(UNITS / 'P6-scope.md', ready=False)
    new = load_scope(DEFAULT_SCOPE, ready=False)
    assert all(old[k] == new[k] for k in ('sources', 'units', 'subscopes', 'requirements'))
    assert len(new['sources']) == 17 and len(new['units']) == 631
    assert sum(u['source_tokens'] for u in new['units']) == 662_382
    assert old['token_cap'] == 6_141_862 and new['token_cap'] == 7_205_862
    assert sha(REPO / 'knowledge_base/graph/profile.json') == '6792b29049065870f5c6271040a3d2c196d313dc4ec0c9bb4179787f4b022e61'
    assert sha(UNITS / 'P6-scope.md') == 'c68d973b97a9c8afb3e79f67675977c18181300132f9562ec3da124b9d83c5da'
    counterexamples = []
    for suffix in ('', '-explicit-turns'):
        base = 'P6l-repeated-limit' + suffix
        extra = json.loads((UNITS / (base + '-evidence.json')).read_text())
        logs = [json.loads(line) for line in (UNITS / (base + '-provider.jsonl')).read_text().splitlines()]
        posts = [r for r in logs if r['kind'] == 'inference']
        assert len(posts) == 4 == extra['provider_dispatches']
        assert [r['ordinal'] for r in posts] == [1, 2, 3, 4]
        assert all(r['peer'] == '127.0.0.1' and r['max_tokens'] == 64_000 for r in posts)
        assert [r['replaced_normal_stop'] for r in logs if r['kind'] == 'repeated_limit_reply'] == [False, True, True, True]
        assert not [r for r in logs if r['kind'] not in ('inference', 'injection', 'run_start', 'run_end', 'repeated_limit_reply')]
        case = extra['invocations'][0]
        assert case['dispatches'] == case['cli_result']['num_turns'] == 4
        assert case['execute_result']['transport_status'] == 'dispatch_bound_exceeded'
        assert case['execute_result']['tokens_in'] is None and case['execute_result']['tokens_out'] is None
        assert extra['profile_sha256'] == new['profile_sha256']
        assert extra['harness_sha256'] == sha(REPO / 'scripts/fp/probe_p6l_repeated_limit.py')
        counterexamples.append(dict(explicit_max_turns=bool(suffix), provider_dispatches=4,
                                    cli_turns=4, status='dispatch_bound_exceeded'))
    report = UNITS / 'P6-transport-bound-v2.md'
    text = report.read_text().split('<!-- P6l:generated -->')[0]
    lines = ['', '<!-- P6l:generated -->', '## Recorded results', '',
             '**Ten prescribed scenarios: PASS. Universal two-request bound: FAIL.**', '',
             '| Scenario | Provider dispatches | CLI turns | Wire max_tokens | Canonical input bytes | Outcome |',
             '|---|---:|---:|---|---|---|']
    for row in checks['scenarios']:
        values = [row['scenario'], str(row['provider_dispatches']),
                  'unknown' if row['cli_turns'] is None else str(row['cli_turns']),
                  ', '.join(str(v) for v in row['wire_max_tokens']) or '—',
                  ', '.join(f'{v:,}' for v in row['canonical_input_bytes']) or '—',
                  row['transport_status'] or 'success']
        lines.append('| ' + ' | '.join(values) + ' |')
    lines += ['', 'Counts are actual fake-provider log POSTs; every admitted prescribed case is ≤2 and the over-bound case is 0. '
              f'Total: {checks["total_dispatches"]} dispatches. CLI error outcomes are count passes, not successful extractions.', '',
              'Additional disconfirmation: repeated `max_tokens` responses cause **4 dispatches / 4 CLI turns** with the proposed environment, '
              'and **4** again with explicit `--max-turns 1`. The adapter detects the breach after completion and retains the full reservation. '
              'It does not block request three or four. A passing ten-case table therefore cannot qualify a universal two-request transport. '
              'The scope stays pending a hard shared dispatch guard. These probes leave every later dispatch visible and answered; they do not hide a third attempt.', '',
              '**Graph tests:** `uv run pytest -q tests -k graph` — **41 passed, 236 deselected**, five existing import deprecation warnings, exit 0. '
              '`accept-graph.sh` was not run. No cloud model request; changes remain uncommitted.', '',
              '### Frozen hashes', '',
              f'- v2 profile: `{new["profile_sha256"]}`',
              f'- v2 scope: `{sha(DEFAULT_SCOPE)}`',
              f'- provider log: `{sha(UNITS / "P6l-final-provider.jsonl")}`',
              f'- invocation evidence: `{sha(UNITS / "P6l-final-evidence.json")}`', '',
              'The [hash manifest](P6l-sha256.txt) includes both counterexample logs and reproducible harness/report scripts. '
              '[Checks](P6l-final-checks.json), [invocation evidence](P6l-final-evidence.json), [provider log](P6l-final-provider.jsonl), '
              '[repeated-limit evidence](P6l-repeated-limit-evidence.json), '
              '[explicit-turns counterexample](P6l-repeated-limit-explicit-turns-evidence.json), '
              '[review record](P6l-review.md), [remaining work](P6l-left.md).', '',
              '### Reproduction', '', '```sh',
              'python3 -B scripts/fp/freeze_graph_profile.py --cli /path/to/claude --tokenizer /path/to/M3/tokenizer/tokenizer.json',
              'uv run python -B -m knowledge_base.graph.scope --selection research/FP/units/P6-selection-v2.json --output /path/to/new-scope.md --tokenizer /path/to/M3/tokenizer/tokenizer.json',
              'uv run python -B scripts/fp/probe_p6l_dispatch.py --tokenizer /path/to/M3/tokenizer/tokenizer.json --evidence research/FP/units/P6l-final-evidence.json --log research/FP/units/P6l-final-provider.jsonl --checks research/FP/units/P6l-final-checks.json',
              'uv run python -B scripts/fp/probe_p6l_repeated_limit.py',
              'uv run python -B scripts/fp/probe_p6l_repeated_limit.py --explicit-max-turns',
              'uv run pytest -q tests -k graph',
              'uv run python -B scripts/fp/report_p6l_dispatch.py', '```', '',
              'Freeze/probe outputs refuse overwrite. Reproduction needs an isolated copy with absent v2/P6l outputs, or fresh probe paths; preserve these evidence files. '
              'The final report generator is offline and can be rerun in place. No frozen v1 artifact is regenerated.', '',
              'Grounded: whole local wiki/research transport and reservation search found P6i/P6j/P6k; exact binary evidence, unchanged P6j fault fixtures and Gary’s dated decision determine this change. '
              'The general book corpus does not establish semantics of this CLI build. Key recovery decisions are proved by the durable pre-effect reservation, post-usage release, crash/restart and partial-error tests. '
              'Measurement units are provider input/cache/output tokens for charging, canonical UTF-8 bytes for admission, actual HTTP POSTs for the fixture dispatch count, and separately labeled CLI turns.']
    report.write_text(text.rstrip() + '\n' + '\n'.join(lines) + '\n')
    validation = dict(prescribed_scenarios='PASS', universal_two_request_bound='FAIL',
                      counterexamples=counterexamples, profile_verified=True,
                      immutable_v1_verified=True, ordered_membership_equal=True,
                      token_cap=new['token_cap'], original_token_cap=old['token_cap'])
    (UNITS / 'P6l-validation.json').write_text(json.dumps(validation, indent=2) + '\n')
    paths = sorted(list(UNITS.glob('P6l-*')) + [report, DEFAULT_SCOPE, UNITS / 'P6-selection-v2.json',
                   REPO / 'knowledge_base/graph/profile-v2.json',
                   REPO / 'scripts/fp/probe_p6l_dispatch.py', REPO / 'scripts/fp/probe_p6l_repeated_limit.py',
                   Path(__file__).resolve()])
    manifest = UNITS / 'P6l-sha256.txt'
    manifest.write_text(''.join(f'{sha(p)}  {p.relative_to(REPO)}\n' for p in paths if p != manifest))
    print(json.dumps(validation))


if __name__ == '__main__':
    main()
