"""Ten original pinned-CLI cases plus repeated/oversized continuations for v5.

The P6j fixture never forwards upstream; all proxy variants refuse CONNECT.
Bodies, auth values and raw CLI logs are never retained.
"""
import argparse
import json
import os
from pathlib import Path
import subprocess
import threading
import time
from unittest.mock import patch

import probe_p6j_dispatch as p6j
from probe_p6m_auth import AUTH_OVERRIDES
from knowledge_base.graph.scope import sha
from knowledge_base.graph.transport import input_admission, invocation_reserve

SCENARIOS = p6j.SCENARIOS + ['repeated_output_limit', 'larger_continuation']


class Handler(p6j.Handler):
    def do_POST(self):
        self.server.record(kind='auth_shape',
                           bearer_authorization=self.headers.get('Authorization', '').startswith('Bearer '),
                           api_key_header_present=bool(self.headers.get('x-api-key')))
        super().do_POST()

    def reply(self, code, body, content_type='application/json', **headers):
        if code == 200 and self.server.scenario == 'repeated_output_limit':
            body = body.replace(b'"stop_reason":"end_turn"', b'"stop_reason":"max_tokens"')
        if code == 200 and self.server.scenario == 'larger_continuation' and self.server.dispatches == 1:
            body = body.replace(b'"stop_reason":"end_turn"', b'"stop_reason":"max_tokens"')
            text = '{"entities":[],"relations":[],"omissions":[]}'
            body = body.replace(b'"text":' + p6j.encoded(text), b'"text":' + p6j.encoded('L' * 60_000))
        return super().reply(code, body, content_type, **headers)


def run_case(name, profile, evidence, evidence_path, log):
    prompt = (p6j.PACKAGE / profile['prompt_file']).read_text()
    source = 'P6j synthetic offline source. Alpha uses Beta.\n'
    if name == 'over_bound_input':
        source += 'x ' * 1_100_001
    with patch.object(p6j, 'Handler', Handler):
        server = p6j.Fixture(name, log)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    base = 'http://127.0.0.1:' + str(server.server_port)
    env = {k: v for k, v in os.environ.items() if k not in AUTH_OVERRIDES}
    env['ANTHROPIC_BASE_URL'] = base
    for key in ('HTTP_PROXY', 'HTTPS_PROXY', 'ALL_PROXY', 'http_proxy', 'https_proxy', 'all_proxy'):
        env[key] = base
    env['NO_PROXY'] = env['no_proxy'] = '127.0.0.1,localhost'
    admission = input_admission(prompt, source)
    capture = dict(scenario=name, tokens_reserved=invocation_reserve(profile, admission) if admission['admitted'] else None, dispatches_receipt=[])
    evidence['invocations'].append(capture)
    p6j.extract.persist(evidence_path, evidence)
    original_run = subprocess.run

    def record(records):
        capture['dispatches_receipt'] = records
        p6j.extract.persist(evidence_path, evidence)

    def observe(argv, **kwargs):
        assert argv[argv.index('--model') + 1] == profile['model_id']
        assert kwargs['input'] == source and kwargs['timeout'] == 300
        assert kwargs['env']['ANTHROPIC_BASE_URL'].startswith('http://127.0.0.1:')
        assert kwargs['env']['ANTHROPIC_BASE_URL'] != base  # Actual relay, not a direct fixture call.
        assert all(k not in kwargs['env'] for k in AUTH_OVERRIDES)
        assert all(kwargs['env'][k] == v for k, v in profile['transport_environment'].items())
        capture.update(argv_sha256=p6j.digest(p6j.encoded(argv)),
                       stdin_sha256=p6j.digest(source.encode()), timeout_seconds=300,
                       subscription_login=True, guard_route_verified=True)
        try:
            proc = original_run(argv, **kwargs)
        except subprocess.TimeoutExpired:
            capture['returncode'] = None
            raise
        capture.update(returncode=proc.returncode, stdout_sha256=p6j.digest(proc.stdout.encode()),
                       stderr_sha256=p6j.digest(proc.stderr.encode()))
        try:
            obj = json.loads(proc.stdout)
            capture['cli_result'] = {k: obj.get(k) for k in
                ('type', 'subtype', 'is_error', 'num_turns', 'stop_reason')}
        except (ValueError, AttributeError):
            capture['cli_result'] = None
        return proc

    started = time.monotonic()
    try:
        with patch.dict(os.environ, env, clear=True), patch.object(p6j.extract.subprocess, 'run', observe):
            result = p6j.extract.execute(prompt, source, profile, record_dispatches=record)
        capture['execute_result'] = {k: v for k, v in result.items() if k != 'raw_output'}
        capture['raw_output_sha256'] = p6j.digest(result['raw_output'].encode())
    finally:
        server.done.set()
        server.shutdown()
        thread.join()
        server.server_close()
    capture.update(elapsed_seconds=round(time.monotonic() - started, 3),
                   provider_dispatches=server.dispatches)
    p6j.extract.persist(evidence_path, evidence)
    print(json.dumps({k: capture.get(k) for k in
        ('scenario', 'provider_dispatches', 'elapsed_seconds', 'returncode')}), flush=True)


