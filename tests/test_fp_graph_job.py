"""Approval, token admission, crash recovery and receipt tamper tests; fake transport only."""
import json
from pathlib import Path

import pytest

from knowledge_base.graph.accept import audit_run
from knowledge_base.graph.extract import run
from knowledge_base.graph.scope import PACKAGE, freeze, load_scope, recommend_cap, sha, verify_profile
from knowledge_base.graph.transport import input_admission, invocation_reserve


def reserve_for(profile):
    return invocation_reserve(profile, input_admission((PACKAGE / profile['prompt_file']).read_text(), 'source'))


def write_scope(tmp_path, cap=None):
    profile = json.loads((PACKAGE / 'profile-v5.json').read_text())
    sources = [dict(source_id=f'book:fake-{i}', source_revision='sha256:' + 'a' * 64,
                    role='answer-benefit' if i < 14 else 'figure-trial') for i in range(17)]
    units = [dict(unit_id=f'u{i}', source_id=s['source_id'], source_revision=s['source_revision'],
                  content_sha256=__import__('hashlib').sha256(b'source').hexdigest(), source_tokens=1,
                  medium='book', locator={}) for i, s in enumerate(sources)]
    value = dict(schema_version='fp-graph-scope/v1', status='frozen-for-approval', pending=[],
                 sources=sources, units=units, token_cap=cap or reserve_for(profile) * 18,
                 input_admissions={u['unit_id']: input_admission((PACKAGE / profile['prompt_file']).read_text(), 'source') for u in units},
                 profile_file='profile-v5.json', profile_sha256=sha(PACKAGE / 'profile-v5.json'), scope_id='fake-scope', snapshot='fake-snapshot',
                 context=dict(owner_scope='gary',project_scope='fp',privacy_scope='owner-private'),
                 transport_bound_review=dict(reviewer='synthetic test',evidence_record='synthetic bound fixture only',
                                             profile_sha256=sha(PACKAGE / 'profile-v5.json'),invocation_bound_verified=True,
                                             max_dispatches_per_invocation=2,per_unit_input_bound_verified=True))
    path = tmp_path / 'scope.md'
    path.write_text('# Offline synthetic scope only\n```json\n' + json.dumps(value) + '\n```\n')
    return path, profile


class Reader:
    def read(self, *, source_id, locator, revision):
        import hashlib
        return dict(source_id=source_id, content='source', content_sha256=hashlib.sha256(b'source').hexdigest())


def success(prompt, text, profile):
    from knowledge_base.graph.transport import DISPATCH_BASIS, input_admission
    return dict(raw_output='{"entities":[],"relations":[]}', tokens_in=7, tokens_out=3,
                model_reported=profile['model_id'], transport_status=None,
                dispatches_observed=1, dispatch_count_basis=DISPATCH_BASIS,
                provider_record=dict(model=profile['model_id'], dispatches_observed=1,
                    cli_num_turns=1, dispatch_count_basis=DISPATCH_BASIS,
                    input_admission=input_admission(prompt, text),
                    dispatches=[dict(at='2026-10-20T00:00:00Z', body_bytes=100, max_tokens=64000,
                                     status=200, forwarded=True, ordinal=1)],
                    usage=dict(input_tokens=7,cache_creation_input_tokens=0,cache_read_input_tokens=0,output_tokens=3)))


def test_approval_hash_and_pending_scope_precede_any_request(tmp_path):
    path, profile = write_scope(tmp_path)
    calls = []
    def forbidden(*args):
        calls.append(args)
        raise AssertionError('request must not run')
    for approval in [None, '0' * 64]:
        with pytest.raises(ValueError):
            run(path, approval, tmp_path / 'run', Reader(), executor=forbidden)
    path.write_text(path.read_text().replace('frozen-for-approval', 'pending'))
    with pytest.raises(ValueError, match='pending'):
        run(path, sha(path), tmp_path / 'run', Reader(), executor=forbidden)
    assert calls == [] and not (tmp_path / 'run').exists()


