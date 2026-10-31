#!/usr/bin/env python3
"""Sequential answer attempts, with gateway-only evidence and durable no-retry reservations.

AB9 takes sampling from the pinned engine and caps streamed visible answer text.
"""
import argparse
import copy
from datetime import datetime
from pathlib import Path
import sqlite3
import socket
import subprocess
import threading
import time
import sys
import urllib.error
import urllib.request

if __package__ in (None, ''):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from scripts.fp import ab_study as S
from scripts.fp.ab_study import C
from scripts.fp import ab_live as L


class ProtocolViolation(ValueError):
    pass


class BudgetExhausted(Exception):
    pass


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def post(url, key_file, payload, timeout):
    began = time.monotonic()
    key = Path(key_file).read_text().strip()
    C.require(key and '\n' not in key, 'invalid key file')
    request = urllib.request.Request(url, C.encoded(payload).encode(),
             {'Authorization': 'Bearer ' + key, 'Content-Type': 'application/json',
              'Accept': 'application/json, text/event-stream'})
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), NoRedirect())
    with opener.open(request, timeout=max(0.001, timeout)) as response:
        sock = getattr(getattr(getattr(response, 'fp', None), 'raw', None), '_sock', None)
        def interrupt():
            if sock:
                try:
                    sock.shutdown(socket.SHUT_RDWR)
                except OSError:
                    pass
        timer = threading.Timer(max(.001, timeout - (time.monotonic() - began)), interrupt)
        timer.daemon = True
        timer.start()
        try:
            data = response.read(32 * 1024 * 1024 + 1)
        finally:
            timer.cancel()
        if time.monotonic() - began >= timeout:
            raise TimeoutError('gateway wall-clock deadline')
        C.require(len(data) <= 32 * 1024 * 1024, 'oversized transport response')
        return C.V.decode(data.decode()) if data else {}


class Model:
    def __init__(self, url, key_file):
        self.url, self.key_file = url, key_file

    def __call__(self, payload, timeout):
        return post(self.url, self.key_file, payload, timeout)


class Gateway:
    """MCP HTTP client: selects an already operator-bound active budget; never resets it."""
    def __init__(self, url, key_file, budget_id):
        self.url, self.key_file, self.budget_id = url, key_file, budget_id
        self.serial = 0

    def rpc(self, method, params, timeout):
        self.serial += 1
        result = post(self.url, self.key_file, dict(jsonrpc='2.0', id=self.serial,
                      method=method, params=params), timeout)
        if 'error' in result:
            if result['error'].get('message') == 'Budget exhausted: no model-visible read can fit, including its limit notice.':
                raise BudgetExhausted()
            # A transport refusal is not itself proof of budget exhaustion.
            raise ConnectionError('gateway delivery refused; inspect authority log')
        return result['result']

    def tools(self, timeout):
        deadline = time.monotonic() + timeout
        self.initialize(timeout)
        return self.rpc('tools/list', {}, time_left(deadline))['tools']

    def initialize(self, timeout):
        if not getattr(self, 'initialized', False):
            deadline = time.monotonic() + timeout
            self.rpc('initialize', dict(protocolVersion='2025-03-26', capabilities={},
                     clientInfo=dict(name='fp-ab9', version='1')), timeout)
            post(self.url, self.key_file, dict(jsonrpc='2.0', method='notifications/initialized'), time_left(deadline))
            self.initialized = True

    def call(self, name, arguments, timeout, selector=True):
        deadline = time.monotonic() + timeout
        self.initialize(timeout)
        params = dict(name=name, arguments=arguments)
        if selector:
            params['_meta'] = dict(mind=dict(question_budget_id=self.budget_id if selector is True else selector))
        return self.rpc('tools/call', params, time_left(deadline))


def time_left(deadline):
    remaining = deadline - time.monotonic()
    if remaining <= 0:
        raise TimeoutError('gateway attempt deadline elapsed')
    return remaining