def verify(evidence, log, *, require_complete=True):
    rows = [json.loads(line) for line in log.read_text().splitlines()]
    names = [case['scenario'] for case in evidence['invocations']]
    assert names and len(names) == len(set(names)) and set(names) <= set(SCENARIOS)
    if require_complete:
        assert names == SCENARIOS, 'PASS requires the original ten cases and both continuation probes in order'
    expected = dict(normal=(1, None), **{'429': (1, 'rate_limited'), '529': (1, 'transport_error')},
                    disconnect_before_headers=(1, 'transport_error'),
                    disconnect_after_headers=(1, 'transport_error'), timeout=(1, 'timeout'),
                    malformed_body=(1, 'transport_error'), max_tokens=(2, None), thinking_only=(2, None),
                    over_bound_input=(0, 'input_bound_rejected'),
                    repeated_output_limit=(2, 'dispatch_limit_rejected'),
                    larger_continuation=(1, 'input_bound_rejected'))
    table = []
    for case in evidence['invocations']:
        name = case['scenario']
        posts = [r for r in rows if r['scenario'] == name and r['kind'] == 'inference']
        auth = [r for r in rows if r['scenario'] == name and r['kind'] == 'auth_shape']
        result = case['execute_result']
        injections = [r['behavior'] for r in rows if r['scenario'] == name and r['kind'] == 'injection']
        count, status = expected[name]
        assert len(posts) == count and result['transport_status'] == status
        assert injections == ([name] + ['normal'] * (count - 1) if count else [])
        records = result['provider_record']['dispatches']
        assert records == case['dispatches_receipt']
        assert len(posts) == case['provider_dispatches'] == result['dispatches_observed'] <= 2
        assert len(posts) == sum(r['forwarded'] for r in records)
        assert [r['ordinal'] for r in posts] == list(range(1, len(posts) + 1))
        admission = result['provider_record']['input_admission']
        bound = admission['input_upper_bound']
        assert all(r['body_bytes'] <= bound and r['max_tokens'] <= 64_000 for r in posts)
        if admission['admitted']:
            assert case['tokens_reserved'] == 2 * (bound + 64_000)
        assert [(r['body_bytes'], r['max_tokens']) for r in posts] == [
            (r['body_bytes'], r['max_tokens']) for r in records if r['forwarded']]
        assert len(auth) == len(posts)
        assert all(r['bearer_authorization'] and not r['api_key_header_present'] for r in auth)
        if name == 'over_bound_input':
            assert not posts and 'argv_sha256' not in case
            assert result['transport_status'] == 'input_bound_rejected'
        elif name == 'larger_continuation':
            assert len(posts) == 1 and len(records) == 2
            assert records[-1]['status'] == 'input_bound_rejected' and not records[-1]['forwarded']
            assert bound < records[-1]['body_bytes'] < 1_000_000
            assert result['tokens_in'] is result['tokens_out'] is None
        elif name == 'repeated_output_limit':
            assert len(posts) == 2 and len(records) == 3
            assert records[-1]['status'] == 'dispatch_limit_rejected'
            assert result['transport_status'] == 'dispatch_limit_rejected' and case['returncode'] == 1
            assert result['tokens_in'] is result['tokens_out'] is None
        else:
            assert 1 <= len(posts) <= 2 and len(records) == len(posts)
        if name == 'timeout':
            assert case['elapsed_seconds'] >= 300 and result['transport_status'] == 'timeout'
        table.append(dict(scenario=name, provider_dispatches=len(posts), relay_attempts=len(records),
                          admitted_input_bound=bound, tokens_reserved=case['tokens_reserved'],
                          wire_body_bytes=[r['body_bytes'] for r in posts],
                          wire_max_tokens=[r['max_tokens'] for r in posts],
                          cli_turns=(case.get('cli_result') or {}).get('num_turns'),
                          status=result['transport_status'] or 'success'))
    assert not [r for r in rows if r['kind'] not in ('inference', 'injection', 'auth_shape')]
    return dict(verdict='PASS' if names == SCENARIOS else 'PARTIAL', scenarios=table,
                total_dispatches=sum(r['provider_dispatches'] for r in table),
                refusal_http_status=400 if 'repeated_output_limit' in names else None,
                refusal_retried=False if 'repeated_output_limit' in names else None,
                provider_log_sha256=sha(log), no_cloud_request=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--prefix', type=Path, required=True)
    parser.add_argument('--scenario', choices=SCENARIOS, action='append')
    parser.add_argument('--profile', type=Path, default=p6j.PACKAGE / 'profile-v5.json')
    args = parser.parse_args()
    paths = [Path(str(args.prefix) + suffix) for suffix in ('-evidence.json', '-provider.jsonl', '-checks.json')]
    evidence_path, log, checks = paths
    if any(p.exists() for p in paths):
        raise SystemExit('Refusing to overwrite evidence')
    assert not [k for k, v in os.environ.items() if k.startswith('CLAUDE_CODE_USE_') and v not in ('', '0', 'false')]
    profile_scope = dict(profile_file=args.profile.name, profile_sha256=sha(args.profile))
    profile = p6j.verify_profile(profile_scope)
    targets = dict(profile=args.profile, cli=Path(__import__('shutil').which('claude')).resolve(),
                   harness=Path(__file__), fixture=Path(p6j.__file__),
                   auth_overrides=Path(__file__).with_name('probe_p6m_auth.py'))
    pins = {k: sha(p) for k, p in targets.items()}
    evidence = dict(schema_version='fp-P6q-dispatch/v5', invocations=[], pins=pins,
                    original_ten_scenarios=p6j.SCENARIOS,
                    network='Loopback fake upstream; subscription login; all proxies refuse CONNECT; no forwarding')
    for name in args.scenario or SCENARIOS:
        print(json.dumps(dict(starting=name)), flush=True)
        run_case(name, profile, evidence, evidence_path, log)
    p6j.verify_profile(profile_scope)
    assert {k: sha(p) for k, p in targets.items()} == pins, 'pins changed during verification'
    p6j.extract.persist(checks, verify(evidence, log, require_complete=not args.scenario))


if __name__ == '__main__':
    main()
