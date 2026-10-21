"""Per-unit reservation and C078 standing-limit regressions; local fakes only."""
import copy
import json

import pytest

from knowledge_base.graph import extract
from knowledge_base.graph.accept import audit_run, c078
from knowledge_base.graph.scope import PACKAGE, load_scope, sha
from knowledge_base.graph.tools import GraphTools
from knowledge_base.graph.transport import input_admission
from test_fp_graph_job import Reader, success, write_scope
from test_fp_graph_review import fixture_graph, fake
from scripts.fp.graph_c078 import propose, run_fixtures


def test_graph_v5_reserves_each_admitted_unit_before_effect_and_releases_after_receipt(tmp_path):
    path, profile = write_scope(tmp_path)
    directory = tmp_path / 'run'
    bound = input_admission((PACKAGE / profile['prompt_file']).read_text(), 'source')
    expected = 2 * (bound['input_upper_bound'] + 64_000)
    calls = []

    def observed(*args):
        receipt = json.loads((directory / 'run.json').read_text())
        row = receipt['units'][-1]
        assert row['status'] == 'reserved' and row['tokens_reserved'] == expected
        assert row['input_admission'] == bound
        assert receipt['tokens_charged'] == 10 * len(calls) + expected
        calls.append(row['unit_id'])
        return success(*args)

    result = extract.run(path, sha(path), directory, Reader(), executor=observed)
    assert result['state'] == 'complete' and len(calls) == 17
    assert result['tokens_charged'] == 170
    audit_run(directory, load_scope(path), sha(path))


def test_graph_v5_execute_passes_admitted_bound_to_continuation_relay(monkeypatch):
    from contextlib import nullcontext
    from types import SimpleNamespace
    limits = []

    def relay(*args, **kwargs):
        limits.append(kwargs['input_limit'])
        return nullcontext(SimpleNamespace(url='http://127.0.0.1:1', dispatches=1, records=[], failure=None))

    monkeypatch.setattr(extract, 'DispatchRelay', relay)
    monkeypatch.setattr(extract.shutil, 'which', lambda _: '/fake-claude')
    monkeypatch.setattr(extract, 'sha', lambda _: 'fake-pin')
    obj = dict(type='result', subtype='success', is_error=False, num_turns=1,
               result='{}', usage=dict(input_tokens=7, output_tokens=3), modelUsage={'claude-haiku-5-5': {}})
    monkeypatch.setattr(extract.subprocess, 'run', lambda *a, **kw: SimpleNamespace(
        stdout=json.dumps(obj), stderr='', returncode=0))
    extract.execute('prompt', 'source', dict(cli_sha256='fake-pin', model_id='claude-haiku-5-5',
                    transport_environment={}, timeout_seconds=300))
    assert limits == [input_admission('prompt', 'source')['input_upper_bound']]


def test_graph_v5_cap_uses_the_next_unit_reservation_without_skipping_it(tmp_path):
    import hashlib
    path, profile = write_scope(tmp_path)
    scope = load_scope(path)
    prompt = (PACKAGE / profile['prompt_file']).read_text()
    first = 2 * (input_admission(prompt, 'source')['input_upper_bound'] + 64_000)
    # The first fits; after its usage release the larger second unit does not.
    scope['token_cap'] = first + 100
    second = scope['units'][1]
    second['content_sha256'] = hashlib.sha256(('source' + 'x' * 100).encode()).hexdigest()
    scope['input_admissions'][second['unit_id']] = input_admission(prompt, 'source' + 'x' * 100)
    path.write_text('```json\n' + json.dumps(scope) + '\n```\n')

    class VaryingReader(Reader):
        def read(self, **kwargs):
            ev = super().read(**kwargs)
            if kwargs['source_id'] == second['source_id']:
                ev.update(content='source' + 'x' * 100, content_sha256=second['content_sha256'])
            return ev

    result = extract.run(path, sha(path), tmp_path / 'run', VaryingReader(), executor=success)
    assert result['state'] == 'token-cap-stop'
    assert [u['unit_id'] for u in result['units']] == ['u0']
    assert result['tokens_charged'] == 10


def test_graph_v5_reopened_text_must_match_frozen_unit_bound_before_output(tmp_path):
    path, _ = write_scope(tmp_path)
    scope = load_scope(path)
    scope['input_admissions']['u0'] = input_admission('wrong prompt', 'source')
    path.write_text('```json\n' + json.dumps(scope) + '\n```\n')
    with pytest.raises(ValueError, match='admission differs'):
        extract.run(path, sha(path), tmp_path / 'run', Reader(), executor=lambda *a: pytest.fail('dispatched'))
    assert not (tmp_path / 'run').exists()


