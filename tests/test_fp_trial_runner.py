"""Trial orchestration uses fake services only; never loads a model."""
import io
import json
from pathlib import Path
import sys
import time
from datetime import datetime, timedelta, timezone
from argparse import Namespace

from PIL import Image
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts/fp'))


@pytest.fixture
def fake_chat(monkeypatch):
    """In-memory OpenAI-compatible server; the sandbox disallows listening sockets."""
    requests = []
    replies = []
    def serve(request, timeout):
        assert request.full_url == 'http://fake.invalid/v1/chat/completions'
        assert timeout > 0
        requests.append(json.loads(request.data))
        reply = replies.pop(0) if replies else {'content': json.dumps({'text': 'Observed.', 'citations': []})}
        if callable(reply):
            reply = reply(requests[-1])
        return io.BytesIO(json.dumps({'choices': [{'message': {'role': 'assistant', **reply}}],
                                     'usage': {'prompt_tokens': 10, 'completion_tokens': 5}}).encode())
    monkeypatch.setattr('urllib.request.urlopen', serve)
    return 'http://fake.invalid/v1', requests, replies


class FakeTools:
    identity = {'mode': 'sqlite', 'sha256': 'a' * 64, 'collection': 'fp_gemma_images_p5f_fake'}
    text_snapshot = 'b' * 64

    def __init__(self, args=None):
        self.invocations = []
        self.identity = dict(type(self).identity, generation_sha256='g', fingerprint='f')
        if args is not None:
            from figure_trial_io import sha
            if hasattr(args, 'packet_dir'):
                self.identity['receipt_sha256'] = sha(args.packet_dir / 'gpu-receipt.json')

    def invoke(self, name, arguments, timeout):
        self.invocations.append((name, arguments))
        if name.endswith('search'):
            return {'results': [dict(source_id='book:test', source_revision='sha256:a',
                                     chunk_id='chunk', point_id='point',
                                     locator={'kind': 'pdf-page', 'page': 1})], 'figures': []}
        image = Image.new('RGB', (32, 24), 'white')
        buf = io.BytesIO()
        image.save(buf, format='PNG')
        from figure_trial_tools import image_content
        return {'source_id': arguments.get('source_id', 'book:test'),
                'locator': {'kind': 'pdf-page', 'page': 1}, 'figures': [],
                'image': image_content(buf.getvalue())}

    def close(self):
        pass


def test_runner_import_and_tools_are_arm_specific():
    from run_figure_trial import tool_schemas
    assert {t['function']['name'] for t in tool_schemas('control')} == {'text_search', 'page_read', 'figure_read'}
    assert {t['function']['name'] for t in tool_schemas('treatment')} == {'text_search', 'page_read', 'figure_read', 'figure_search'}


def test_fake_endpoint_no_generation_parameters_and_no_secret_in_log(fake_chat, tmp_path):
    from run_figure_trial import ChatEndpoint, answer_question
    url, requests, replies = fake_chat
    replies.extend([
        {'tool_calls': [{'id': 't1', 'type': 'function', 'function': {'name': 'text_search', 'arguments': '{"query":"network","limit":10}'}}]},
        {'tool_calls': [{'id': 't2', 'type': 'function', 'function': {'name': 'page_read', 'arguments': '{"source_id":"book:test","page":1}'}}]},
        {'content': json.dumps({'text': 'page_read confirms treatment detail.', 'citations': []})},
    ])
    result, status = answer_question('opaque', 'Question?', 'control', ChatEndpoint(url, 'fake', 'secret-value'),
                                    FakeTools(), tmp_path)
    assert status == 'complete'
    assert result['text'] == '[redacted] confirms [redacted] detail.'
    assert all(set(r) == {'model', 'messages', 'tools'} for r in requests)
    assert any(p.get('type') == 'image_url' and p['image_url']['url'].startswith('data:image/png;base64,')
               for m in requests[-1]['messages'] if isinstance(m.get('content'), list) for p in m['content'])
    calls = [json.loads(s) for s in (tmp_path / 'calls.jsonl').read_text().splitlines()]
    assert [c['sequence'] for c in calls] == [0, 1]
    assert all(c['elapsed_ms'] >= 0 for c in calls)
    assert 'secret-value' not in ''.join(p.read_text() for p in tmp_path.iterdir())


def test_control_rejects_figure_search_without_dispatch(fake_chat, tmp_path):
    from run_figure_trial import ChatEndpoint, answer_question
    url, requests, replies = fake_chat
    replies.append({'tool_calls': [{'id': 'bad', 'type': 'function', 'function': {'name': 'figure_search', 'arguments': '{"query":"x"}'}}]})
    tools = FakeTools()
    result, status = answer_question('a', 'Q', 'control', ChatEndpoint(url, 'fake'), tools, tmp_path)
    assert status == 'complete' and result['text'] == 'Observed.'
    assert tools.invocations == []
    refusal = requests[-1]['messages'][-1]
    assert refusal['role'] == 'tool' and refusal['tool_call_id'] == 'bad'
    assert json.loads(refusal['content']) == {'error': 'unknown or unavailable tool'}
    call = json.loads((tmp_path / 'calls.jsonl').read_text())
    assert call['status'] == 'error' and call['error'] == 'ValueError'


def test_probe_uses_one_image_request_and_checks_detail(fake_chat, monkeypatch):
    from run_figure_trial import ChatEndpoint, probe_vision
    url, requests, replies = fake_chat
    monkeypatch.setattr('run_figure_trial.secrets.choice', lambda values: values[0])
    replies.append({'content': 'A red circle.'})
    result = probe_vision(ChatEndpoint(url, 'fake'))
    assert result['accepts_images'] and result['describes_detail']
    assert len(requests) == 1
    replies.append({'content': 'I cannot see an image.'})
    assert not probe_vision(ChatEndpoint(url, 'fake'))['describes_detail']


def tool_call(name, arguments, ident='tool'):
    return {'tool_calls': [{'id': ident, 'type': 'function', 'function': {'name': name, 'arguments': json.dumps(arguments)}}]}


