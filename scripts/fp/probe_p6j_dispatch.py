"""P6j: run the pinned production execute entry point against loopback fixtures only.

No run(), extraction receipt, source catalog or cloud provider is used. The server
does not cap dispatches: after an injected fault it answers subsequent attempts
normally, so retries/fallback/continuations are visible rather than blocked.
"""
import argparse
from datetime import datetime, timezone
import hashlib
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import shutil
import socket
import subprocess
import sys
import threading
import time
from unittest.mock import patch
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from knowledge_base.graph import extract
from knowledge_base.graph.scope import DEFAULT_SCOPE, PACKAGE, load_scope, verify_profile

SCENARIOS = ['normal', '429', '529', 'disconnect_before_headers',
             'disconnect_after_headers', 'timeout', 'malformed_body',
             'max_tokens', 'thinking_only', 'over_bound_input']


def digest(data):
    return hashlib.sha256(data).hexdigest()


def encoded(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()


def save(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + '\n')


class Fixture(ThreadingHTTPServer):
    daemon_threads = True

    def __init__(self, scenario, log):
        super().__init__(('127.0.0.1', 0), Handler)
        self.scenario, self.log = scenario, log
        self.dispatches = 0
        self.lock = threading.Lock()
        self.done = threading.Event()

    def record(self, **row):
        with self.lock:
            with self.log.open('a') as stream:
                stream.write(json.dumps(dict(at=datetime.now(timezone.utc).isoformat(),
                                            scenario=self.scenario, **row)) + '\n')
                stream.flush()
                os.fsync(stream.fileno())


class Handler(BaseHTTPRequestHandler):
    protocol_version = 'HTTP/1.1'

    def log_message(self, *args):
        pass

    def reply(self, code, body, content_type='application/json', **headers):
        self.send_response(code)
        self.send_header('Content-Type', content_type)
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Connection', 'close')
        for key, value in headers.items():
            self.send_header(key, value)
        self.end_headers()
        try:
            self.wfile.write(body)
            self.wfile.flush()
        except (BrokenPipeError, ConnectionResetError):
            pass
        self.close_connection = True

    def do_CONNECT(self):
        # Routing safeguard: never tunnel to any external endpoint.
        self.server.record(kind='blocked_proxy_connect', target=self.path.split('@')[-1])
        self.reply(502, b'{"error":"P6j loopback-only fixture; no upstream"}')

    def do_GET(self):
        self.server.record(kind='non_inference_get', path=urlsplit(self.path).path)
        self.reply(404, b'{"error":"no such fixture endpoint"}')

    def do_POST(self):
        length = int(self.headers.get('Content-Length', '0'))
        raw = self.rfile.read(length)
        path = urlsplit(self.path).path
        # No headers, keys, credentials or inherited environment are logged.
        try:
            request = json.loads(raw)
        except ValueError:
            request = {}
        inference = path.rstrip('/') == '/v1/messages'
        count = path.rstrip('/') == '/v1/messages/count_tokens'
        if inference:
            with self.server.lock:
                self.server.dispatches += 1
                ordinal = self.server.dispatches
        else:
            ordinal = None
        # Fixture token basis is intentionally explicit: one UTF-8 byte of the
        # complete canonical request excluding model/output/stream controls.
        # This is NOT an Anthropic tokenizer and cannot certify its token bound.
        input_fields = {k: v for k, v in request.items()
                        if k not in ('model', 'max_tokens', 'stream')}
        fixture_tokens = len(encoded(input_fields))
        self.server.record(kind='inference' if inference else 'count_tokens' if count else 'other_post',
                           ordinal=ordinal, path=path, peer=self.client_address[0],
                           host=self.headers.get('Host'), body_bytes=len(raw),
                           body_sha256=digest(raw), input_utf8_bytes=fixture_tokens,
                           fixture_input_tokens=fixture_tokens,
                           input_basis='fake provider: one UTF-8 byte per token; not Anthropic',
                           model=request.get('model'), max_tokens=request.get('max_tokens'),
                           stream=request.get('stream'), fields=sorted(request),
                           source_text_occurrences=sum(
                               str(m.get('content', '')).count('P6j synthetic')
                               for m in request.get('messages', [])))
        if count:
            self.reply(200, encoded({'input_tokens': fixture_tokens}))
            return
        if not inference:
            self.reply(404, b'{"error":"no upstream"}')
            return
        scenario = self.server.scenario if ordinal == 1 else 'normal'
        self.server.record(kind='injection', ordinal=ordinal, behavior=scenario)
        if scenario in ('429', '529'):
            error_type = 'rate_limit_error' if scenario == '429' else 'overloaded_error'
            self.reply(int(scenario), encoded({'type': 'error', 'error': {
                'type': error_type, 'message': 'P6j injected local fixture error'}}))
            return
        if scenario == 'disconnect_before_headers':
            self.connection.shutdown(socket.SHUT_RDWR)
            self.close_connection = True
            return
        if scenario == 'timeout':
            # Retain production's 300-second timeout; do not shorten SDK clocks.
            self.server.done.wait(330)
            self.close_connection = True
            return
        streaming = request.get('stream', False)
        if scenario == 'disconnect_after_headers':
            self.send_response(200)
            self.send_header('Content-Type', 'text/event-stream' if streaming else 'application/json')
            self.send_header('Content-Length', '100000')
            self.end_headers()
            self.wfile.flush()
            self.connection.shutdown(socket.SHUT_RDWR)
            self.close_connection = True
            return
        if scenario == 'malformed_body':
            self.reply(200, b'event: message_start\ndata: {broken-json\n\n' if streaming else b'{broken-json',
                       'text/event-stream' if streaming else 'application/json')
            return
        reason = 'max_tokens' if scenario == 'max_tokens' else 'end_turn'
        text = '{"entities":[],"relations":[],"omissions":[]}'
        content = [{'type': 'thinking', 'thinking': 'P6j local synthetic thinking.', 'signature': 'p6j-fake'}] if scenario == 'thinking_only' else [{'type': 'text', 'text': text}]
        usage = dict(input_tokens=fixture_tokens, cache_creation_input_tokens=0,
                     cache_read_input_tokens=0, output_tokens=16)
        message = dict(id='msg_p6j_' + str(ordinal), type='message', role='assistant',
                       model=request.get('model'), content=content, stop_reason=reason,
                       stop_sequence=None, usage=usage)
        if not streaming:
            self.reply(200, encoded(message))
            return
        start = dict(message, content=[], stop_reason=None, usage=dict(usage, output_tokens=0))
        block = content[0]
        events = [('message_start', {'type': 'message_start', 'message': start}),
                  ('content_block_start', {'type': 'content_block_start', 'index': 0,
                                           'content_block': dict(block, **({'thinking': ''} if block['type'] == 'thinking' else {'text': ''}))})]
        if block['type'] == 'thinking':
            deltas = [{'type': 'thinking_delta', 'thinking': block['thinking']},
                      {'type': 'signature_delta', 'signature': 'p6j-fake'}]
        else:
            deltas = [{'type': 'text_delta', 'text': text}]
        events.extend(('content_block_delta', {'type': 'content_block_delta', 'index': 0, 'delta': d}) for d in deltas)
        events.extend([('content_block_stop', {'type': 'content_block_stop', 'index': 0}),
                       ('message_delta', {'type': 'message_delta', 'delta': {
                           'stop_reason': reason, 'stop_sequence': None}, 'usage': {'output_tokens': 16}}),
                       ('message_stop', {'type': 'message_stop'})])
        body = b''.join(b'event: ' + name.encode() + b'\ndata: ' + encoded(value) + b'\n\n'
                        for name, value in events)
        self.reply(200, body, 'text/event-stream', **{'request-id': 'req_p6j_' + str(ordinal)})


def pin(tokenizer_path, evidence_path):
    profile = verify_profile(load_scope(DEFAULT_SCOPE, ready=False))
    binary = Path(shutil.which('claude')).resolve()
    targets = {'cli': binary, 'profile': PACKAGE / 'profile.json',
               'prompt': PACKAGE / 'vendor/prompt.txt', 'validator': PACKAGE / 'vendor/m3_validator.py',
               'adapter': PACKAGE / 'vendor/m6c_adapter.py', 'tokenizer': tokenizer_path,
               'scope': DEFAULT_SCOPE, 'harness': Path(__file__)}
    hashes = {name: dict(path=str(path), sha256=digest(path.read_bytes())) for name, path in targets.items()}
    assert hashes['cli']['sha256'] == profile['cli_sha256']
    assert hashes['tokenizer']['sha256'] == profile['source_tokenizer_sha256']
    # Fail before launching any model process for inherited alternate providers.
    selectors = [k for k, v in os.environ.items() if k.startswith('CLAUDE_CODE_USE_') and v not in ('', '0', 'false')]
    assert not selectors, 'Alternate provider selector present; offline fixture cannot certify routing'
    evidence = dict(schema_version='fp-P6j-evidence/v1',
                    created_at=datetime.now(timezone.utc).isoformat(),
                    reviewer='Codex, P6j offline coordinator probe',
                    scope='P6 transport-bound steps 1 and 2 only',
                    pins=hashes, verify_profile='PASS: verify_profile(load_scope(DEFAULT_SCOPE, ready=False))',
                    model_requested=profile['model_id'], effective_controls=profile['transport_environment'],
                    timeout_seconds=profile['timeout_seconds'], invocations=[],
                    network=dict(provider='local fake Anthropic Messages API bound to 127.0.0.1',
                                 credentials='dummy API key; never recorded',
                                 routing='ANTHROPIC_BASE_URL plus HTTP_PROXY/HTTPS_PROXY/ALL_PROXY to the local fixture; NO_PROXY=127.0.0.1,localhost; proxy refuses all CONNECT/upstream forwarding',
                                 alternate_provider_selectors_present=False,
                                 sandbox_note='macOS sandbox-exec was probed with /usr/bin/true, but nested sandbox_apply is not permitted; no CLI launched during this check'),
                    provider_input_counter=dict(instrument='fixture byte tokenizer over all canonical input fields',
                                                anthopic_token_error_bound=None,
                                                limitation='No Anthropic tokenizer is available offline; fixture counts and M3 counts are not provider-token proof.'),
                    single_request_bound_verified=False)
    save(evidence_path, evidence)
    return profile, evidence


def run_case(name, profile, evidence, evidence_path, log):
    prompt = (PACKAGE / 'vendor/prompt.txt').read_text()
    source = 'P6j synthetic offline source. Alpha uses Beta.\n'
    if name == 'over_bound_input':
        source += 'x ' * 1_100_001
    server = Fixture(name, log)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    base = 'http://127.0.0.1:' + str(server.server_port)
    route = dict(ANTHROPIC_BASE_URL=base, ANTHROPIC_API_KEY='p6j-dummy-local-only',
                 HTTP_PROXY=base, HTTPS_PROXY=base, ALL_PROXY=base,
                 NO_PROXY='127.0.0.1,localhost', http_proxy=base, https_proxy=base,
                 all_proxy=base, no_proxy='127.0.0.1,localhost')
    original_run = subprocess.run
    capture = {}

    def observe(argv, **kwargs):
        assert argv[argv.index('--model') + 1] == profile['model_id']
        assert kwargs['input'] == source
        assert kwargs['timeout'] == 300
        assert all(kwargs['env'][k] == v for k, v in profile['transport_environment'].items())
        assert kwargs['env']['ANTHROPIC_BASE_URL'] == base
        assert kwargs['env']['ANTHROPIC_API_KEY'] == route['ANTHROPIC_API_KEY']
        capture.update(argv=argv, argv_sha256=digest(encoded(argv)),
                       argv_hash_basis='UTF-8 sorted-key compact JSON array',
                       stdin_sha256=digest(source.encode()), stdin_utf8_bytes=len(source.encode()),
                       stdin_fixture_tokens=len(source.encode()), prompt_sha256=digest(prompt.encode()),
                       cwd=kwargs['cwd'], cwd_fresh_temporary=True,
                       effective_controls={k: kwargs['env'][k] for k in profile['transport_environment']},
                       provider_base_url=base, dummy_key_verified=True, timeout_seconds=kwargs['timeout'])
        try:
            proc = original_run(argv, **kwargs)
        except subprocess.TimeoutExpired:
            capture['process_outcome'] = 'production 300-second subprocess timeout'
            capture['returncode'] = None
            raise
        capture.update(returncode=proc.returncode, process_outcome='exited',
                       stdout_bytes=len(proc.stdout.encode()), stdout_sha256=digest(proc.stdout.encode()),
                       stderr_bytes=len(proc.stderr.encode()), stderr_sha256=digest(proc.stderr.encode()))
        # Retain only response/control fields, never arbitrary CLI logs or stderr.
        try:
            obj = json.loads(proc.stdout)
            capture['cli_result'] = {k: obj.get(k) for k in ('type', 'subtype', 'is_error', 'num_turns', 'stop_reason', 'usage', 'modelUsage')}
            capture['result_text_sha256'] = digest(str(obj.get('result', '')).encode())
        except (ValueError, AttributeError):
            capture['cli_result'] = None
        return proc

    started = time.monotonic()
    server.record(kind='run_start', stdin_sha256=digest(source.encode()), provider_base_url=base)
    try:
        with patch.dict(os.environ, route), patch.object(extract.subprocess, 'run', observe):
            result = extract.execute(prompt, source, profile)
        capture['execute_result'] = {k: v for k, v in result.items() if k != 'raw_output'}
        capture['raw_output_sha256'] = digest(result['raw_output'].encode())
    finally:
        server.done.set()
        server.shutdown()
        thread.join()
        server.server_close()
    capture.update(scenario=name, elapsed_seconds=round(time.monotonic() - started, 3),
                   dispatches=server.dispatches, second_attempt_observed=server.dispatches >= 2,
                   observer_blocks_second_attempt=False)
    server.record(kind='run_end', dispatches=server.dispatches, returncode=capture.get('returncode'),
                  process_outcome=capture.get('process_outcome'))
    evidence['invocations'].append(capture)
    evidence['provider_log'] = dict(path=str(log.relative_to(ROOT)), sha256=digest(log.read_bytes()))
    save(evidence_path, evidence)
    print(json.dumps({k: capture.get(k) for k in ('scenario', 'dispatches', 'second_attempt_observed', 'elapsed_seconds', 'returncode', 'process_outcome')}), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--tokenizer', type=Path, required=True)
    parser.add_argument('--scenario', choices=SCENARIOS, action='append')
    parser.add_argument('--evidence', type=Path, default=ROOT / 'research/FP/units/P6j-evidence.json')
    parser.add_argument('--log', type=Path, default=ROOT / 'research/FP/units/P6j-provider.jsonl')
    args = parser.parse_args()
    if args.evidence.exists() or args.log.exists():
        raise SystemExit('Refusing to overwrite existing evidence/log; choose new output paths')
    profile, evidence = pin(args.tokenizer, args.evidence)
    for name in args.scenario or SCENARIOS:
        run_case(name, profile, evidence, args.evidence, args.log)


if __name__ == '__main__':
    main()