class Evidence:
    def __init__(self, config, arm, gateway, counter):
        self.config, self.arm, self.gateway, self.counter = config, arm, gateway, counter
        self.used = 0
        self.read_ids = set()
        self.allowed = {t['function']['name'] for t in config['tools'][arm]}

    def read(self, name, arguments, timeout, selector=True):
        if name not in self.allowed:
            raise ProtocolViolation('unavailable tool requested')
        # Nested legacy operations cannot expand the allowlist or gain image/memory routes.
        if name == 'legacy_read' and arguments.get('operation') not in S.ORDINARY[:8]:
            raise ProtocolViolation('unavailable legacy operation')
        if name == 'mind_status' and arguments.get('component') == 'memory':
            raise ProtocolViolation('memory is outside study permissions')
        response = self.gateway.call(name, arguments, timeout, selector)
        rendered = S.render(response)
        metadata = response.get('_meta', {}).get('mind')
        if not isinstance(metadata, dict):
            raise ProtocolViolation('missing gateway accounting metadata')
        budget = metadata.get('budget', {})
        charge = self.counter(rendered)
        if not (budget.get('question_budget_id') == self.gateway.budget_id and
                budget.get('counter') == self.config['protocol']['budget']['counter'] and
                budget.get('serialization_revision') == self.config['protocol']['budget']['renderer_revision'] and
                type(budget.get('tokens_used')) is int and budget['tokens_used'] == self.used + charge and
                budget.get('tokens_remaining') == 6000 - budget['tokens_used'] and
                0 < charge <= 6000 - self.used):
            raise ProtocolViolation('budget/counter/renderer cumulative accounting differs')
        for pin in ('source_snapshot', 'index_snapshot', 'graph_snapshot', 'privacy_scope'):
            if metadata.get(pin) != self.config['snapshots'][pin]:
                raise ProtocolViolation('snapshot or privacy pin differs')
        read_id = metadata.get('read_id')
        if not isinstance(read_id, str) or read_id in self.read_ids:
            raise ProtocolViolation('missing or reused read ID')
        self.read_ids.add(read_id)
        self.used += charge
        record = dict(at=S.now(), name=name, arguments=arguments, response=response,
                      rendered_sha256=C.sha(rendered), charge=charge, used=self.used,
                      remaining=6000 - self.used, read_id=read_id)
        return rendered, record


def payload(config, question, arm, messages=None):
    execution = config['protocol']['execution']
    if messages is None:
        messages = [dict(role='system', content=config['answer_instructions']),
                    dict(role='user', content=question['wording'])]
    result = dict(model=config['protocol']['answer_model']['id'], messages=copy.deepcopy(messages),
                  tools=config['tools'][arm], temperature=0, max_tokens=1024, stream=False,
                  parallel_tool_calls=False)
    if execution['model_seed'] is not None:
        result['seed'] = 42
    if L.enabled(config):
        for field in ('temperature', 'seed', 'max_tokens'):
            result.pop(field, None)
        result.update(stream=True, stream_options=dict(include_usage=True))
    return result