@pytest.mark.parametrize('arm', ['control', 'treatment'])
@pytest.mark.parametrize('content', [
    'Visible fact. [1]',
    'Visible fact.\n```json\n{"text":"Visible fact.","citations":[]}\n```',
    '{"text":"","citations":[]}',
    '{"text":"Visible fact.","citations":"[1]"}',
    '{"citations":[]}',
    '[]',
    '{"text":"Visible fact.","citations":[null]}',
    '{"text":"Visible fact.","citations":[],"extra":true}',
])
def test_invalid_final_reply_gets_one_schema_repair(fake_chat, tmp_path, arm, content):
    from run_figure_trial import ChatEndpoint, answer_question
    url, requests, replies = fake_chat
    citation = dict(figure_occurrence_id='figure:f', source_revision='sha256:a', source_id='book:test', page=1)
    repaired = dict(text='Visible fact.', citations=[citation])
    replies.extend([{'content': content}, {'content': json.dumps(repaired)}])
    tools = FakeTools()
    answer, status = answer_question('a', 'Q', arm, ChatEndpoint(url, 'fake'), tools, tmp_path)
    assert status == 'complete' and answer['text'] == repaired['text'] and answer['citations'] == [citation]
    assert len(requests) == 2 and tools.invocations == []
    repair = requests[1]
    assert set(repair) == {'model', 'messages', 'response_format'}
    assert repair['messages'][:-2] == requests[0]['messages']
    assert repair['messages'][-2] == {'role': 'assistant', 'content': content}
    assert repair['messages'][-1] == {'role': 'user', 'content': (
        'Restate your answer as only the required JSON object with text and citations. '
        'Add no new facts or citations beyond the evidence already shown.')}
    response_format = repair['response_format']
    assert set(response_format) == {'type', 'json_schema'} and response_format['type'] == 'json_schema'
    spec = response_format['json_schema']
    assert set(spec) == {'name', 'schema', 'strict'} and spec['name'] and spec['strict'] is True
    assert spec['schema'] == dict(type='object', additionalProperties=False, required=['text', 'citations'], properties={
        'text': {'type': 'string'},
        'citations': dict(type='array', items=dict(type='object', additionalProperties=False,
            required=['figure_occurrence_id', 'source_revision', 'source_id', 'page'], properties={
                'figure_occurrence_id': {'type': 'string'}, 'source_revision': {'type': 'string'},
                'source_id': {'type': 'string'}, 'page': {'type': 'integer'}}))})
    calls = [json.loads(line) for line in (tmp_path / 'model-calls.jsonl').read_text().splitlines()]
    assert [c['sequence'] for c in calls] == [0, 0, 1, 1]
    assert [c['status'] for c in calls] == ['started', 'ok', 'started', 'ok']
    assert calls[-1]['response']['choices'][0]['message']['content'] == json.dumps(repaired)


@pytest.mark.parametrize('arm', ['control', 'treatment'])
@pytest.mark.parametrize('second', [
    {'content': 'Still prose. [1]'},
    {'content': '{"text":"Still malformed.","citations":[{"figure_occurrence_id":"figure:f",'
                '"source_revision":"sha256:a","source_id":"book:test","page":true}]}'},
    tool_call('text_search', {'query': 'new evidence'}),
])
def test_invalid_repair_errors_without_third_call_or_tool_dispatch(fake_chat, tmp_path, arm, second):
    from run_figure_trial import ChatEndpoint, answer_question
    url, requests, replies = fake_chat
    replies.extend([{'content': 'Visible fact. [1]'}, second])
    tools = FakeTools()
    answer, status = answer_question('a', 'Q', arm, ChatEndpoint(url, 'fake'), tools, tmp_path)
    assert status == 'error' and len(requests) == 2 and tools.invocations == []
    assert answer['text'] == 'Insufficient evidence to answer.' and answer['citations'] == []


@pytest.mark.parametrize('arm', ['control', 'treatment'])
@pytest.mark.parametrize('prefix', ['', 'Working prose.\n'])
def test_valid_first_final_reply_needs_no_repair(fake_chat, tmp_path, arm, prefix):
    from run_figure_trial import ChatEndpoint, answer_question
    url, requests, replies = fake_chat
    replies.append({'content': prefix + '{"text":"Visible fact.","citations":[]}'})
    answer, status = answer_question('a', 'Q', arm, ChatEndpoint(url, 'fake'), FakeTools(), tmp_path)
    assert status == 'complete' and answer['text'] == 'Visible fact.'
    assert len(requests) == 1 and set(requests[0]) == {'model', 'messages', 'tools'}


@pytest.mark.parametrize('arm', ['control', 'treatment'])
@pytest.mark.parametrize('remaining', [0, 1])
def test_final_repair_shares_64_request_ceiling(fake_chat, tmp_path, arm, remaining):
    from run_figure_trial import ChatEndpoint, answer_question
    url, requests, replies = fake_chat
    replies.extend(tool_call('unknown_tool', {}) for _ in range(63 - remaining))
    replies.extend([{'content': 'Visible fact. [1]'}, {'content': '{"text":"Visible fact.","citations":[]}'}])
    answer, status = answer_question('a', 'Q', arm, ChatEndpoint(url, 'fake'), FakeTools(), tmp_path)
    assert len(requests) == 64
    assert status == ('complete' if remaining else 'model_call_budget_exhausted')
    assert sum('response_format' in request for request in requests) == remaining


@pytest.mark.parametrize('arm', ['control', 'treatment'])
def test_final_repair_does_not_reset_question_clock(fake_chat, tmp_path, monkeypatch, arm):
    from run_figure_trial import ChatEndpoint, answer_question
    import urllib.request
    url, requests, replies = fake_chat
    timeouts = []
    serve = urllib.request.urlopen
    def capture_timeout(request, timeout):
        timeouts.append(timeout)
        return serve(request, timeout)
    monkeypatch.setattr(urllib.request, 'urlopen', capture_timeout)
    def first(_):
        time.sleep(.04)
        return {'content': 'Visible fact. [1]'}
    def slow_repair(_):
        time.sleep(1)
        return {'content': '{"text":"Visible fact.","citations":[]}'}
    replies.extend([first, slow_repair])
    answer, status = answer_question('a', 'Q', arm, ChatEndpoint(url, 'fake'), FakeTools(), tmp_path, seconds=.16)
    assert status == 'timeout' and len(requests) == 2
    assert timeouts[0] - timeouts[1] >= .03
    elapsed = (datetime.fromisoformat(answer['ended_at']) - datetime.fromisoformat(answer['started_at'])).total_seconds()
    assert .12 <= elapsed < .23
    calls = [json.loads(line) for line in (tmp_path / 'model-calls.jsonl').read_text().splitlines()]
    assert calls[-1]['sequence'] == 1 and calls[-1]['status'] == 'timeout'