@pytest.mark.parametrize('fault', ['reservation', 'admission', 'wire', 'input-usage'])
def test_graph_v5_audit_rejects_per_unit_bound_tampering(tmp_path, fault):
    path, _ = write_scope(tmp_path)
    directory = tmp_path / 'run'
    receipt = extract.run(path, sha(path), directory, Reader(), executor=success)
    row = receipt['units'][0]
    usage_path = directory / row['provider_file']
    provider = json.loads(usage_path.read_text())
    bound = provider['input_admission']['input_upper_bound']
    if fault == 'reservation': row['tokens_reserved'] += 2
    if fault == 'admission': provider['input_admission']['input_upper_bound'] += 1
    if fault == 'wire': provider['dispatches'][0]['body_bytes'] = bound + 1
    if fault == 'input-usage':
        provider['usage']['input_tokens'] = row['tokens_in'] = bound + 1
        row['tokens_charged'] = bound + 4
        receipt['tokens_charged'] += bound - 6
    usage_path.write_text(json.dumps(provider))
    row.update(provider_sha256=sha(usage_path), dispatches=provider['dispatches'])
    (directory / 'run.json').write_text(json.dumps(receipt))
    with pytest.raises(ValueError): audit_run(directory, load_scope(path), sha(path))


@pytest.mark.parametrize('extra', [False, True])
def test_graph_c078_standing_gaps_are_recorded_limits_but_extra_gap_is_unknown(tmp_path, extra):
    from knowledge_base.graph.accept import C078_STANDING_GAPS
    store, reader, scope = fixture_graph(tmp_path)
    try:
        gaps = sorted(C078_STANDING_GAPS) + (['unit u23: truncated'] if extra else [])
        store.db.execute('UPDATE units SET omissions=?', [json.dumps(gaps)])
        before = store.rows('SELECT unit_id,state,omissions FROM units ORDER BY unit_id')
        proposal, packets = propose(store, reader, scope, 'a' * 64)
        negatives = [c for c in proposal['cases'] if c['kind'] == 'no-support']
        assert len(negatives) == (0 if extra else 12)
        assert all(c['case_result']['stated_limits'] == sorted(C078_STANDING_GAPS) for c in negatives)
        assert all(c['case_result']['conclusion'] == ('unknown' if extra else 'no-indexed-evidence-in-scope') for c in negatives)
        assert proposal['ready'] is (not extra)
        incomplete = [c for c in proposal['cases'] if c['kind'] == 'incomplete']
        assert len(incomplete) == (0 if extra else 12)
        assert all(c['ledger_overrides'] and c['case_result']['conclusion'] == 'unknown' for c in incomplete)
        if extra:
            assert proposal['shortfalls'] == {'no-support':12,'incomplete':12}
            assert all('unit u23: truncated' in c['certificate']['omissions'] for c in proposal['absence_selection']['excluded'])
            from knowledge_base.graph.accept import c078_result
            probe = dict(kind='no-support',request=copy.deepcopy(proposal['cases'][0]['request']),original_text_checks={'u0':{}})
            probe['request']['arguments']['topic'] = store.rows("SELECT subject FROM assertions WHERE unit_id='u1'")[0]['subject']
            result = c078_result(GraphTools(store,reader),probe)['data']
            assert result['conclusion'] == 'unknown'
            assert result['stated_limits'] == sorted(C078_STANDING_GAPS)
        if not extra:
            output = tmp_path / 'reviewed'
            result = run_fixtures(proposal, packets, output, [fake(tmp_path, 'Fable'), fake(tmp_path, 'Astra')], store, reader, 'a' * 64)
            assert result['state'] == 'complete'
            assert c078(output / 'fixtures.json', GraphTools(store, reader), 'a' * 64) == 36
            fixture = json.loads((output / 'fixtures.json').read_text())
            fixture['cases'][12]['case_result']['stated_limits'] = []
            (output / 'tampered.json').write_text(json.dumps(fixture))
            with pytest.raises(ValueError, match='stated limit'):
                c078(output / 'tampered.json', GraphTools(store, reader), 'a' * 64)
        assert store.rows('SELECT unit_id,state,omissions FROM units ORDER BY unit_id') == before
    finally:
        store.db.close()