def attempt(config, question, arm, model, gateway, counter, directory, digest, *, clock=time.monotonic):
    """An interrupted reservation is terminal crash, never a second model attempt."""
    directory = Path(directory)
    terminal = directory / 'terminal.json'
    if terminal.exists():
        result = C.load(terminal)
        C.require(result['manifest_sha256'] == digest, 'answer resume manifest mismatch')
        return result
    start = directory / 'start.json'
    if start.exists():
        saved = C.load(start)
        C.require(saved['manifest_sha256'] == digest, 'interrupted attempt belongs to another freeze')
        result = dict(saved, ended_at=S.now(), status='crash', answer='', violation=False,
                      output_tokens=sum(C.load(p)['payload'].get('usage', {}).get(
                                        'answer_tokens' if L.enabled(config) else 'completion_tokens', 0)
                                        for p in directory.glob('model/*-response.json')),
                      tool_attempts=len(list(directory.glob('tools/*-start.json'))),
                      evidence_tokens=sum(C.load(p)['charge'] for p in directory.glob('tools/*-result.json')),
                      interrupted=True)
        S.write_once(directory / 'failure.json', dict(at=S.now(), status='crash', phase='interrupted',
                                                    turn=len(list(directory.glob('model/*-request.json'))), tool_attempt=0))
        S.write_once(terminal, result)
        return result
    budget_id = gateway.budget_id
    started = dict(manifest_sha256=digest, qid=question['qid'], arm=arm, budget_id=budget_id,
                   started_at=S.now(), session_id=C.sha(C.encoded([digest, question['qid'], arm])))
    S.write_once(start, started)
    began, messages, evidence = clock(), payload(config, question, arm)['messages'], Evidence(config, arm, gateway, counter)
    status, answer, tools, output_tokens, violation = 'blank', '', 0, 0, False
    phase, turn = 'model', 0
    try:
        for turn in range(34):
            phase = 'model'
            remaining = 600 - (clock() - began)
            if remaining <= 0:
                status = 'timeout'
                break
            request = payload(config, question, arm, messages)
            if not L.enabled(config):
                request['max_tokens'] = 1024 - output_tokens
            S.write_once(directory / f'model/{turn:02}-request.json', dict(at=S.now(), payload=request))
            response = (model.generate(request, remaining, 1024 - output_tokens)
                        if L.enabled(config) else model(request, remaining))
            S.write_once(directory / f'model/{turn:02}-response.json', dict(at=S.now(), payload=response))
            used = response.get('usage', {}).get('answer_tokens' if L.enabled(config) else 'completion_tokens')
            if type(used) is not int or used < 0:
                raise ProtocolViolation('missing native output-token accounting')
            output_tokens += used
            if output_tokens > 1024:
                raise ProtocolViolation('native output token cap exceeded')
            if clock() - began >= 600:
                status = 'timeout'
                break
            choice = response['choices'][0]
            message = choice['message']
            C.require(message.get('role') == 'assistant', 'unexpected response role')
            content = message.get('content')
            C.require(content is None or isinstance(content, str), 'nontext model output')
            calls = message.get('tool_calls', [])
            messages.append(message)
            if L.enabled(config) and (response.get('output_cap_reached') or output_tokens >= 1024):
                answer, status = content or '', 'output_cap_reached'
                break
            if choice.get('finish_reason') == 'length' or (output_tokens >= 1024 and calls):
                answer, status = content or '', 'output_limit'
                break
            if not calls:
                answer = content or ''
                status = 'complete' if answer.strip() else 'blank'
                break
            for call in calls:
                if tools >= 32:
                    status = 'tool_limit'
                    break
                remaining = 600 - (clock() - began)
                if remaining <= 0:
                    status = 'timeout'
                    break
                tools += 1
                phase = 'tool'
                name = call['function']['name']
                arguments = C.V.decode(call['function']['arguments'])
                S.write_once(directory / f'tools/{tools:02}-start.json', dict(at=S.now(), name=name,
                             arguments=arguments, budget_id=budget_id, call_id=call['id']))
                text, log = evidence.read(name, arguments, remaining)
                S.write_once(directory / f'tools/{tools:02}-result.json', log)
                messages.append(dict(role='tool', tool_call_id=call['id'], content=text))
                if any(e.get('code') == 'budget_limit' for e in log['response']['_meta']['mind']['errors']):
                    status = 'budget_exhausted'
                    break
            if status in ('tool_limit', 'timeout', 'budget_exhausted'):
                break
    except BudgetExhausted:
        status = 'budget_exhausted'
    except ProtocolViolation:
        status, violation = 'protocol_violation', True
    except (TimeoutError,):
        status = 'timeout'
    except (ValueError, KeyError, TypeError, OSError, ConnectionError, IndexError):
        status = 'backend_failure'
    result = dict(started, ended_at=S.now(), status=status, answer=answer, violation=violation,
                  output_tokens=output_tokens, tool_attempts=tools, evidence_tokens=evidence.used,
                  interrupted=False)
    if L.enabled(config):
        result.update(output_token_basis='pinned engine tokenizer; visible text cumulative across turns',
                      reasoning_token_limit=None, reasoning_time_limit_seconds=600,
                      elapsed_seconds=clock() - began)
    if status != 'complete':
        S.write_once(directory / 'failure.json', dict(at=S.now(), status=status, phase=phase,
                                                    turn=turn, tool_attempt=tools))
    S.write_once(terminal, result)
    return result