@pytest.mark.parametrize('arm,name,maximum', [
    (arm, name, maximum) for arm in ('control', 'treatment')
    for name, maximum in [('text_search', 10), ('figure_search', 10), ('page_read', 10), ('figure_read', 12)]
    if arm == 'treatment' or name != 'figure_search'
])
def test_cumulative_budgets_stop_without_silent_retry(fake_chat, tmp_path, arm, name, maximum):
    from run_figure_trial import ChatEndpoint, answer_question
    url, requests, replies = fake_chat
    class ExposedTools(FakeTools):
        def invoke(self, tool, arguments, timeout):
            result = super().invoke(tool, arguments, timeout)
            if tool.endswith('search'):
                result['results'][0].update(figure_occurrence_id='figure:f', source_revision='sha256:a')
                result['figures'] = [dict(figure_occurrence_id='figure:f', source_revision='sha256:a')]
            return result
    tools = ExposedTools()
    if not name.endswith('search'):
        replies.append(tool_call('text_search', {'query': 'x', 'limit': 1}))
    args = {'query': 'x', 'limit': 1} if name.endswith('search') else (
        {'source_id': 'book:test', 'page': 1} if name == 'page_read' else {'figure_occurrence_id': 'figure:f', 'source_revision': 'sha256:a'})
    replies.extend(tool_call(name, args, str(i)) for i in range(maximum + 1))
    citation = dict(figure_occurrence_id='figure:f', source_revision='sha256:a', source_id='book:test', page=1)
    replies.append({'content': json.dumps({'text': 'Supported detail.', 'citations': [citation]})})
    answer, status = answer_question('a', 'Q', arm, ChatEndpoint(url, 'fake'), tools, tmp_path)
    assert status == 'complete'
    assert sum(n == name for n, _ in tools.invocations) == maximum
    calls = [json.loads(s) for s in (tmp_path / 'calls.jsonl').read_text().splitlines()]
    assert calls[-1]['status'] == 'budget_exhausted'
    assert calls[-1]['error'] == 'BudgetExhausted'
    assert not calls[-1].get('results') and 'image' not in calls[-1]
    assert [c['sequence'] for c in calls] == list(range(len(calls)))
    assert answer['citations'] == [citation]
    refusal = requests[-1]['messages'][-1]
    assert refusal['role'] == 'tool' and refusal['tool_call_id'] == str(maximum)
    assert json.loads(refusal['content']) == {'error': 'tool budget exhausted; use available evidence or another permitted tool'}
    assert json.loads((tmp_path / 'answer-status.jsonl').read_text())['counts'][name] == maximum


@pytest.mark.parametrize('arm', ['control', 'treatment'])
def test_default_text_search_spends_budget_then_refuses_and_keeps_citations(fake_chat, tmp_path, arm):
    from run_figure_trial import ChatEndpoint, answer_question
    url, requests, replies = fake_chat
    class TenHits(FakeTools):
        def invoke(self, name, arguments, timeout):
            result = super().invoke(name, arguments, timeout)
            result['results'] *= arguments['limit']
            result['figures'] = [dict(figure_occurrence_id='figure:f', source_revision='sha256:a',
                                      source_id='book:test', locator={'kind': 'pdf-page', 'page': 1})]
            return result
    tools = TenHits()
    citation = dict(figure_occurrence_id='figure:f', source_revision='sha256:a', source_id='book:test', page=1)
    replies.extend([tool_call('text_search', {'query': 'x'}, 'first'),
                    tool_call('text_search', {'query': 'another query'}, 'refused'),
                    {'content': json.dumps({'text': 'Supported detail.', 'citations': [citation]})}])
    answer, status = answer_question('a', 'Q', arm, ChatEndpoint(url, 'fake'), tools, tmp_path)
    assert status == 'complete' and answer['text'] == 'Supported detail.' and answer['citations'] == [citation]
    assert tools.invocations == [('text_search', {'query': 'x', 'limit': 10})]
    tool_replies = [m for m in requests[-1]['messages'] if m['role'] == 'tool']
    assert len(json.loads(tool_replies[0]['content'])['results']) == 10
    assert set(json.loads(tool_replies[1]['content'])) == {'error'}
    assert len(requests) == 3


@pytest.mark.parametrize('arm', ['control', 'treatment'])
def test_search_is_clamped_to_remaining_hits_before_refusal(fake_chat, tmp_path, arm):
    from run_figure_trial import ChatEndpoint, answer_question
    url, requests, replies = fake_chat
    class ManyHits(FakeTools):
        def invoke(self, name, arguments, timeout):
            result = super().invoke(name, arguments, timeout)
            result['results'] *= arguments['limit']
            return result
    tools = ManyHits()
    replies.extend([tool_call('text_search', {'query': 'x', 'limit': limit}) for limit in (6, 9, 1)])
    assert answer_question('a', 'Q', arm, ChatEndpoint(url, 'fake'), tools, tmp_path)[1] == 'complete'
    assert [args['limit'] for _, args in tools.invocations] == [6, 4]
    tool_replies = [json.loads(m['content']) for m in requests[-1]['messages'] if m['role'] == 'tool']
    assert [len(r['results']) for r in tool_replies[:2]] == [6, 4]
    assert set(tool_replies[2]) == {'error'}


@pytest.mark.parametrize('arm', ['control', 'treatment'])
@pytest.mark.parametrize('name,arguments,reason', [
    ('page_read', {'source_id': 'book:test', 'page': 1}, 'page not exposed by permitted hits'),
    ('figure_read', {'figure_occurrence_id': 'figure:f', 'source_revision': 'sha256:a'}, 'figure not exposed by permitted hits/pages'),
    ('unknown_tool', {}, 'unknown or unavailable tool'),
    ('text_search', [], 'tool arguments differ from schema'),
    ('text_search', {}, 'tool arguments differ from schema'),
    ('text_search', {'query': 'x', 'extra': 'no'}, 'tool arguments differ from schema'),
    ('text_search', {'query': 1}, 'tool arguments differ from schema'),
    ('text_search', {'query': '  '}, 'query must be nonempty'),
    ('text_search', {'query': 'x', 'limit': 11}, 'search limit must be an integer 1..10'),
    ('text_search', {'query': 'x', 'limit': 0}, 'search limit must be an integer 1..10'),
    ('text_search', {'query': 'x', 'limit': True}, 'search limit must be an integer 1..10'),
    ('page_read', {'source_id': 'book:test', 'page': []}, 'tool arguments differ from schema'),
    ('page_read', {'source_id': 'book:test', 'page': True}, 'tool arguments differ from schema'),
    ('page_read', {'source_id': 'book:test', 'page': 0}, 'tool arguments differ from schema'),
    ('figure_read', {'figure_occurrence_id': {}, 'source_revision': 'sha256:a'}, 'tool arguments differ from schema'),
])
def test_correctable_refusals_reach_model_without_dispatch(fake_chat, tmp_path, arm, name, arguments, reason):
    from run_figure_trial import ChatEndpoint, answer_question
    url, requests, replies = fake_chat
    replies.append(tool_call(name, arguments, 'refused'))
    tools = FakeTools()
    answer, status = answer_question('a', 'Q', arm, ChatEndpoint(url, 'fake'), tools, tmp_path)
    assert status == 'complete' and answer['text'] == 'Observed.' and tools.invocations == []
    refusal = requests[-1]['messages'][-1]
    assert refusal['role'] == 'tool' and refusal['tool_call_id'] == 'refused'
    assert json.loads(refusal['content']) == {'error': reason}
    call = json.loads((tmp_path / 'calls.jsonl').read_text())
    assert call['status'] == 'error' and call['error'] == 'ValueError'
    assert not call.get('results') and 'image' not in call
    assert all(count == 0 for count in json.loads((tmp_path / 'answer-status.jsonl').read_text())['counts'].values())


