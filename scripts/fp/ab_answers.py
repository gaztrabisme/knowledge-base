#!/usr/bin/env python3
"""Sequential answer attempts, with gateway-only evidence and durable no-retry reservations.

The current sandbox relay conflicts with the frozen generation settings. The CLI
fails admission before network calls; the engine is exercised using fake adapters.
"""
import argparse
import copy
from pathlib import Path
import time
import sys
import urllib.error
import urllib.request

if __package__ in (None, ''):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from scripts.fp import ab_study as S
from scripts.fp.ab_study import C


class ProtocolViolation(ValueError):
    pass


class BudgetExhausted(Exception):
    pass


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def post(url, key_file, payload, timeout):
    key = Path(key_file).read_text().strip()
    C.require(key and '\n' not in key, 'invalid key file')
    request = urllib.request.Request(url, C.encoded(payload).encode(),
             {'Authorization': 'Bearer ' + key, 'Content-Type': 'application/json',
              'Accept': 'application/json, text/event-stream'})
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), NoRedirect())
    with opener.open(request, timeout=max(0.001, timeout)) as response:
        data = response.read(32 * 1024 * 1024 + 1)
        C.require(len(data) <= 32 * 1024 * 1024, 'oversized transport response')
        return C.V.decode(data.decode())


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
        return self.rpc('tools/list', {}, timeout)['tools']

    def call(self, name, arguments, timeout, selector=True):
        params = dict(name=name, arguments=arguments)
        if selector:
            params['_meta'] = dict(mind=dict(question_budget_id=self.budget_id if selector is True else selector))
        return self.rpc('tools/call', params, timeout)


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
                      output_tokens=sum(C.load(p)['payload'].get('usage', {}).get('completion_tokens', 0)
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
            request['max_tokens'] = 1024 - output_tokens
            S.write_once(directory / f'model/{turn:02}-request.json', dict(at=S.now(), payload=request))
            response = model(request, remaining)
            S.write_once(directory / f'model/{turn:02}-response.json', dict(at=S.now(), payload=response))
            used = response.get('usage', {}).get('completion_tokens')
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
    if status != 'complete':
        S.write_once(directory / 'failure.json', dict(at=S.now(), status=status, phase=phase,
                                                    turn=turn, tool_attempt=tools))
    S.write_once(terminal, result)
    return result


def run(config, questions, digest, output, model, gateway_factory, counter):
    S.runtime_check(config)
    with S.locked(output):
        S.write_once(Path(output) / 'schedule.json', S.schedule(questions))
        by_id = {q['qid']: q for q in questions}
        seen = set()
        for row in S.schedule(questions):
            gateway = gateway_factory(row)
            C.require(gateway.budget_id not in seen, 'budget reused across sessions')
            seen.add(gateway.budget_id)
            result = attempt(config, by_id[row['qid']], row['arm'], model, gateway, counter,
                             Path(output) / 'records' / row['record_id'], digest)
            C.require(not result['violation'], 'protocol violation invalidates run; no further study calls')
        marker = Path(output) / 'answers-complete.json'
        if not marker.exists():
            S.write_once(marker, dict(at=S.now(), manifest_sha256=digest))
        # The operator exports authority deliveries and admission proofs before sealing.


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
        request = payload(config, dict(wording='Synthetic capacity probe; no study question.'), arm)
        request['messages'].append(dict(role='assistant', content=None, tool_calls=[dict(id='synthetic',
                                    type='function', function=dict(name='mind_status', arguments='{}'))]))
        request['messages'].append(dict(role='tool', tool_call_id='synthetic', content='evidence ' * 6000))
        native = native_probe(request)
        C.require(native['input_sha256'] == C.sha(C.encoded(request)) and native['clipped'] is False and
                  native['input_tokens'] + 1024 <= native['context_limit'], 'native full-context probe failed')
        records.append(dict(arm=arm, first=first, second=second, native=native,
                            wrong_budget_rejected=True, adapter_bypass_rejected=True))
    return dict(synthetic_only=True, at=S.now(), probes=records,
                limitation='Does not establish host sandbox isolation or effective server generation settings')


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
    args = parser.parse_args()
    try:
        manifest, digest, config, _ = S.load_freeze(args.manifest, args.expected_sha256)
        S.receipt(args.receipt, digest, manifest)
        S.runtime_check(config)
        # Per the task's explicit stop-on-conflict rule: never bypass or weaken relay.
        raise ValueError('sandbox relay strips temperature, seed and output-token limits; live answer execution blocked')
    except (ValueError, OSError, KeyError, TypeError):
        parser.exit(1, 'AB8 live answers BLOCKED: sandbox relay strips temperature/seed/token limits. '
                    'Resolve the frozen-settings conflict before study calls; see AB8-run.md.\n')


if __name__ == '__main__':
    main()
