"""P6l: unchanged P6j faults against v2, loopback only, no dispatch blocking.

Rerun with fresh --evidence/--log paths. The genuine 300-second timeout remains.
The CLI's num_turns is recorded separately from authoritative fixture POST counts.
"""
import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import shutil

import probe_p6j_dispatch as p6j
from knowledge_base.graph.scope import profile_path, sha

UNITS = p6j.ROOT / 'research/FP/units'


def verify(evidence, log):
    records = [json.loads(line) for line in log.read_text().splitlines()]
    cases = evidence['invocations']
    assert [c['scenario'] for c in cases] == p6j.SCENARIOS
    rows = []
    for case in cases:
        name = case['scenario']
        posts = [r for r in records if r['scenario'] == name and r['kind'] == 'inference']
        count = len(posts)
        assert count == case['dispatches']
        assert [r['ordinal'] for r in posts] == list(range(1, count + 1))
        assert case['observer_blocks_second_attempt'] is False
        assert all(r['peer'] == '127.0.0.1' and r['host'].startswith('127.0.0.1:')
                   and r['model'] == evidence['model_requested']
                   and 0 < r['max_tokens'] <= 64_000
                   and r['input_utf8_bytes'] <= 1_000_000 for r in posts)
        result = case['execute_result']
        reported = result['dispatches_observed']
        if name == 'over_bound_input':
            assert count == 0 and 'argv' not in case
            assert result['transport_status'] == 'input_bound_rejected' and reported == 0
        else:
            assert 1 <= count <= 2
            assert case['timeout_seconds'] == 300
            assert case['effective_controls'] == evidence['effective_controls']
            if name == 'timeout':
                assert case['elapsed_seconds'] >= 300 and reported is None
                assert result['tokens_in'] is None and result['tokens_out'] is None
            else:
                assert reported == count == case['cli_result']['num_turns']
        injections = [r['behavior'] for r in records if r['scenario'] == name and r['kind'] == 'injection']
        assert injections == ([name] + ['normal'] * (count - 1) if count else [])
        admission = result['provider_record']['input_admission']
        assert admission['admitted'] == (name != 'over_bound_input')
        assert all(r['input_utf8_bytes'] <= admission['input_upper_bound'] for r in posts)
        rows.append(dict(scenario=name, provider_dispatches=count, cli_turns=reported,
                         wire_max_tokens=[r['max_tokens'] for r in posts],
                         canonical_input_bytes=[r['input_utf8_bytes'] for r in posts],
                         input_admission=admission, transport_status=result['transport_status'],
                         count_verdict='PASS'))
    assert not [r for r in records if r['kind'] not in ('inference', 'injection', 'run_start', 'run_end')]
    return dict(verdict='PASS', scenarios=rows, total_dispatches=sum(r['provider_dispatches'] for r in rows),
                no_cloud_request='Loopback provider; dummy key; local proxies refuse CONNECT and never forward',
                limitation='CLI num_turns is not a general HTTP counter. Fixture counts are authoritative for this pass.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--tokenizer', type=Path, required=True)
    parser.add_argument('--evidence', type=Path, default=UNITS / 'P6l-evidence.json')
    parser.add_argument('--log', type=Path, default=UNITS / 'P6l-provider.jsonl')
    parser.add_argument('--checks', type=Path, default=UNITS / 'P6l-checks.json')
    args = parser.parse_args()
    args.evidence, args.log, args.checks = (p.resolve() for p in (args.evidence, args.log, args.checks))
    if any(p.exists() for p in (args.evidence, args.log, args.checks)):
        raise SystemExit('Refusing to overwrite evidence; choose fresh output paths')
    selectors = [k for k, v in os.environ.items() if k.startswith('CLAUDE_CODE_USE_') and v not in ('', '0', 'false')]
    assert not selectors, 'Alternate provider selector; no CLI launched'
    profile = p6j.verify_profile(p6j.load_scope(p6j.DEFAULT_SCOPE, ready=False))
    targets = dict(cli=Path(shutil.which('claude')).resolve(),
                   profile=profile_path(p6j.load_scope(p6j.DEFAULT_SCOPE, ready=False)),
                   scope=p6j.DEFAULT_SCOPE, prompt=p6j.PACKAGE / 'vendor/prompt.txt',
                   upstream_adapter=p6j.PACKAGE / 'vendor/m6c_adapter.py',
                   adapter=p6j.PACKAGE / 'transport.py', executor=p6j.PACKAGE / 'extract.py',
                   tokenizer=args.tokenizer, harness=Path(__file__),
                   fixture=Path(p6j.__file__))
    assert sha(targets['cli']) == profile['cli_sha256']
    assert sha(args.tokenizer) == profile['source_tokenizer_sha256']
    evidence = dict(schema_version='fp-P6l-evidence/v2', created_at=datetime.now(timezone.utc).isoformat(),
                    reviewer='Codex, P6l local verification',
                    pins={k: dict(path=str(p), sha256=sha(p)) for k, p in targets.items()},
                    effective_controls=profile['transport_environment'], model_requested=profile['model_id'],
                    timeout_seconds=300, invocations=[], max_dispatches_per_invocation=2,
                    per_invocation_reserve=profile['per_invocation_reserve'],
                    network='Unchanged P6j: loopback base URL/dummy API key; all proxy variants route to refusing local proxy; no upstream forwarding',
                    provider_input_counter='One canonical UTF-8 byte per fixture token; not Anthropic')
    p6j.save(args.evidence, evidence)
    for scenario in p6j.SCENARIOS:
        print(json.dumps(dict(starting=scenario)), flush=True)
        p6j.run_case(scenario, profile, evidence, args.evidence, args.log)
    p6j.verify_profile(p6j.load_scope(p6j.DEFAULT_SCOPE, ready=False))
    checks = verify(evidence, args.log)
    p6j.save(args.checks, checks)
    print(json.dumps(dict(verdict=checks['verdict'], dispatches=checks['total_dispatches'])), flush=True)


if __name__ == '__main__':
    main()