def test_bad_json_arguments_reach_model_and_can_be_corrected_in_batch(fake_chat, tmp_path):
    from run_figure_trial import ChatEndpoint, answer_question
    url, requests, replies = fake_chat
    invalid = tool_call('text_search', {})['tool_calls'][0]
    invalid['function']['arguments'] = '{bad json'
    replies.append({'tool_calls': [invalid, tool_call('text_search', {'query': 'x'}, 'good')['tool_calls'][0]]})
    tools = FakeTools()
    assert answer_question('a', 'Q', 'control', ChatEndpoint(url, 'fake'), tools, tmp_path)[1] == 'complete'
    tool_replies = [m for m in requests[-1]['messages'] if m['role'] == 'tool']
    assert [m['tool_call_id'] for m in tool_replies] == ['tool', 'good']
    assert json.loads(tool_replies[0]['content']) == {'error': 'tool arguments differ from schema'}
    assert len(tools.invocations) == 1


def test_repeated_refusals_end_at_unchanged_model_request_ceiling(fake_chat, tmp_path):
    from run_figure_trial import ChatEndpoint, answer_question
    url, requests, replies = fake_chat
    replies.extend(tool_call('unknown_tool', {}) for _ in range(65))
    tools = FakeTools()
    assert answer_question('a', 'Q', 'control', ChatEndpoint(url, 'fake'), tools, tmp_path)[1] == 'model_call_budget_exhausted'
    assert len(requests) == 64 and tools.invocations == []
    assert len((tmp_path / 'calls.jsonl').read_text().splitlines()) == 64


@pytest.mark.parametrize('where', ['endpoint', 'backend', 'backend_value', 'backend_over_limit', 'final'])
def test_infrastructure_and_final_parse_failures_still_end_question(fake_chat, tmp_path, where):
    from urllib.error import HTTPError
    from run_figure_trial import ChatEndpoint, answer_question
    url, requests, replies = fake_chat
    tools = FakeTools()
    def broken(*_):
        raise HTTPError(url, 503, 'unavailable', {}, None)
    if where == 'endpoint':
        replies.append(broken)
    elif where.startswith('backend'):
        replies.append(tool_call('text_search', {'query': 'x'}))
        tools.invoke = broken
        if where == 'backend_value':
            def corrupt(*_):
                raise ValueError('preserved original hash differs')
            tools.invoke = corrupt
        elif where == 'backend_over_limit':
            tools.invoke = lambda *_: {'results': [{}] * 11}
    else:
        replies.extend([{'content': 'not JSON'}, {'content': 'still not JSON'}])
    assert answer_question('a', 'Q', 'control', ChatEndpoint(url, 'fake'), tools, tmp_path)[1] == 'error'
    assert len(requests) == (2 if where == 'final' else 1)


@pytest.mark.parametrize('where', ['endpoint', 'tool'])
def test_question_deadline_includes_endpoint_and_tool_decoding(fake_chat, tmp_path, where):
    from run_figure_trial import ChatEndpoint, answer_question
    url, requests, replies = fake_chat
    tools = FakeTools()
    if where == 'endpoint':
        def slow(_):
            time.sleep(1)
        replies.append(slow)
    else:
        replies.append(tool_call('text_search', {'query': 'x'}))
        def slow(*_):
            time.sleep(1)
        tools.invoke = slow
    answer, status = answer_question('a', 'Q', 'control', ChatEndpoint(url, 'fake'), tools, tmp_path, seconds=.08)
    assert status == 'timeout'
    assert len(requests) == 1
    assert (datetime.fromisoformat(answer['ended_at']) - datetime.fromisoformat(answer['started_at'])).total_seconds() < .15
    if where == 'tool':
        assert json.loads((tmp_path / 'calls.jsonl').read_text())['status'] == 'timeout'


@pytest.mark.parametrize('arm', ['control', 'treatment'])
def test_refusal_does_not_reset_question_clock(fake_chat, tmp_path, arm):
    from run_figure_trial import ChatEndpoint, answer_question
    url, requests, replies = fake_chat
    def slow(_):
        time.sleep(1)
    replies.extend([tool_call('page_read', {'source_id': 'book:test', 'page': 1}), slow])
    answer, status = answer_question('a', 'Q', arm, ChatEndpoint(url, 'fake'), FakeTools(), tmp_path, seconds=.08)
    assert status == 'timeout' and len(requests) == 2
    assert (datetime.fromisoformat(answer['ended_at']) - datetime.fromisoformat(answer['started_at'])).total_seconds() < .15


def test_unexposed_page_can_be_corrected_after_search(fake_chat, tmp_path):
    from run_figure_trial import ChatEndpoint, answer_question
    url, _, replies = fake_chat
    replies.extend([tool_call('page_read', {'source_id': 'book:test', 'page': 1}),
                    tool_call('text_search', {'query': 'x'}),
                    tool_call('page_read', {'source_id': 'book:test', 'page': 1})])
    tools = FakeTools()
    assert answer_question('a', 'Q', 'control', ChatEndpoint(url, 'fake'), tools, tmp_path)[1] == 'complete'
    assert [name for name, _ in tools.invocations] == ['text_search', 'page_read']