def test_offline_freeze_with_pending_bound_still_blocks_extraction(tmp_path, monkeypatch):
    from types import SimpleNamespace
    import knowledge_base.evidence
    import knowledge_base.graph.scope as scope_module
    import tokenizers

    path, profile = write_scope(tmp_path)
    selection = load_scope(path)
    selection['transport_bound_review'].update(
        invocation_bound_verified=False, evidence_record='PENDING coordinator')
    tokenizer_path = tmp_path / 'tokenizer.json'
    real_sha = sha
    monkeypatch.setattr(scope_module, 'sha', lambda p: profile['source_tokenizer_sha256']
                        if Path(p) == tokenizer_path else real_sha(p))
    monkeypatch.setattr(scope_module, 'verify_profile', lambda s: profile)
    monkeypatch.setattr(tokenizers, 'Tokenizer', SimpleNamespace(
        from_file=lambda p: SimpleNamespace(encode=lambda *a, **k: SimpleNamespace(ids=[1]))))

    class OfflineReader(Reader):
        registry = {s['source_id']: dict(source_revision=s['source_revision'], kind='book')
                    for s in selection['sources']}

        def __init__(self, *a, **k): pass
        def __enter__(self): return self
        def __exit__(self, *a): pass
        def read(self, **kwargs):
            return dict(super().read(**kwargs), locator=kwargs['locator'])

    monkeypatch.setattr(knowledge_base.evidence, 'EvidenceReader', OfflineReader)
    frozen_path = tmp_path / 'frozen.md'
    digest = freeze(selection, frozen_path, tokenizer_path=tokenizer_path, profile_file='profile-v5.json')
    frozen = load_scope(frozen_path, digest, ready=False)
    assert frozen['pending'] and frozen['token_cap'] > reserve_for(profile)
    assert frozen['transport_bound_review']['invocation_bound_verified'] is False
    calls = []
    with pytest.raises(ValueError, match='pending'):
        run(frozen_path, digest, tmp_path / 'run', Reader(),
            executor=lambda *args: calls.append(args))
    assert not calls and not (tmp_path / 'run').exists()
    with pytest.raises(ValueError, match='overwrite'):
        freeze(selection, frozen_path, tokenizer_path=tokenizer_path, profile_file='profile-v5.json')
    frozen['sources'][-1]['role'] = 'unknown-role'
    frozen_path.write_text('```json\n' + json.dumps(frozen) + '\n```\n')
    with pytest.raises(ValueError, match='14 distinct'):
        load_scope(frozen_path, ready=False)


def test_admission_stops_before_an_indivisible_request_exceeds_cap(tmp_path):
    path, profile = write_scope(tmp_path)
    value = load_scope(path)
    value['token_cap'] = reserve_for(profile) + 5
    path.write_text('```json\n' + json.dumps(value) + '\n```\n')
    result = run(path, sha(path), tmp_path / 'run', Reader(), executor=success)
    assert result['state'] == 'token-cap-stop'
    assert len(result['units']) == 1 and result['tokens_charged'] == 10
    assert result['tokens_charged'] <= result['token_cap']
    with pytest.raises(ValueError, match='incomplete'):
        audit_run(tmp_path / 'run', value, sha(path))


@pytest.mark.parametrize('failure', ['unknown','negative','bool','model','transport','envelope'])
def test_usage_or_transport_fault_stops_after_one_request(tmp_path, failure):
    path, profile = write_scope(tmp_path)
    def faulty(*args):
        result = success(*args)
        if failure == 'unknown': result['tokens_in'] = None
        if failure == 'negative': result['tokens_in'] = -1
        if failure == 'bool': result['tokens_out'] = True
        if failure == 'model': result['model_reported'] = 'different'
        if failure == 'transport': result['transport_status'] = 'rate_limited'
        if failure == 'envelope': result['tokens_in'] = reserve_for(profile) + 1
        return result
    result = run(path, sha(path), tmp_path / 'run', Reader(), executor=faulty)
    assert len(result['units']) == 1 and result['state'] == 'usage-or-transport-stop'
    with pytest.raises(ValueError):
        audit_run(tmp_path / 'run', load_scope(path), sha(path))


