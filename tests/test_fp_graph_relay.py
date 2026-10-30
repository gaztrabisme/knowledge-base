"""Wire-level guard contracts; the upstream is always loopback."""
from concurrent.futures import ThreadPoolExecutor
from http.client import HTTPConnection, HTTPException
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import threading
import time

import pytest

from knowledge_base.graph.transport import DispatchRelay


@pytest.fixture
def upstream():
    class Requests(list):
        before_append = None
        redirect = False
        def append(self, value):
            if self.before_append:
                self.before_append()
            super().append(value)
    seen = Requests()

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args): pass
        def do_POST(self):
            seen.append((self.path, self.rfile.read(int(self.headers['Content-Length'])),
                         self.headers.get('Authorization'), self.headers.get('x-api-key')))
            self.send_response(302 if seen.redirect else 200)
            if seen.redirect:
                self.send_header('Location', 'http://127.0.0.1:1/v1/messages')
            self.send_header('Content-Length', '2')
            self.end_headers()
            self.wfile.write(b'{}')

    server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    yield 'http://127.0.0.1:' + str(server.server_port), seen
    server.shutdown()
    server.server_close()
    thread.join()


def post(relay, raw, path='/v1/messages?beta=true'):
    connection = HTTPConnection('127.0.0.1', relay.port, timeout=5)
    connection.request('POST', path, body=raw, headers={
        'Authorization': 'Bearer synthetic-secret', 'x-api-key': 'synthetic-key'})
    response = connection.getresponse()
    status = response.status
    response.read()
    connection.close()
    return status


def test_graph_relay_preserves_bytes_auth_and_atomically_caps_parallel_dispatches(upstream):
    base, seen = upstream
    raw = b'{ "max_tokens": 64, "messages": [{"text":"\\u65e5"}] }'
    durable = []
    def record(rows):
        # The pending dispatch must already be durable before the upstream sees it.
        durable.append(json.loads(json.dumps(rows)))
    def before_dispatch():
        assert durable and len(seen) < sum(r['forwarded'] for r in durable[-1])
    seen.before_append = before_dispatch
    with DispatchRelay(base, record=record) as relay:
        with ThreadPoolExecutor(max_workers=4) as pool:
            statuses = list(pool.map(lambda _: post(relay, raw), range(8)))
        assert statuses.count(200) == 2 and statuses.count(400) == 6
        assert relay.dispatches == len(seen) == 2
        assert len(relay.records) == 8
    assert all(row == ('/v1/messages?beta=true', raw, 'Bearer synthetic-secret', 'synthetic-key')
               for row in seen)
    assert durable and 'synthetic-secret' not in json.dumps(durable)
    assert all(set(r) == {'at', 'body_bytes', 'max_tokens', 'status', 'forwarded', 'ordinal'}
               for r in durable[-1])


def test_graph_relay_checks_full_wire_body_at_equality_and_latches_refusal(upstream):
    base, seen = upstream
    raw = b'{"max_tokens":64}'
    with DispatchRelay(base, input_limit=len(raw)) as relay:
        assert post(relay, raw) == 200
        assert post(relay, raw + b' ') == 400
        assert post(relay, raw) == 400
        assert relay.failure == 'input_bound_rejected'
        assert relay.dispatches == len(seen) == 1


def test_graph_relay_refuses_redirects_that_could_escape_the_counting_path(upstream):
    base, seen = upstream
    seen.redirect = True
    with DispatchRelay(base) as relay:
        assert post(relay, b'{"max_tokens":64}') == 400
        assert post(relay, b'{"max_tokens":64}') == 400
        assert len(seen) == relay.dispatches == 1
        assert relay.failure == 'upstream_redirect_rejected'


@pytest.mark.parametrize('raw', [b'{bad', b'{"max_tokens":64001}', b'{"max_tokens":true}'])
def test_graph_relay_refuses_unbounded_output_and_invalid_json(upstream, raw):
    base, seen = upstream
    with DispatchRelay(base) as relay:
        assert post(relay, raw) == 400
        assert relay.dispatches == 0 and not seen


def test_graph_relay_persistence_failure_prevents_upstream_effect(upstream):
    base, seen = upstream
    def crash(_):
        raise OSError('injected receipt persistence failure')
    with DispatchRelay(base, record=crash) as relay:
        assert post(relay, b'{"max_tokens":64}') == 400
        assert not seen and relay.failure == 'receipt_write_failed'


def test_graph_relay_exit_joins_handler_before_returning_final_receipt(upstream):
    base, seen = upstream
    entered, release, exited = (threading.Event() for _ in range(3))
    relay = DispatchRelay(base)
    original_finish = relay.finish

    def paused_finish(*args):
        entered.set()
        assert release.wait(5)
        original_finish(*args)

    relay.finish = paused_finish
    relay.__enter__()
    with ThreadPoolExecutor(max_workers=2) as pool:
        request = pool.submit(post, relay, b'{"max_tokens":64}')
        assert entered.wait(5)
        def close():
            relay.__exit__()
            exited.set()
        closer = pool.submit(close)
        try:
            assert not exited.wait(0.6), 'exit returned while the receipt could still change'
        finally:
            release.set()
        closer.result(timeout=5)
        # Teardown cancels the downstream socket; its outcome is unimportant.
        try:
            request.result(timeout=5)
        except (OSError, HTTPException):
            pass
    snapshot = json.dumps(relay.records)
    time.sleep(0.02)
    assert json.dumps(relay.records) == snapshot and relay.records[0]['status'] != 'dispatching'


def test_graph_dispatch_evidence_requires_eleven_cases_and_checks_injections(tmp_path, monkeypatch):
    from pathlib import Path
    monkeypatch.syspath_prepend(str(Path(__file__).resolve().parents[1] / 'scripts/fp'))
    from probe_p6m_dispatch import verify
    log = tmp_path / 'provider.jsonl'
    log.write_text('')
    with pytest.raises(AssertionError):
        verify(dict(invocations=[]), log)
    record = dict(at='now', ordinal=1, forwarded=True, status=200, body_bytes=100, max_tokens=64)
    case = dict(scenario='normal', provider_dispatches=1, dispatches_receipt=[record],
                execute_result=dict(transport_status=None, dispatches_observed=1,
                                    provider_record=dict(dispatches=[record])))
    rows = [dict(scenario='normal', kind='inference', ordinal=1, body_bytes=100, max_tokens=64),
            dict(scenario='normal', kind='auth_shape', bearer_authorization=True, api_key_header_present=False),
            dict(scenario='normal', kind='injection', behavior='normal')]
    log.write_text(''.join(json.dumps(row) + '\n' for row in rows))
    assert verify(dict(invocations=[case]), log, require_complete=False)['verdict'] == 'PARTIAL'
    with pytest.raises(AssertionError, match='eleven'):
        verify(dict(invocations=[case]), log)
    rows[-1]['behavior'] = '529'
    log.write_text(''.join(json.dumps(row) + '\n' for row in rows))
    with pytest.raises(AssertionError):
        verify(dict(invocations=[case]), log, require_complete=False)