@pytest.fixture
def frozen_packet(tmp_path):
    """Real freeze/approval checks against three tiny original PDFs, 24 labels."""
    import pymupdf
    from trial_packet import freeze, sha
    from figure_trial_io import write
    home = tmp_path / 'packet'
    home.mkdir()
    protocol = Path(__file__).resolve().parents[1] / 'research/FP/units/P5F-trial.md'
    (home.parent / 'P5F-trial.md').write_bytes(protocol.read_bytes())
    originals, questions, reviews = [], [], []
    for book in range(3):
        path = tmp_path / f'book-{book}.pdf'
        with pymupdf.open() as doc:
            doc.new_page(width=100, height=100).insert_text((10, 20), 'Visible fact')
            doc.save(path)
        sid, digest = f'book:{book}', sha(path)
        originals.append(dict(source_id=sid, source_revision='sha256:' + digest, sha256=digest, path=str(path)))
        for number in range(8):
            qid = f'{book}-{number}'
            questions.append(dict(id=qid, source_id=sid, source_revision='sha256:' + digest, original_sha256=digest,
                question=f'What is shown in item {qid}?', answer_pages=[1],
                figures=[dict(page=1, printed_label='Figure 1', rectangle=[1, 1, 90, 90])],
                required_visual_facts=['Visible fact'], gold_answer='Visible fact',
                supporting_spans=[dict(page=1, text='Visible fact')], visually_dependent_reason='Inspect the figure'))
            reviews.append(dict(id=qid, verdict='agree', reason='Checked original', pages_inspected=[1]))
    write(home / 'originals.json', originals)
    write(home / 'questions-labels.json', dict(model='claude-fable-5-1', questions=questions))
    write(home / 'astra-label-review.json', dict(model='gpt-6-astra', reconciliation_rounds=1, reviews=reviews))
    for name in ('fable-author.txt', 'author-prompt.txt', 'astra-label-prompt.txt', 'astra-label-raw.txt'):
        (home / name).write_text('Synthetic test fixture, no model call.\n')
    digest = freeze(home)
    write(home / 'approval.json', dict(approved_by='Gary', decision='APPROVED', packet_sha256=digest,
          approved_at=(datetime.now(timezone.utc) - timedelta(days=1)).isoformat(), provenance='Synthetic test owner approval'))
    current = datetime.now(timezone.utc)
    write(home / 'gpu-window.json', dict(id='fake-window', host='bppc', booked_with='Bob', coordinator_approved=True,
          starts_at=(current - timedelta(hours=1)).isoformat(), ends_at=(current + timedelta(hours=1)).isoformat(),
          provenance='Synthetic booked test window'))
    from knowledge_base.embedder import GEMMA2_CHECKPOINT
    write(home / 'gpu-receipt.json', dict(mode='gpu', state='complete', gpu_window='fake-window',
          model='google/embeddinggemma-2', checkpoint=GEMMA2_CHECKPOINT, dim=768, vision=True,
          collection='fp_gemma_images_p5f_fake', occurrences=1, generation_sha256='g', state_sha256='a' * 64, fingerprint='f'))
    return home


def run_args(packet, url):
    import run_figure_trial as runner
    return runner.parser().parse_args(['--endpoint', url, '--model', 'fake', '--packet-dir', str(packet),
        '--output-dir', str(packet.parent / 'answers'), '--figure-state', str(packet.parent / 'state.sqlite')])


def rehearsal_args(packet, url):
    args = run_args(packet, url)
    args.output_dir = None
    args.arm = 'control'
    args.rehearsal_question = 'Describe a figure about an unrelated practice topic.'
    args.rehearsal_dir = packet.parent / 'rehearsal'
    return args


@pytest.mark.parametrize('arm', ['control', 'treatment'])
def test_rehearsal_runs_one_question_in_named_arm_without_trial_output(fake_chat, frozen_packet, capsys, arm):
    import run_figure_trial as runner
    url, requests, replies = fake_chat
    args = rehearsal_args(frozen_packet, url)
    args.arm = arm
    trial_output = frozen_packet.parent / 'trial-unspent'
    trial_output.mkdir()
    (trial_output / 'sentinel').write_text('untouched')
    replies.append(tool_call('text_search', {'query': 'practice'}))
    result = runner.run_rehearsal(args, tools_factory=FakeTools)
    assert result['status'] == 'complete' and result['text'] == 'Observed.'
    assert result['tool_counts'] == dict(text_search=1, figure_search=0, page_read=0, figure_read=0)
    assert json.loads(capsys.readouterr().out) == result
    assert len(requests) == 2 and requests[0]['messages'][1]['content'] == args.rehearsal_question
    assert {s['function']['name'] for s in requests[0]['tools']} == {
        s['function']['name'] for s in runner.tool_schemas(arm)}
    assert json.loads((args.rehearsal_dir / 'rehearsal-result.json').read_text()) == result
    assert not any((args.rehearsal_dir / name).exists() for name in
                   ('trial-run.json', 'blind-key.json', 'anonymous-answers.json', 'answer-attempts.jsonl'))
    assert (trial_output / 'sentinel').read_text() == 'untouched'
    assert list(trial_output.iterdir()) == [trial_output / 'sentinel']
    assert args.output_dir is None  # Worker output is redirected on a copy.


@pytest.mark.parametrize('variant', ['exact', 'spacing_case', 'unicode', 'wrapped'])
def test_rehearsal_refuses_trial_question_text_before_setup(fake_chat, frozen_packet, variant):
    import run_figure_trial as runner
    from figure_trial_io import load
    args = rehearsal_args(frozen_packet, fake_chat[0])
    question = load(frozen_packet / 'questions-labels.json')['questions'][0]['question']
    if variant == 'spacing_case':
        question = '  ' + ' \n '.join(question.upper().split()) + '  '
    elif variant == 'unicode':
        question = ''.join(chr(ord(c) + 0xFEE0) if '!' <= c <= '~' else c for c in question)
    elif variant == 'wrapped':
        question = 'Please answer this: ' + question
    args.rehearsal_question = question
    with pytest.raises(ValueError, match='trial question'):
        runner.run_rehearsal(args, tools_factory=FakeTools)
    assert not args.rehearsal_dir.exists() and fake_chat[1] == []


@pytest.mark.parametrize('where', ['named', 'nested', 'marked', 'blind_key_only', 'symlink', 'nonempty'])
def test_rehearsal_refuses_trial_or_nonempty_directory(fake_chat, frozen_packet, where):
    import run_figure_trial as runner
    args = rehearsal_args(frozen_packet, fake_chat[0])
    base = frozen_packet.parent
    if where in ('named', 'nested'):
        args.rehearsal_dir = base / 'trial-future'
        if where == 'nested':
            args.rehearsal_dir /= 'scratch'
    elif where in ('marked', 'blind_key_only'):
        prior = base / 'answers'
        prior.mkdir()
        marker = 'trial-run.json' if where == 'marked' else 'blind-key.json'
        (prior / marker).write_text('{}')
        args.rehearsal_dir = prior / 'scratch'
    elif where == 'symlink':
        prior = base / 'trial-future'
        prior.mkdir()
        link = base / 'alias'
        link.symlink_to(prior, target_is_directory=True)
        args.rehearsal_dir = link / 'scratch'
    else:
        args.rehearsal_dir.mkdir()
        (args.rehearsal_dir / 'existing').write_text('keep')
    with pytest.raises(ValueError, match='trial directory|empty'):
        runner.run_rehearsal(args, tools_factory=FakeTools)
    assert fake_chat[1] == []