def test_crash_reservation_survives_and_blocks_automatic_retry(tmp_path):
    path, profile = write_scope(tmp_path)
    def interrupted(*args):
        raise RuntimeError('injected crash after external effect boundary')
    with pytest.raises(RuntimeError):
        run(path, sha(path), tmp_path / 'run', Reader(), executor=interrupted)
    receipt = json.loads((tmp_path / 'run/run.json').read_text())
    assert receipt['units'][0]['status'] == 'reserved'
    assert receipt['tokens_charged'] == reserve_for(profile)
    with pytest.raises(ValueError, match='unresolved'):
        run(path, sha(path), tmp_path / 'run', Reader(), executor=success)


def test_complete_run_reconciles_units_tokens_and_raw_hashes(tmp_path):
    path, profile = write_scope(tmp_path)
    result = run(path, sha(path), tmp_path / 'run', Reader(), executor=success)
    assert result['state'] == 'complete' and result['tokens_charged'] == 170
    audit_run(tmp_path / 'run', load_scope(path), sha(path))
    (tmp_path / 'run/raw-1.txt').write_text('tampered')
    with pytest.raises(ValueError, match='hash'):
        audit_run(tmp_path / 'run', load_scope(path), sha(path))


def test_calibration_is_paired_by_medium_and_headroom_is_explicit():
    calibration = {'by_medium': {'book': dict(source_tokens=10,tokens_in=20,tokens_out=30)}}
    actual = recommend_cap([dict(source_tokens=100,medium='book')], calibration, 1000)
    assert actual['estimated_tokens_in'] == 200
    assert actual['estimated_tokens_out'] == 300
    assert actual['recommendation'] == 1625


def test_tampered_provider_usage_and_resume_total_are_rejected(tmp_path):
    path, profile = write_scope(tmp_path)
    result = run(path,sha(path),tmp_path/'run',Reader(),executor=success)
    usage = tmp_path/'run/usage-1.json'
    value = json.loads(usage.read_text()); value['usage']['input_tokens'] = 0
    usage.write_text(json.dumps(value))
    with pytest.raises(ValueError,match='accounting'):
        audit_run(tmp_path/'run',load_scope(path),sha(path))
    receipt_path = tmp_path/'run/run.json'
    result['state']='running'; result['tokens_charged']=0
    receipt_path.write_text(json.dumps(result))
    with pytest.raises(ValueError):
        run(path,sha(path),tmp_path/'run',Reader(),executor=success)


def test_graph_doubled_reservation_precedes_effect_and_release_follows_usage(tmp_path, monkeypatch):
    import knowledge_base.graph.extract as extract
    path, profile = write_scope(tmp_path)
    directory = tmp_path / 'run'
    reserves, releases = [], []
    original_persist = extract.persist

    def persist_checked(target, value):
        if target.name == 'run.json' and value['units'] and value['units'][-1]['status'] == 'returned':
            row = value['units'][-1]
            assert json.loads((directory / row['provider_file']).read_text())['usage']['input_tokens'] == 7
            releases.append(row['tokens_charged'])
        original_persist(target, value)

    def observed(*args):
        durable = json.loads((directory / 'run.json').read_text())
        row = durable['units'][-1]
        assert row['status'] == 'reserved' and row['tokens_reserved'] == reserve_for(profile)
        assert durable['tokens_charged'] == 10 * (len(durable['units']) - 1) + reserve_for(profile)
        reserves.append(row['tokens_reserved'])
        return success(*args)

    monkeypatch.setattr(extract, 'persist', persist_checked)
    result = run(path, sha(path), directory, Reader(), executor=observed)
    assert result['state'] == 'complete' and reserves == [reserve_for(profile)] * 17
    assert releases and set(releases) == {10}