def cutoff_time(until, now=None):
    """A stop on today's local clock; never roll an expired window to tomorrow."""
    now = now or datetime.now().astimezone()
    try:
        hour, minute = map(int, until.split(':'))
        stop = now.replace(hour=hour, minute=minute, second=0, microsecond=0)
    except (ValueError, TypeError):
        raise ValueError('--until requires HH:MM') from None
    C.require((hour, minute) <= (20, 50), '--until must be at or before 20:50 (600s before quiet time)')
    return stop


def run(config, questions, digest, output, model, gateway_factory, counter, *, until=None,
        wall_clock=lambda: datetime.now().astimezone()):
    S.runtime_check(config)
    with S.locked(output):
        S.write_once(Path(output) / 'schedule.json', S.schedule(questions))
        by_id = {q['qid']: q for q in questions}
        seen = set()
        for row in S.schedule(questions):
            gateway = gateway_factory(row)
            C.require(gateway.budget_id not in seen, 'budget reused across sessions')
            seen.add(gateway.budget_id)
            directory = Path(output) / 'records' / row['record_id']
            # Resolve a reserved interruption even outside the window, without a call.
            if (until is not None and wall_clock() >= until and
                    not (directory / 'start.json').exists()):
                return False
            result = attempt(config, by_id[row['qid']], row['arm'], model, gateway, counter,
                             directory, digest)
            C.require(not result['violation'], 'protocol violation invalidates run; no further study calls')
        marker = Path(output) / 'answers-complete.json'
        if not marker.exists():
            S.write_once(marker, dict(at=S.now(), manifest_sha256=digest))
        # The operator exports authority deliveries and admission proofs before sealing.
        return True


def live_preflight(config, digest, gateways, model, counter, native, report, acceptance):
    """Synthetic calls only. Never consume a study client's evidence allowance."""
    context_limit = L.validate_status(report, config)
    proof = synthetic_preflight(config, gateways, counter,
                                lambda r: native.context(r, context_limit))
    lists, denials = {}, []
    for arm in S.ARMS:
        lists[arm] = L.function_tools(gateways[arm].tools(30))
        C.require(lists[arm] == config['tools'][arm], 'gateway advertised schemas differ from freeze')
    for tool in S.ADDED:
        denied = gateways['control'].call(tool, {}, 30)
        C.require(any(e['code'] == 'permission' for e in denied['_meta']['mind']['errors']),
                  'control can dispatch a graph tool')
        denials.append(dict(name=tool, response=denied))
    graph = gateways['treatment'].call('mind_status', dict(component='graph'), 30)
    graph_data = C.V.decode(graph['content'][0]['text'])
    C.require(any(c['component'] == 'graph' and c['state'] == 'ready'
                  for c in graph_data['data']['components']), 'graph bridge unavailable')
    request = payload(config, dict(wording='Synthetic pre-flight. Return exactly AB9-PROBE. Do not call tools.'), 'treatment')
    outputs = [model(request, 600) for _ in range(2)]
    messages = [r['choices'][0]['message'] for r in outputs]
    C.require(messages[0] == messages[1] and
              outputs[0].get('reasoning_content', '') == outputs[1].get('reasoning_content', '') and
              messages[0].get('content') and not messages[0].get('tool_calls') and
              not any(r.get('output_cap_reached') for r in outputs), 'synthetic repeat output mismatch or failure')
    C.require(all(acceptance.get(k) is True for k in ('sandbox_isolation', 'reviewer_isolation', 'no_bypass')),
              'coordinator isolation acceptance missing')
    return dict(manifest_sha256=digest, approved_by=C.V.DELEGATED, at=S.now(), synthetic=False,
                effective_generation=dict(temperature=0, maximum_answer_tokens=1024, model_seed=42),
                generation_policy=copy.deepcopy(config['generation_policy']), engine_status=report,
                repeat_request=request, repeat_outputs=outputs, repeat_outputs_match=True, preflight=proof,
                tool_lists=lists, control_graph_denials=denials, graph_status=graph,
                renderer_parity=True, cumulative_accounting=True, unique_binding=True,
                native_context_both_arms=True, source_model_adapter_pins=True,
                sandbox_isolation=True, reviewer_isolation=True, no_bypass=True,
                engine_sampling_verified=True, visible_output_cap_verified=True,
                reasoning_limit=dict(method='elapsed wall time per attempt', seconds=600))