@pytest.mark.parametrize('change', ['missing_dir', 'missing_question', 'both_arms', 'output_dir', 'missing_index', 'blank'])
def test_rehearsal_requires_explicit_safe_arguments(fake_chat, frozen_packet, change):
    import run_figure_trial as runner
    args = rehearsal_args(frozen_packet, fake_chat[0])
    if change == 'missing_dir':
        args.rehearsal_dir = None
    elif change == 'missing_question':
        args.rehearsal_question = None
    elif change == 'both_arms':
        args.arm = 'both'
    elif change == 'output_dir':
        args.output_dir = frozen_packet.parent / 'trial-future'
    elif change == 'missing_index':
        args.figure_state = None
    else:
        args.rehearsal_question = ' \n '
    with pytest.raises(ValueError):
        runner.run_rehearsal(args, tools_factory=FakeTools)
    assert fake_chat[1] == []


def test_rehearsal_flag_is_exclusive_with_probe():
    from run_figure_trial import parser
    args = parser().parse_args(['--endpoint', 'http://fake.invalid', '--model', 'fake',
                                 '--rehearsal-question', 'Practice?', '--rehearsal-dir', '/tmp/practice', '--arm', 'control'])
    assert args.rehearsal_question == 'Practice?' and args.rehearsal_dir == Path('/tmp/practice')
    with pytest.raises(SystemExit):
        parser().parse_args(['--endpoint', 'http://fake.invalid', '--model', 'fake',
                             '--probe-vision', '--rehearsal-question', 'Practice?'])


class FinalAnswerClient:
    def __init__(self, *_):
        pass
    def chat(self, *_args, **_kwargs):
        return {'choices': [{'message': {'role': 'assistant', 'content': '{"text":"Practice detail.","citations":[]}'}}]}
    def safe(self, value):
        return value


def test_rehearsal_production_path_uses_spawned_watchdog_worker(frozen_packet, monkeypatch, capsys):
    import run_figure_trial as runner
    original = runner.TrialWorker
    workers = []
    class RehearsalWorker(original):
        def __init__(self, args):
            workers.append(self)
            super().__init__(args, FakeTools, FinalAnswerClient)
    monkeypatch.setattr(runner, 'TrialWorker', RehearsalWorker)
    args = rehearsal_args(frozen_packet, 'http://fake.invalid')
    result = runner.run_rehearsal(args)
    assert result['status'] == 'complete' and result['text'] == 'Practice detail.'
    assert len(workers) == 1 and not workers[0].process.is_alive()
    assert workers[0].args.output_dir == args.rehearsal_dir.resolve()
    assert not (frozen_packet.parent / 'answers').exists()
    assert json.loads(capsys.readouterr().out) == result


def test_both_arm_runs_match_and_refuse_changed_config_or_repeat(fake_chat, frozen_packet):
    import run_figure_trial as runner
    url, requests, _ = fake_chat
    args = run_args(frozen_packet, url)
    from figure_trial_io import load, write
    window = load(frozen_packet / 'gpu-window.json')
    window['id'] = 'fresh-trial-window'
    args.window_record = frozen_packet.parent / 'fresh-window.json'
    write(args.window_record, window)
    args.arm = 'control'
    runner.run(args, tools_factory=FakeTools)
    assert len(requests) == 24
    args.arm = 'treatment'
    args.model = 'changed'
    with pytest.raises(ValueError, match='configuration'):
        runner.run(args, tools_factory=FakeTools)
    args.model = 'fake'
    record = runner.run(args, tools_factory=FakeTools)
    assert len(requests) == 48
    answers = json.loads((args.output_dir / 'anonymous-answers.json').read_text())
    key = json.loads((args.output_dir / 'blind-key.json').read_text())
    assert len(answers) == len(key) == 48
    assert all(set(a) == {'answer_id', 'text', 'started_at', 'ended_at', 'citations'} for a in answers)
    assert [r['messages'][:2] for r in requests[:24]] == [r['messages'][:2] for r in requests[24:]]
    assert len({a['answer_id'] for a in answers}) == 48
    assert record['randomization_seed'] == args.seed
    assert record['embedding_gpu_window'] == 'fake-window' and record['trial_gpu_window'] == 'fresh-trial-window'
    assert record['state'] == 'awaiting_blind_reviews'
    with pytest.raises(ValueError, match='already attempted'):
        runner.run(args, tools_factory=FakeTools)


@pytest.fixture
def fake_reviewer_cli(tmp_path):
    path = tmp_path / 'fake-reviewer'
    path.write_text('#!' + sys.executable + '\n' + '''import json, sys
raw = sys.stdin.read()
p = json.loads(raw.rsplit('\\n', 1)[-1])
assert 'blind-key' not in raw and 'question_id' not in raw
assert 'started_at' not in raw and 'text_search' not in raw and 'figure_search' not in raw
assert 'control' not in raw and 'treatment' not in raw
assert not __import__('pathlib').Path('blind-key.json').exists()
score = int(p['answer']['text'] == 'Visible fact' and p['all_required_figures_cited'])
result = json.dumps(dict(answer_id=p['answer']['answer_id'], score=score, reason='Checked required facts and citations'))
usage = dict(input_tokens=100, output_tokens=20)
if 'exec' in sys.argv:
    assert '-s' in sys.argv and 'read-only' in sys.argv
    print(json.dumps(dict(type='item.completed', item=dict(type='agent_message', text=result))))
    print(json.dumps(dict(type='turn.completed', usage=usage)))
else:
    assert sys.argv[sys.argv.index('--tools') + 1] == ''
    print(json.dumps(dict(result=result, usage=usage)))
''')
    path.chmod(0o700)
    return path


class EmptyReader:
    manifest = {'sha256': 'g'}
    def __init__(self, *_args, **_kwargs):
        pass
    def close(self):
        pass
    def __exit__(self, *_):
        pass
    def on_page(self, *_args):
        return []


