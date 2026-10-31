"""Input admission and per-invocation guard for byte-pinned claude -p.

The controlled input is compact, sorted, ensure_ascii=False JSON in UTF-8.
P6j/P6k measured 6,208 full canonical bytes for 2,998 controlled bytes:
3,210 bytes of CLI overhead. Allow 50,000 bytes (46,790 margin, >15x).
One token per byte is a conservative byte-tokenizer policy, conditional on
the pinned CLI overhead premise; it is not an Anthropic token measurement.
"""
from datetime import datetime, timezone
import http.client
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import socket
import threading
from urllib.parse import urlsplit

from .scope import canonical

INPUT_LIMIT = 1_000_000
OUTPUT_LIMIT = 64_000
DISPATCH_LIMIT = 2
INVOCATION_RESERVE = DISPATCH_LIMIT * (INPUT_LIMIT + OUTPUT_LIMIT)
CLI_OVERHEAD_ALLOWANCE = 50_000
RESERVATION_POLICY = 'per-unit-admitted-input/v1'
DISPATCH_BASIS = 'per-invocation loopback relay: upstream POST /v1/messages dispatch slots'


def input_admission(prompt, source):
    controlled = len(canonical({'system': prompt, 'messages': [
        {'role': 'user', 'content': source}]}).encode('utf-8'))
    upper = controlled + CLI_OVERHEAD_ALLOWANCE
    return dict(instrument='canonical UTF-8 bytes plus pinned CLI overhead allowance/v2',
                controlled_input_bytes=controlled,
                cli_overhead_allowance_bytes=CLI_OVERHEAD_ALLOWANCE,
                input_upper_bound=upper, input_limit=INPUT_LIMIT, admitted=upper <= INPUT_LIMIT)


def invocation_reserve(profile, admission):
    """V5 charges the byte-token upper bound for both allowed dispatches."""
    if profile['schema_version'] != 'fp-graph-profile/v5':
        return profile['per_invocation_reserve']  # Historical accounting only.
    controlled, upper = admission.get('controlled_input_bytes'), admission.get('input_upper_bound')
    if (type(controlled) is not int or controlled <= 0 or type(upper) is not int
            or upper != controlled + CLI_OVERHEAD_ALLOWANCE
            or admission.get('cli_overhead_allowance_bytes') != CLI_OVERHEAD_ALLOWANCE
            or admission.get('input_limit') != INPUT_LIMIT
            or admission.get('admitted') is not True or upper > INPUT_LIMIT):
        raise ValueError('invalid per-unit input admission')
    return DISPATCH_LIMIT * (upper + OUTPUT_LIMIT)


class DispatchRelay:
    """One invocation, two nonrefundable dispatch slots, no upstream retries.

    Count and persist BEFORE connecting upstream. Every continuation passes the
    full wire-byte and output-limit gates. A refusal latches the invocation shut.
    Only metadata is retained; bodies and authentication headers stay in memory.
    """
    def __init__(self, upstream, *, record=None, input_limit=INPUT_LIMIT, timeout=300):
        self.upstream = urlsplit(upstream)
        if (self.upstream.scheme not in ('http', 'https') or not self.upstream.hostname
                or self.upstream.username or self.upstream.password
                or self.upstream.query or self.upstream.fragment):
            raise ValueError('invalid relay upstream URL')
        self.record = record
        self.input_limit, self.timeout = input_limit, timeout
        self.records, self.dispatches, self.failure = [], 0, None
        self.lock = threading.Lock()
        self.connections = set()
        self.clients = set()
        self.closing = False
        self.server = ThreadingHTTPServer(('127.0.0.1', 0), _RelayHandler)
        self.server.daemon_threads = False  # ThreadingHTTPServer defaults to True.
        self.server.relay = self
        self.port = self.server.server_port
        self.url = 'http://127.0.0.1:' + str(self.port)

    def __enter__(self):
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        return self

    def __exit__(self, *args):
        with self.lock:
            self.closing = True
        self.server.shutdown()
        with self.lock:
            for client in self.clients:
                try:
                    client.shutdown(socket.SHUT_RDWR)
                except OSError:
                    pass
            for connection in self.connections:
                if connection.sock:
                    try:
                        connection.sock.shutdown(socket.SHUT_RDWR)
                    except OSError:
                        pass
                connection.close()
        self.server.server_close()  # Join handlers after cancelling upstream I/O.
        self.thread.join()

    def save(self):
        # Called under lock, serializing durable receipt updates with admission.
        if self.record:
            self.record([dict(row) for row in self.records])

    def admit(self, length, raw, valid_path):
        with self.lock:
            max_tokens = None
            reason = self.failure
            if not reason and self.dispatches >= DISPATCH_LIMIT:
                reason = 'dispatch_limit_rejected'
            if not reason and (length is None or not valid_path):
                reason = 'request_shape_rejected'
            if not reason and length > self.input_limit:
                reason = 'input_bound_rejected'
            if not reason:
                try:
                    value = json.loads(raw)
                    max_tokens = value.get('max_tokens')
                    if type(max_tokens) is not int or not 0 < max_tokens <= OUTPUT_LIMIT:
                        reason = 'output_bound_rejected'
                except (ValueError, AttributeError):
                    reason = 'request_shape_rejected'
            row = dict(at=datetime.now(timezone.utc).isoformat(), body_bytes=length,
                       max_tokens=max_tokens, status=reason or 'dispatching',
                       forwarded=not reason, ordinal=len(self.records) + 1)
            self.records.append(row)
            if reason:
                self.failure = reason
            else:
                self.dispatches += 1
            try:
                self.save()
            except Exception:
                # No receipt, no dispatch. A consumed slot is never recycled.
                self.failure = 'receipt_write_failed'
                row.update(status=self.failure, forwarded=False)
            return row, not self.failure

    def finish(self, row, status):
        with self.lock:
            row['status'] = status
            try:
                self.save()
            except Exception:
                self.failure = 'receipt_write_failed'