def live(args):
    from scripts.fp.ab_check import tokenizer, check_pins
    manifest, digest, config, questions = S.load_freeze(args.manifest, args.expected_sha256)
    registration = S.receipt(args.receipt, digest, manifest)
    S.runtime_check(config)
    C.require(L.enabled(config), 'AB9 engine/stream generation policy required')
    check_pins(args.manifest, manifest, config)
    freeze = args.manifest.resolve().parent
    C.require(not args.output.resolve().is_relative_to(freeze), 'answers must be outside freeze')
    C.require(args.model_url == config['model_route'] and
              not args.model_key_file.resolve().is_relative_to(freeze) and
              not args.gateway_bindings.resolve().is_relative_to(freeze),
              'model route differs or private credential path enters freeze')
    complete_marker = args.output / 'answers-complete.json'
    if complete_marker.exists():
        C.require(C.load(complete_marker)['manifest_sha256'] == digest, 'answer completion digest differs')
        if (args.output / 'seal.json').exists():
            S.verify_seal(args.output, digest)
        return True
    # Stop before any network/model call outside the safe local daytime window.
    stop = cutoff_time(args.until)
    if datetime.now().astimezone() >= stop:
        return False
    bindings = C.load(args.gateway_bindings)
    L.binding_gate(bindings, questions, config, freeze)
    counter = tokenizer(config)
    native = L.freeze_native(freeze, config)
    def gateway(binding):
        return Gateway(bindings['url'], binding['key_file'], binding['budget_id'])
    with L.authority_session(bindings, args.start_gateway) as process:
        # Only startup tools/list is retried; no evidence/model request is repeated.
        probe = gateway(bindings['preflight']['control'])
        for retry in range(100):
            try:
                probe.tools(2)
                break
            except (OSError, ConnectionError):
                C.require(process is not None and process.poll() is None and retry < 99,
                          'gateway authority unavailable')
                time.sleep(.1)
        L.budgets_gate(bindings, config, args.output)
        report = L.engine_status(config['generation_policy']['status_argv'])
        context_limit = L.validate_status(report, config)
        model = L.StreamModel(args.model_url, args.model_key_file, native, context_limit)
        args.output.mkdir(parents=True, exist_ok=True)
        # Hold the session lock over preflight as well as the sequential runner.
        with S.locked(args.output.parent / (args.output.name + '-session')):
            admission = args.output / 'admission.json'
            if not admission.exists():
                C.require(not list(args.output.glob('records/*/start.json')), 'answers exist without admission')
                C.require(not (args.output / 'preflight-start.json').exists(), 'interrupted preflight; inspect before new study')
                S.write_once(args.output / 'preflight-start.json', dict(at=S.now(), manifest_sha256=digest))
                acceptance = C.load(V_path(freeze, config['isolation_acceptance']))
                def preflight_model(request, timeout):
                    available = (stop - datetime.now().astimezone()).total_seconds()
                    C.require(available > 0, 'daytime window ended during preflight')
                    return model(request, min(timeout, available))
                value = live_preflight(config, digest, {a: gateway(bindings['preflight'][a]) for a in S.ARMS},
                                       preflight_model, counter, native, report, acceptance)
                C.require(S.time_value(value['at']) > S.time_value(registration['registered_at']), 'admission predates registration')
                value['proof_inventory'] = dict(files=[C.artifact(V_path(freeze, config['isolation_acceptance']), freeze)])
                # Copy acceptance into answers so proof inventory remains self-contained.
                proof_path = args.output / 'proofs/isolation.json'
                S.write_once(proof_path, acceptance)
                value['proof_inventory'] = dict(files=[C.artifact(proof_path, args.output)])
                S.write_once(admission, value)
            else:
                C.require(C.load(admission)['manifest_sha256'] == digest, 'admission resume digest differs')
            session_dir = args.output / 'sessions' / S.now().replace(':', '-')
            S.write_once(session_dir / 'start.json', dict(at=S.now(), until=stop.isoformat(), engine_status=report))
            complete = run(config, questions, digest, args.output, model,
                           lambda row: gateway(bindings['records'][row['record_id']]), counter, until=stop)
            S.write_once(session_dir / 'end.json', dict(at=S.now(), complete=complete))
            return complete