@pytest.mark.parametrize('index_mode', ['qdrant', 'sqlite'])
def test_fake_48_answers_and_192_blind_cli_calls_are_accepted_by_scorer(fake_chat, frozen_packet, fake_reviewer_cli, monkeypatch, index_mode):
    import run_figure_trial as runner
    import score_trial_reviewers as reviewers
    import score_figure_trial as scorer
    from figure_trial_io import load, sha, write, update_hashes
    url, requests, replies = fake_chat
    args = run_args(frozen_packet, url)
    import hashlib
    import sqlite3
    import uuid
    import numpy as np
    blob_hashes = [hashlib.sha256(str(book).encode()).hexdigest() for book in range(3)]
    with sqlite3.connect(args.figure_state) as db:
        db.executescript('CREATE TABLE meta(key,value); CREATE TABLE vectors(scope,sha256,vector);')
        db.execute('INSERT INTO meta VALUES (?,?)', ('fingerprint', 'f'))
        for digest in blob_hashes:
            db.execute('INSERT INTO vectors VALUES (?,?,?)', ('owner-private', digest, np.eye(1, 768, dtype='<f4')[0].tobytes()))
    receipt = load(frozen_packet / 'gpu-receipt.json')
    receipt.update(state_sha256=sha(args.figure_state), occurrences=3)
    write(frozen_packet / 'gpu-receipt.json', receipt)
    originals = load(frozen_packet / 'originals.json')
    def figure(book):
        return dict(figure_occurrence_id='figure:' + str(book), source_id='book:' + str(book),
                    source_revision='sha256:' + originals[book]['sha256'],
                    blob_sha256=blob_hashes[book],
                    locator={'kind': 'pdf-page', 'page': 1, 'rectangle': [1, 1, 90, 90]})
    class PairedTools(FakeTools):
        def __init__(self, args):
            super().__init__(args)
            self.identity.update(mode=index_mode, sha256=receipt['state_sha256'],
                                 path=str(args.figure_state.resolve()), url='http://fake-figures.invalid')
        def invoke(self, name, arguments, timeout):
            if name in ('text_search', 'figure_search'):
                book = int(arguments['query'].split('-')[0])
                hit = dict(figure(book), chunk_id='chunk:' + str(book), point_id='point:' + str(book), content='Visible fact')
                return {'results': [hit] * arguments['limit'], 'figures': [figure(book)]}
            return super().invoke(name, arguments, timeout)
    class FigureReader(EmptyReader):
        def read(self, fid, revision, *_):
            result = figure(int(fid.split(':')[1]))
            if result['source_revision'] != revision:
                raise ValueError('revision differs')
            return result
        def on_page(self, sid, *_):
            return [figure(int(sid.split(':')[1]))]
    class EvidenceReader(EmptyReader):
        def read(self, chunk_id):
            import hashlib
            book = int(chunk_id.split(':')[1])
            return dict(source_id='book:' + str(book), locator={'kind': 'pdf-page', 'page': 1, 'rectangle': [1, 1, 90, 90]},
                        source_revision=figure(book)['source_revision'], content_sha256=hashlib.sha256(b'Visible fact').hexdigest())
    for arm in ('control', 'treatment'):
        for q in load(frozen_packet / 'questions-labels.json')['questions']:
            book = int(q['source_id'].split(':')[1])
            f = figure(book)
            citation = {k: f[k] for k in ('figure_occurrence_id', 'source_id', 'source_revision')}
            citation['page'] = 1
            replies.extend([tool_call('text_search', {'query': q['id']}),
                            tool_call('text_search', {'query': q['id']}),
                            tool_call('page_read', {'source_id': 'book:unexposed', 'page': 99}),
                            tool_call('unknown_tool', {})])
            if arm == 'control':
                replies.append(tool_call('figure_search', {'query': q['id']}))
            if arm == 'treatment':
                replies.append(tool_call('figure_search', {'query': q['id'], 'limit': 1}))
            replies.extend([tool_call('figure_read', {'figure_occurrence_id': f['figure_occurrence_id'], 'source_revision': f['source_revision']}),
                            {'content': 'Visible fact. [1]' if arm == 'treatment' else 'Insufficient evidence.'},
                            {'content': json.dumps({'text': 'Visible fact' if arm == 'treatment' else 'Insufficient evidence.',
                                                    'citations': [citation] if arm == 'treatment' else []})}])
    runner.run(args, tools_factory=PairedTools)
    repairs = [request for request in requests if 'response_format' in request]
    assert len(repairs) == 48 and all('tools' not in request for request in repairs)
    assert all(any(message['role'] == 'tool' for message in request['messages']) for request in repairs)
    model_calls = [json.loads(line) for line in (args.output_dir / 'model-calls.jsonl').read_text().splitlines()]
    for aid in {call['answer_id'] for call in model_calls}:
        trace = [call for call in model_calls if call['answer_id'] == aid]
        assert [call['sequence'] for call in trace] == [n for n in range(8) for _ in range(2)]
        assert [call['status'] for call in trace] == ['started', 'ok'] * 8
    statuses = [json.loads(line) for line in (args.output_dir / 'answer-status.jsonl').read_text().splitlines()]
    assert len(statuses) == 48 and all(row['status'] == 'complete' and row['counts']['text_search'] == 10 for row in statuses)
    calls = [json.loads(line) for line in (args.output_dir / 'calls.jsonl').read_text().splitlines()]
    assert sum(call['status'] == 'budget_exhausted' for call in calls) == 48
    review_args = reviewers.parser().parse_args(['--trial-dir', str(args.output_dir), '--packet-dir', str(frozen_packet),
        '--fable-cli', str(fake_reviewer_cli), '--astra-cli', str(fake_reviewer_cli)])
    audit = reviewers.run(review_args, reader_factory=FigureReader)
    assert audit['state'] == 'complete' and audit['calls'] == 192 and audit['tokens'] == 192 * 120
    finished = [json.loads(line) for line in (args.output_dir / 'review-calls.jsonl').read_text().splitlines() if json.loads(line)['status'] == 'ok']
    assert [c['round'] for c in finished] == [0] * 96 + [1] * 96
    assert all('reconciliation' in json.loads(c['prompt'].rsplit('\n', 1)[-1]) for c in finished[96:])
    record = load(args.output_dir / 'trial-run.json')
    from figure_trial_io import ARTIFACTS
    assert set(record['files']) == set(ARTIFACTS)
    assert all(sha(args.output_dir / name) == digest for name, digest in record['files'].items())
    assert 'model-calls.jsonl' in record['audit_files'] and 'review-run.json' in record['audit_files']
    assert all(sha(args.output_dir / name) == digest for name, digest in record['audit_files'].items())
    for kind, model in reviewers.MODELS.items():
        score = load(args.output_dir / (kind + '-scores.json'))
        assert score['model'] == model and score['blind'] and len(score['scores']) == 48
        assert all(set(s) == {'answer_id', 'initial_score', 'final_score', 'reason'} for s in score['scores'])
    # Exercise the actual score/check_representation trial entry point. Only the
    # absent live collections/readers are faked, not artifact or timing checks.
    monkeypatch.setattr(scorer, 'FigureReader', FigureReader)
    monkeypatch.setattr('knowledge_base.evidence.EvidenceReader', EvidenceReader)
    monkeypatch.setattr(scorer, 'load', lambda p: ({'verdict': 'PASS', 'snapshot': {'sha256': FakeTools.text_snapshot}}
        if Path(p).name == 'gate-v11.json' else load(p)))
    def qdrant(url, body=None):
        if url.endswith('/points'):
            if 'fp_gemma_images_p5f_' in url:
                book = next(book for book in range(3) if str(uuid.uuid5(uuid.NAMESPACE_URL, 'figure:' + str(book))) == body['ids'][0])
                return {'result': [dict(payload=dict(fingerprint='f', record=dict(figure_id='figure:' + str(book))))]}
            return {'result': [dict(payload=dict(child_id='chunk:' + body['ids'][0].split(':')[1], child_text='Visible fact'))]}
        return {'result': {'points_count': 3, 'config': {'params': {'vectors': {'size': 768}}}}}
    monkeypatch.setattr(scorer, 'request_json', qdrant)
    result = scorer.check_trial(args.output_dir, frozen_packet)
    assert result['correct'] == {'control': 0, 'treatment': 24} and result['wins'] == 24
    assert result['invalid_locators'] == 0 and result['figure_search_exact_figure_hits_at_10'] == 24
    # Refused tools are harmless only while unsuccessful and evidence-free.
    key = load(args.output_dir / 'blind-key.json')
    for tool, change, message in [
        ('unknown_tool', {'status': 'ok'}, 'unregistered trial tool'),
        ('figure_search', {'status': 'ok'}, 'control used figure search'),
        ('unknown_tool', {'image': {'width': 1, 'height': 1}}, 'unsuccessful call exposed evidence'),
    ]:
        call = next(c for c in calls if c['tool'] == tool and c['status'] == 'error'
                    and key[c['answer_id']]['arm'] == 'control')
        saved = dict(call)
        call.update(change)
        (args.output_dir / 'calls.jsonl').write_text(''.join(json.dumps(c) + '\n' for c in calls))
        update_hashes(args.output_dir, record)
        with pytest.raises(ValueError, match=message):
            scorer.check_trial(args.output_dir, frozen_packet)
        call.clear()
        call.update(saved)
    (args.output_dir / 'calls.jsonl').write_text(''.join(json.dumps(c) + '\n' for c in calls))
    update_hashes(args.output_dir, record)
    answers = load(args.output_dir / 'anonymous-answers.json')
    next(a for a in answers if a['citations'])['citations'][0]['page'] = 2
    write(args.output_dir / 'anonymous-answers.json', answers)
    update_hashes(args.output_dir, record)
    invalid = scorer.check_trial(args.output_dir, frozen_packet, require_pass=False)
    assert invalid['invalid_locators'] == 1 and invalid['correct']['treatment'] == 23