def test_graph_unknown_usage_retains_entire_doubled_reservation(tmp_path):
    path, profile = write_scope(tmp_path)
    def unknown(*args):
        return dict(success(*args), tokens_in=None, tokens_out=None, dispatches_observed=None)
    result = run(path, sha(path), tmp_path / 'run', Reader(), executor=unknown)
    assert result['tokens_charged'] == reserve_for(profile) and len(result['units']) == 1
    assert result['state'] == 'usage-or-transport-stop'


@pytest.mark.parametrize('count', [None, True, 0, 3])
def test_graph_dispatch_allowance_stops_job_and_fails_audit(tmp_path, count):
    path, profile = write_scope(tmp_path)
    result = run(path, sha(path), tmp_path / 'run', Reader(),
                 executor=lambda *args: dict(success(*args), dispatches_observed=count))
    assert len(result['units']) == 1 and result['state'] == 'usage-or-transport-stop'
    with pytest.raises(ValueError, match='dispatch allowance'):
        audit_run(tmp_path / 'run', load_scope(path), sha(path))


def test_graph_two_dispatches_are_admitted_and_reconciled(tmp_path):
    path, profile = write_scope(tmp_path)
    def two(*args):
        result = success(*args)
        result.update(dispatches_observed=2)
        result['provider_record'].update(dispatches_observed=2, cli_num_turns=2)
        result['provider_record']['dispatches'].append(
            dict(result['provider_record']['dispatches'][0], ordinal=2))
        return result
    result = run(path, sha(path), tmp_path / 'run', Reader(), executor=two)
    assert result['state'] == 'complete'
    audit_run(tmp_path / 'run', load_scope(path), sha(path))


def test_graph_v3_freeze_preserves_membership_and_approved_cap():
    from knowledge_base.graph.scope import REPO
    old = load_scope(REPO / 'research/FP/units/P6-scope.md', ready=False)
    new = load_scope(REPO / 'research/FP/units/P6-scope-v3.md', ready=False)
    assert new['sources'] == old['sources'] and len(new['sources']) == 17
    assert new['units'] == old['units'] and len(new['units']) == 631
    assert new['subscopes'] == old['subscopes']
    assert new['token_cap'] == old['token_cap'] == 6_141_862
    assert new['budget']['recommendation'] == 7_205_862
    assert new['budget']['approved_total_cap'] == 6_141_862
    verify_profile(new, historical=True)


def test_graph_live_dispatch_receipt_is_durable_before_effect_and_survives_crash(tmp_path, monkeypatch):
    from knowledge_base.graph import extract
    path, profile = write_scope(tmp_path)
    directory = tmp_path / 'run'
    pending = dict(at='2026-10-20T00:00:00Z', body_bytes=100, max_tokens=64000,
                   status='dispatching', forwarded=True, ordinal=1)

    def interrupted(prompt, text, profile, *, record_dispatches):
        record_dispatches([pending])
        durable = json.loads((directory / 'run.json').read_text())
        assert durable['tokens_charged'] == reserve_for(profile)
        assert durable['units'][0]['dispatches'] == [pending]
        raise RuntimeError('injected crash at external effect')

    monkeypatch.setattr(extract, 'execute', interrupted)
    with pytest.raises(RuntimeError, match='external effect'):
        run(path, sha(path), directory, Reader())
    durable = json.loads((directory / 'run.json').read_text())
    assert durable['units'][0]['dispatches'] == [pending]
    with pytest.raises(ValueError, match='unresolved'):
        run(path, sha(path), directory, Reader(), executor=success)


def test_graph_audit_rejects_tampered_relay_metadata_even_with_matching_file_hash(tmp_path):
    path, profile = write_scope(tmp_path)
    directory = tmp_path / 'run'
    result = run(path, sha(path), directory, Reader(), executor=success)
    usage = directory / 'usage-1.json'
    value = json.loads(usage.read_text())
    value['dispatches'][0]['body_bytes'] = 1_000_001
    usage.write_text(json.dumps(value))
    result['units'][0].update(provider_sha256=sha(usage), dispatches=value['dispatches'])
    (directory / 'run.json').write_text(json.dumps(result))
    with pytest.raises(ValueError, match='wire envelope'):
        audit_run(directory, load_scope(path), sha(path))