def V_path(freeze, artifact):
    path = C.V.local_file(freeze, artifact['path'])
    C.require(C.artifact(path, freeze) == artifact, 'acceptance artifact changed')
    return path


def synthetic_preflight(config, gateways, counter, native_probe):
    """No study question. Uses real adapters live, deterministic fakes in unit tests.

    Native probe must count the exact complete chat-template input without clipping.
    This contract is intentionally insufficient to authorize the current relay.
    """
    records, ids = [], set()
    for arm in S.ARMS:
        gateway = gateways[arm]
        C.require(gateway.budget_id not in ids, 'preflight budget reused')
        ids.add(gateway.budget_id)
        evidence = Evidence(config, arm, gateway, counter)
        text, first = evidence.read('mind_status', {}, 30, selector=False)
        _, second = evidence.read('mind_status', {}, 30)
        C.require(second['used'] > first['used'], 'cumulative preflight accounting failed')
        rejected = False
        try:
            gateway.call('mind_status', {}, 30, selector='unbound-synthetic-budget')
        except (ValueError, ConnectionError):
            rejected = True
        C.require(rejected, 'gateway accepts an unbound budget ID')
        try:
            evidence.read('file_fallback', {}, 30)
        except ProtocolViolation:
            pass
        else:
            raise ProtocolViolation('adapter bypass exposed')
        request = capacity_request(config, arm)
        native = native_probe(request)
        C.require(native['input_sha256'] == C.sha(C.encoded(request)) and native['clipped'] is False and
                  native['input_tokens'] + 1024 <= native['context_limit'], 'native full-context probe failed')
        records.append(dict(arm=arm, first=first, second=second, native=native,
                            wrong_budget_rejected=True, adapter_bypass_rejected=True))
    return dict(synthetic_only=True, at=S.now(), probes=records,
                limitation='Does not establish host sandbox isolation or effective server generation settings')


def capacity_request(config, arm):
    request = payload(config, dict(wording='Synthetic capacity probe; no study question.'), arm)
    request['messages'].append(dict(role='assistant', content=None, tool_calls=[dict(id='synthetic',
                                type='function', function=dict(name='mind_status', arguments='{}'))]))
    request['messages'].append(dict(role='tool', tool_call_id='synthetic', content='evidence ' * 6000))
    return request


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--manifest', type=Path, required=True)
    parser.add_argument('--receipt', type=Path, required=True)
    parser.add_argument('--expected-sha256', required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--model-url', required=True)
    parser.add_argument('--model-key-file', type=Path, required=True)
    parser.add_argument('--gateway-bindings', type=Path, required=True,
                        help='private operator-bound client routes; not a model tool')
    parser.add_argument('--start-gateway', action='store_true', help='own a gateway process for this daytime session')
    parser.add_argument('--until', default='20:50', help='local HH:MM; latest 20:50 to be quiet by 21:00')
    args = parser.parse_args()
    try:
        complete = live(args)
        print('Answers complete.' if complete else 'Daytime session stopped cleanly; rerun the same command to continue.')
    except (ValueError, OSError, KeyError, TypeError, ImportError, sqlite3.Error, subprocess.SubprocessError):
        parser.exit(1, 'AB9 live answers BLOCKED: '
                    'AB9 engine/stream policy, pins and admission must pass; see AB9-run.md.\n')


if __name__ == '__main__':
    main()
