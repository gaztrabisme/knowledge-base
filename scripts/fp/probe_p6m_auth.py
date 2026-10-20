"""Establish subscription-login routing before implementing a dispatch relay.

Only a loopback fake provider is reachable through the configured proxy. Never
record auth values, request bodies, raw stdout/stderr, or account identifiers.
"""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import threading
import time
from unittest.mock import patch

import probe_p6j_dispatch as p6j
from knowledge_base.graph.scope import profile_path

UNITS = p6j.ROOT / 'research/FP/units'
AUTH_OVERRIDES = ('ANTHROPIC_API_KEY', 'ANTHROPIC_AUTH_TOKEN',
                  'CLAUDE_CODE_OAUTH_TOKEN', 'CLAUDE_CODE_OAUTH_TOKEN_FILE_DESCRIPTOR',
                  'CLAUDE_CODE_API_KEY_FILE_DESCRIPTOR')


class AuthHandler(p6j.Handler):
    def do_POST(self):
        # Classification only; never retain the header or any part of its value.
        self.server.record(kind='auth_shape',
                           bearer_authorization=self.headers.get('Authorization', '').startswith('Bearer '),
                           api_key_header_present=bool(self.headers.get('x-api-key')))
        super().do_POST()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--prefix', type=Path, default=UNITS / 'P6m-auth')
    args = parser.parse_args()
    evidence_path = Path(str(args.prefix) + '-evidence.json')
    log = Path(str(args.prefix) + '-provider.jsonl')
    if evidence_path.exists() or log.exists():
        raise SystemExit('Refusing to overwrite auth evidence')
    assert not [k for k, v in os.environ.items()
                if k.startswith('CLAUDE_CODE_USE_') and v not in ('', '0', 'false')]
    scope = p6j.load_scope(p6j.DEFAULT_SCOPE, ready=False)
    profile = p6j.verify_profile(scope)
    binary = str(Path(shutil.which('claude')).resolve())
    assert p6j.digest(Path(binary).read_bytes()) == profile['cli_sha256']
    with patch.object(p6j, 'Handler', AuthHandler):
        server = p6j.Fixture('subscription_normal', log)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    base = 'http://127.0.0.1:' + str(server.server_port)
    env = {k: v for k, v in os.environ.items() if k not in AUTH_OVERRIDES}
    env.update(profile['transport_environment'])
    env['ANTHROPIC_BASE_URL'] = base
    for name in ('HTTP_PROXY', 'HTTPS_PROXY', 'ALL_PROXY', 'http_proxy', 'https_proxy', 'all_proxy'):
        env[name] = base
    env['NO_PROXY'] = env['no_proxy'] = '127.0.0.1,localhost'
    started = time.monotonic()
    try:
        with tempfile.TemporaryDirectory(prefix='fp-P6m-auth-') as workspace:
            auth_proc = subprocess.run([binary, 'auth', 'status'], env=env, cwd=workspace,
                                       text=True, capture_output=True, timeout=30)
            status = json.loads(auth_proc.stdout)
            safe_status = {k: status.get(k) for k in
                           ('loggedIn', 'authMethod', 'apiProvider', 'subscriptionType')}
            assert safe_status == dict(loggedIn=True, authMethod='claude.ai',
                                       apiProvider='firstParty', subscriptionType='max'), safe_status
            argv, source = p6j.extract.m6c_adapter.command(
                'haiku', (p6j.PACKAGE / 'vendor/prompt.txt').read_text(),
                'P6j synthetic offline source. Alpha uses Beta.\n', Path(workspace), binary=binary)
            argv[argv.index('--model') + 1] = profile['model_id']
            proc = subprocess.run(argv, input=source, env=env, cwd=workspace,
                                  text=True, capture_output=True, timeout=300)
            try:
                obj = json.loads(proc.stdout)
            except ValueError:
                obj = {}
            safe_result = {k: obj.get(k) for k in
                           ('type', 'subtype', 'is_error', 'num_turns', 'stop_reason')}
            markers = ('Invalid API key', 'Please run /login', 'Not logged in',
                       'authentication_error', 'API Error', 'entities')
            outcome = dict(returncode=proc.returncode, cli_result=safe_result,
                           stdout_sha256=p6j.digest(proc.stdout.encode()),
                           stderr_sha256=p6j.digest(proc.stderr.encode()),
                           output_markers={m: m in proc.stdout + proc.stderr for m in markers})
    finally:
        server.done.set()
        server.shutdown()
        thread.join()
        server.server_close()
    rows = [json.loads(line) for line in log.read_text().splitlines()]
    auth = [r for r in rows if r['kind'] == 'auth_shape']
    routing_ok = (server.dispatches == 1 and proc.returncode == 0
                  and safe_result['is_error'] is False and len(auth) == 1
                  and auth[0]['bearer_authorization'] and not auth[0]['api_key_header_present'])
    evidence = dict(schema_version='fp-P6m-subscription-routing/v1',
                    cli_sha256=profile['cli_sha256'],
                    profile_sha256=p6j.digest(profile_path(scope).read_bytes()),
                    auth_status=safe_status, auth_overrides_removed=list(AUTH_OVERRIDES),
                    effective_controls=profile['transport_environment'],
                    provider_dispatches=server.dispatches,
                    elapsed_seconds=round(time.monotonic() - started, 3),
                    outcome=outcome, subscription_base_url_honoured=routing_ok,
                    no_cloud_request='Loopback fake provider only; all proxy variants refuse CONNECT; no upstream forwarding',
                    provider_log_sha256=p6j.digest(log.read_bytes()),
                    harness_sha256=p6j.digest(Path(__file__).read_bytes()))
    p6j.save(evidence_path, evidence)
    print(json.dumps(evidence, indent=2))
    return 0 if routing_ok else 2


if __name__ == '__main__':
    raise SystemExit(main())