class _RelayHandler(BaseHTTPRequestHandler):
    protocol_version = 'HTTP/1.1'

    def setup(self):
        super().setup()
        with self.server.relay.lock:
            self.server.relay.clients.add(self.connection)

    def finish(self):
        try:
            super().finish()
        finally:
            with self.server.relay.lock:
                self.server.relay.clients.discard(self.connection)

    def log_message(self, *args):
        pass

    def refuse(self):
        # P6m's pinned-CLI probe verifies this generic 400 is fatal, no retry.
        body = b'{"type":"error","error":{"type":"invalid_request_error","message":"Invocation guard refused request"}}'
        try:
            self.send_response(400)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Content-Length', str(len(body)))
            self.send_header('Connection', 'close')
            self.end_headers()
            self.wfile.write(body)
        except OSError:
            pass
        self.close_connection = True

    def do_GET(self):
        self.refuse()

    do_CONNECT = do_PUT = do_DELETE = do_PATCH = do_HEAD = do_GET

    def do_POST(self):
        relay = self.server.relay
        self.connection.settimeout(relay.timeout)
        lengths = self.headers.get_all('Content-Length', [])
        try:
            length = int(lengths[0]) if len(lengths) == 1 and not self.headers.get('Transfer-Encoding') else None
            if length is not None and length < 0:
                length = None
        except ValueError:
            length = None
        raw = b''
        if length is not None and length <= relay.input_limit:
            try:
                raw = self.rfile.read(length)
            except OSError:
                length = None
            if length is not None and len(raw) != length:
                length = None
        path = urlsplit(self.path)
        row, admitted = relay.admit(length, raw, path.path == '/v1/messages' and not path.netloc)
        if not admitted:
            self.refuse()
            return
        connection_type = http.client.HTTPSConnection if relay.upstream.scheme == 'https' else http.client.HTTPConnection
        connection = connection_type(relay.upstream.hostname, relay.upstream.port, timeout=relay.timeout)
        with relay.lock:
            if relay.closing:
                self.close_connection = True
                return
            relay.connections.add(connection)
        status = 'upstream_error'
        try:
            # Bound the socket-establishment window, then recheck shutdown before
            # sending any bytes. Shutdown can miss a socket still in connect().
            connection.timeout = min(5, relay.timeout)
            connection.connect()
            connection.auto_open = 0  # Teardown must never trigger an implicit reconnect.
            with relay.lock:
                if relay.closing or connection.sock is None:
                    raise OSError('relay closed')
                connection.sock.settimeout(relay.timeout)
            target = relay.upstream.path.rstrip('/') + self.path
            connection.putrequest('POST', target, skip_accept_encoding=True)
            # Host is selected for upstream. All authentication headers and raw
            # entity bytes pass unchanged. Never follow redirects or use proxies.
            for key, value in self.headers.items():
                if key.lower() not in ('host', 'connection', 'proxy-connection'):
                    connection.putheader(key, value)
            connection.endheaders(raw)
            response = connection.getresponse()
            status = response.status
            if 300 <= status < 400:
                # Passing a Location header could let fetch follow a redirect
                # outside the counting path. The relay itself never redirects.
                with relay.lock:
                    relay.failure = 'upstream_redirect_rejected'
                relay.finish(row, relay.failure)
                self.refuse()
                return
            relay.finish(row, status)
            self.send_response_only(response.status, response.reason)
            for key, value in response.getheaders():
                if key.lower() not in ('connection', 'transfer-encoding'):
                    self.send_header(key, value)
            self.send_header('Connection', 'close')
            self.end_headers()
            # read1 streams SSE immediately and preserves truncation failures.
            while chunk := response.read1(65536):
                self.wfile.write(chunk)
                self.wfile.flush()
        except (OSError, http.client.HTTPException):
            relay.finish(row, 'upstream_error' if status == 'upstream_error' else 'stream_error')
        finally:
            self.close_connection = True
            connection.close()
            with relay.lock:
                relay.connections.discard(connection)