@pytest.mark.parametrize('budget,expected', [('calls', 1), ('tokens', 0)])
def test_reviewer_budgets_stop_before_next_call(fake_chat, frozen_packet, fake_reviewer_cli, budget, expected):
    import run_figure_trial as runner
    import score_trial_reviewers as reviewers
    from figure_trial_io import load
    args = run_args(frozen_packet, fake_chat[0])
    runner.run(args, tools_factory=FakeTools)
    review_args = reviewers.parser().parse_args(['--trial-dir', str(args.output_dir), '--packet-dir', str(frozen_packet),
        '--fable-cli', str(fake_reviewer_cli), '--astra-cli', str(fake_reviewer_cli)])
    if budget == 'calls':
        review_args.max_calls = 1
    else:
        review_args.max_tokens = 1
    with pytest.raises(ValueError, match='budget'):
        reviewers.run(review_args, reader_factory=EmptyReader)
    audit = load(args.output_dir / 'review-run.json')
    assert audit['state'] == 'pending' and audit['calls'] == expected
    assert not (args.output_dir / 'fable-scores.json').exists()


@pytest.mark.parametrize('kind,stdout', [
    ('fable', json.dumps({'result': '{"answer_id":"a","score":true,"reason":"x"}', 'usage': {'input_tokens': 1, 'output_tokens': 1}})),
    ('fable', json.dumps({'result': '{"answer_id":"a","score":1,"reason":"x"}'})),
    ('astra', '\n'.join(json.dumps(e) for e in [
        {'type': 'item.completed', 'item': {'type': 'command_execution', 'command': 'cat blind-key.json'}},
        {'type': 'item.completed', 'item': {'type': 'agent_message', 'text': '{"answer_id":"a","score":1,"reason":"x"}'}},
        {'type': 'turn.completed', 'usage': {'input_tokens': 1, 'output_tokens': 1}}])),
])
def test_reviewer_rejects_invalid_scores_missing_usage_and_tools(kind, stdout):
    from score_trial_reviewers import parse_cli
    with pytest.raises(ValueError):
        parse_cli(kind, stdout)


def test_reviewer_timeout_is_recorded_once_and_not_retried(tmp_path):
    from score_trial_reviewers import ReviewBudget
    path = tmp_path / 'sleep-reviewer'
    path.write_text('#!' + sys.executable + '\nimport time\ntime.sleep(5)\n')
    path.chmod(0o700)
    budget = ReviewBudget(Namespace(max_calls=2, max_tokens=10000, call_seconds=.05))
    with pytest.raises(TimeoutError):
        budget.invoke('fable', str(path), {'answer': {'answer_id': 'a'}, 'round': 0}, tmp_path)
    rows = [json.loads(s) for s in (tmp_path / 'review-calls.jsonl').read_text().splitlines()]
    assert budget.calls == 1 and [r['status'] for r in rows] == ['started', 'timeout']


class WatchdogTools(FakeTools):
    def invoke(self, name, arguments, timeout):
        import signal
        signal.signal(signal.SIGALRM, signal.SIG_IGN)
        time.sleep(5)  # Simulate a native call that ignores Python's timer.


class WatchdogClient:
    def __init__(self, *_):
        pass
    def chat(self, *_args, **_kwargs):
        return {'choices': [{'message': {'role': 'assistant', **tool_call('text_search', {'query': 'x'})}}]}
    def safe(self, value):
        return value


def test_parent_watchdog_kills_uninterruptible_tool_and_finishes_call_log(tmp_path):
    from run_figure_trial import TrialWorker
    args = Namespace(endpoint='http://fake.invalid', model='fake', api_key_file=None, output_dir=tmp_path)
    (tmp_path / 'calls.jsonl').touch()
    worker = TrialWorker(args, WatchdogTools, WatchdogClient)
    try:
        answer, status = worker.answer('a', 'Q', 'control', seconds=.2)
        assert status == 'watchdog_timeout' and not worker.process.is_alive()
        elapsed = (datetime.fromisoformat(answer['ended_at']) - datetime.fromisoformat(answer['started_at'])).total_seconds()
        assert elapsed < .3
        call = json.loads((tmp_path / 'calls.jsonl').read_text())
        assert call['tool'] == 'text_search' and call['sequence'] == 0 and call['status'] == 'timeout'
        assert call['elapsed_ms'] <= elapsed * 1000
    finally:
        worker.close()


def test_final_answer_json_takes_closing_object_only():
    from run_figure_trial import final_answer_json
    closing = '{"text": "Answer.", "citations": []}'
    assert final_answer_json(closing)['text'] == 'Answer.'
    assert final_answer_json('Working prose.\n\n' + closing)['text'] == 'Answer.'
    for bad in ('Only prose.', closing + ' trailing prose', ''):
        with pytest.raises(ValueError):
            final_answer_json(bad)
