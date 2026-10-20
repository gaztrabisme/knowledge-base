"""V2 admission and CLI accounting contracts. All transports are local fakes."""
import json
from types import SimpleNamespace
from contextlib import nullcontext

import pytest

from knowledge_base.graph import extract
from knowledge_base.graph.scope import canonical
from knowledge_base.graph.transport import input_admission


def fake_relay(monkeypatch, count):
    # Parser isolation only; real forwarding/count/byte gates are wire-tested.
    monkeypatch.setattr(extract, 'DispatchRelay', lambda *a, **k: nullcontext(
        SimpleNamespace(url='http://127.0.0.1:1', dispatches=count, records=[], failure=None)))


def test_graph_input_bound_includes_unicode_json_escaping_and_boundary():
    prompt, source = 'instructions "\\\n', '日本語🙂\x00'
    expected = len(canonical({'system': prompt, 'messages': [
        {'role': 'user', 'content': source}]}).encode('utf-8'))
    record = input_admission(prompt, source)
    assert record['controlled_input_bytes'] == expected
    assert record['cli_overhead_allowance_bytes'] == 50_000
    assert record['input_upper_bound'] == expected + 50_000
    room = 1_000_000 - input_admission('', '')['input_upper_bound']
    assert input_admission('', 'x' * room)['admitted'] is True
    assert input_admission('', 'x' * (room + 1))['admitted'] is False


def test_graph_oversized_input_is_recorded_without_starting_cli(monkeypatch):
    monkeypatch.setattr(extract.shutil, 'which', lambda _: pytest.fail('CLI lookup before rejection'))
    monkeypatch.setattr(extract.subprocess, 'run', lambda *a, **k: pytest.fail('CLI started'))
    result = extract.execute('system', 'x' * 1_000_000, {})
    assert result['transport_status'] == 'input_bound_rejected'
    assert result['dispatches_observed'] == 0
    assert result['tokens_in'] == result['tokens_out'] == 0
    assert result['provider_record']['input_admission']['admitted'] is False


@pytest.mark.parametrize(('turns', 'error', 'stderr'), [(1, None, ''), (2, None, ''),
    (3, 'transport_error', ''), (None, 'dispatch_count_mismatch', ''),
    (2, 'rate_limited', '429 rate limited')])
def test_graph_execute_reports_relay_count_separately_from_cli_turns(monkeypatch, turns, error, stderr):
    dispatches = 2 if turns in (2, 3) else 1
    fake_relay(monkeypatch, dispatches)
    monkeypatch.setattr(extract.shutil, 'which', lambda _: '/fake-claude')
    monkeypatch.setattr(extract, 'sha', lambda _: 'fake-pin')
    obj = dict(type='result', subtype='success', is_error=False, num_turns=turns,
               result='{"entities":[],"relations":[]}',
               usage=dict(input_tokens=7, cache_read_input_tokens=2,
                          cache_creation_input_tokens=1, output_tokens=3),
               modelUsage={'claude-haiku-5-5': {}})
    monkeypatch.setattr(extract.subprocess, 'run', lambda *a, **k: SimpleNamespace(
        stdout=json.dumps(obj), stderr=stderr, returncode=0))
    profile = dict(cli_sha256='fake-pin', model_id='claude-haiku-5-5',
                   transport_environment={}, timeout_seconds=300, max_dispatches_per_invocation=2)
    result = extract.execute('prompt', 'source', profile)
    if error:
        assert result['tokens_in'] is None and result['tokens_out'] is None
    else:
        assert result['tokens_in'] == 10 and result['tokens_out'] == 3
    assert result['dispatches_observed'] == dispatches
    assert result['transport_status'] == error
    assert result['provider_record']['cli_num_turns'] == turns


def test_graph_error_zero_usage_is_unknown_and_cannot_release_reservation(monkeypatch):
    fake_relay(monkeypatch, 1)
    monkeypatch.setattr(extract.shutil, 'which', lambda _: '/fake-claude')
    monkeypatch.setattr(extract, 'sha', lambda _: 'fake-pin')
    obj = dict(type='result', subtype='success', is_error=True, num_turns=1,
               result='', usage=dict(input_tokens=0, output_tokens=0), modelUsage={})
    monkeypatch.setattr(extract.subprocess, 'run', lambda *a, **k: SimpleNamespace(
        stdout=json.dumps(obj), stderr='', returncode=1))
    result = extract.execute('prompt', 'source', dict(cli_sha256='fake-pin',
        model_id='claude-haiku-5-5', transport_environment={}, timeout_seconds=300,
        max_dispatches_per_invocation=2))
    assert result['tokens_in'] is None and result['tokens_out'] is None


def test_graph_failed_continuation_with_model_keeps_partial_usage_unknown(monkeypatch):
    fake_relay(monkeypatch, 2)
    monkeypatch.setattr(extract.shutil, 'which', lambda _: '/fake-claude')
    monkeypatch.setattr(extract, 'sha', lambda _: 'fake-pin')
    obj = dict(type='result', subtype='error_during_execution', is_error=True, num_turns=2,
               result='', usage=dict(input_tokens=700, output_tokens=300),
               modelUsage={'claude-haiku-5-5': {}})
    monkeypatch.setattr(extract.subprocess, 'run', lambda *a, **k: SimpleNamespace(
        stdout=json.dumps(obj), stderr='', returncode=1))
    result = extract.execute('prompt', 'source', dict(cli_sha256='fake-pin',
        model_id='claude-haiku-5-5', transport_environment={}, timeout_seconds=300,
        max_dispatches_per_invocation=2))
    assert result['model_reported'] == 'claude-haiku-5-5'
    assert result['tokens_in'] is None and result['tokens_out'] is None
    assert result['provider_record']['usage']['input_tokens'] == 700
