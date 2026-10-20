"""Frozen quote-only selection and two audited runs; fake provider receipts only."""
import json
from pathlib import Path

import pytest

from knowledge_base.graph.scope import PACKAGE, REPO, load_scope, sha, verify_profile
from knowledge_base.graph.store import GraphStore, digest
from test_fp_graph import Catalog, CONTEXT, extraction, accept
from test_fp_graph_job import success
from knowledge_base.graph.transport import invocation_reserve, input_admission


def fake_receipts(directory, scope, approval, raws, total=None):
    directory.mkdir()
    rows = []
    profile = json.loads((PACKAGE / scope['profile_file']).read_text())
    for i, unit in enumerate(scope['units'], 1):
        text = f"method-{unit['locator']['i']} addresses problem-{unit['locator']['i']}."
        result = success((PACKAGE / profile.get('prompt_file', 'vendor/prompt.txt')).read_text(), text, profile)
        admission = result['provider_record']['input_admission']
        charged = (total // len(scope['units']) + (i <= total % len(scope['units']))) if total else 10
        result['provider_record']['usage']['input_tokens'] = charged - 3
        raw, usage = directory / f'raw-{i}.txt', directory / f'usage-{i}.json'
        raw.write_text(raws[unit['unit_id']])
        usage.write_text(json.dumps(result['provider_record']))
        rows.append(dict(unit_id=unit['unit_id'], status='returned', usage_unknown=False,
                         tokens_in=charged - 3, tokens_out=3, tokens_charged=charged, tokens_reserved=invocation_reserve(profile, admission),
                         **(dict(input_admission=admission) if scope['profile_file'] == 'profile-v5.json' else {}),
                         raw_file=raw.name, raw_sha256=sha(raw), provider_file=usage.name,
                         provider_sha256=sha(usage), model_reported=profile['model_id'],
                         transport_status=None, dispatches_observed=1,
                         dispatch_count_basis=result['dispatch_count_basis'],
                         dispatches=result['provider_record']['dispatches']))
    receipt = dict(schema_version='fp-graph-run/v1', state='complete', units=rows,
                   approved_scope_sha256=approval, profile_sha256=scope['profile_sha256'],
                   token_cap=scope['token_cap'], tokens_charged=total or 10 * len(rows))
    (directory / 'run.json').write_text(json.dumps(receipt))


@pytest.fixture
def retry_job(tmp_path):
    from knowledge_base.graph.retry import prepare_selection
    from test_fp_graph_job import write_scope
    path, _ = write_scope(tmp_path)
    base = load_scope(path)
    base.update(profile_file='profile-v3.json', profile_sha256=sha(PACKAGE / 'profile-v3.json'),
                token_cap=6141862)
    base['transport_bound_review']['profile_sha256'] = base['profile_sha256']
    reader, raws, units = Catalog(), {}, []
    for i in range(198):
        source = base['sources'][i % 17]
        text = f'method-{i} addresses problem-{i}.'
        # Different units of the same source use distinct locators.
        sid = source['source_id']
        units.append(dict(unit_id=f'u{i}', source_id=sid, source_revision=source['source_revision'],
                          locator={'i': i}, content_sha256=digest(text), source_tokens=10,
                          medium='book', omissions=[]))
        if i < 188:
            raws[f'u{i}'] = extraction(i, quote='paraphrased')
        elif i < 196:
            value = json.loads(extraction(i, quote='paraphrased' if i < 192 else text))
            value['entities'].pop()
            raws[f'u{i}'] = json.dumps(value)
        else:
            raws[f'u{i}'] = extraction(i) if i == 196 else '{"entities":[],"relations":[]}'

    class UnitReader(Catalog):
        def read(self, *, source_id, locator, revision):
            self.texts[source_id] = f"method-{locator['i']} addresses problem-{locator['i']}."
            return super().read(source_id=source_id, locator=locator, revision=revision)

    reader = UnitReader()
    base['units'] = units
    path.write_text('```json\n' + json.dumps(base) + '\n```\n')
    old_run = tmp_path / 'old-run'
    fake_receipts(old_run, base, sha(path), raws, total=3986330)
    old_db = tmp_path / 'old.duckdb'
    with GraphStore(old_db, create=True, snapshot=base['snapshot'],
                    profile=base['profile_sha256'], context=CONTEXT) as store:
        for unit in units:
            store.add_unit(unit, reader)
            store.ingest(unit['unit_id'], raws[unit['unit_id']], reader)
    selection = prepare_selection(old_db, path, sha(path), old_run)
    scope = dict(selection, schema_version='fp-graph-scope/v1', status='frozen-for-approval',
                 pending=[], profile_sha256=sha(PACKAGE / 'profile-v5.json'), token_cap=2155532)
    scope['transport_bound_review']['per_unit_input_bound_verified'] = True
    prompt = (PACKAGE / 'vendor/prompt-quote-strict.txt').read_text()
    scope['input_admissions'] = {u['unit_id']: input_admission(prompt, f"method-{u['locator']['i']} addresses problem-{u['locator']['i']}.") for u in scope['units']}
    new_path = tmp_path / 'retry.md'
    new_path.write_text('```json\n' + json.dumps(scope) + '\n```\n')
    new_raws = {f'u{i}': extraction(i) for i in range(188)}
    new_raws['u0'] = extraction(0, quote='still not exact')
    new_run = tmp_path / 'new-run'
    fake_receipts(new_run, scope, sha(new_path), new_raws)
    return path, new_path, old_run, new_run, old_db, reader


def test_graph_retry_selects_188_quote_only_and_excludes_eight_endpoint_failures(retry_job):
    _, path, _, _, _, _ = retry_job
    scope = load_scope(path)
    assert [u['unit_id'] for u in scope['units']] == [f'u{i}' for i in range(188)]
    assert scope['token_cap'] == 2155532
    assert scope['reextraction']['base_tokens_charged'] == 3986330


def test_graph_two_run_merge_preserves_old_raws_and_uses_new_even_when_quarantined(retry_job, tmp_path, monkeypatch):
    from contextlib import nullcontext
    from knowledge_base.graph import build, cli
    from knowledge_base.graph.build import build_runs
    old, new, old_run, new_run, old_db, reader = retry_job
    before = sha(old_db)
    output = tmp_path / 'merged.duckdb'
    monkeypatch.setattr(build, 'EvidenceReader', lambda catalog: nullcontext(reader))
    monkeypatch.setattr('sys.argv', ['graph', 'build', '--scope', str(old), '--approved-scope', sha(old),
        '--run', str(old_run), '--scope', str(new), '--approved-scope', sha(new), '--run', str(new_run),
        '--database', str(output)])
    cli.main()
    assert sha(old_db) == before
    with GraphStore(output) as store:
        assert store.db.execute('select count(*) from units').fetchone()[0] == 198
        assert store.db.execute('select count(*) from extractions').fetchone()[0] == 386
        assert store.db.execute('select count(*) from extractions where superseded_by is not null').fetchone()[0] == 188
        assert store.db.execute('select count(*) from assertions').fetchone()[0] == 188
        assert store.rows("select state,profile from units where unit_id='u0'") == [dict(state='failed', profile=store.profile)]
        assert store.rows("select state from units where unit_id='u188'") == [dict(state='failed')]
        assert store.rows("select profile from units where unit_id='u196'")[0]['profile'] == sha(PACKAGE / 'profile-v3.json')
        assert store.db.execute('select count(*) from trusted_assertions').fetchone()[0] == 0
        old_scope = load_scope(old)
        for unit_id, raw, superseded in store.db.execute('select unit_id,raw_output,superseded_by from extractions where profile=?',
                [sha(PACKAGE / 'profile-v3.json')]).fetchall():
            index = next(i for i, u in enumerate(old_scope['units'], 1) if u['unit_id'] == unit_id)
            assert raw == (old_run / f'raw-{index}.txt').read_text()
            assert bool(superseded) == (int(unit_id[1:]) < 188)
    with GraphStore.writer(output) as store:
        accept(store)
        assert store.check_quotes(reader) == 188
        from knowledge_base.graph.tools import GraphTools
        certificate = GraphTools(store, reader).certificate('fake-scope', 'APPLIED_TO')
        assert not any('profile mismatch' in x for x in certificate['omissions'])
    with pytest.raises(ValueError, match='existing generation'):
        build_runs([old, new], [sha(old), sha(new)], [old_run, new_run], old_db, reader=reader)


def test_graph_single_historical_run_build_remains_available(retry_job, tmp_path):
    from knowledge_base.graph.build import build_runs
    old, _, old_run, _, old_db, reader = retry_job
    output = tmp_path / 'single.duckdb'
    before = sha(old_db)
    build_runs([old], [sha(old)], [old_run], output, reader=reader)
    with GraphStore(output) as store:
        assert store.db.execute('select count(*) from extractions').fetchone()[0] == 198
        assert store.db.execute('select count(*) from extractions where superseded_by is not null').fetchone()[0] == 0
    assert sha(old_db) == before


@pytest.mark.parametrize('charge,expected,state', [(10,188,'complete'), (14000,138,'token-cap-stop')])
def test_graph_retry_fake_provider_uses_strict_prompt_and_remaining_cap(retry_job, tmp_path, charge, expected, state):
    from knowledge_base.graph.extract import run
    from knowledge_base.graph.accept import audit_run
    _, new, _, _, _, reader = retry_job
    calls = []
    def fake(prompt, text, profile):
        calls.append(prompt)
        result = success(prompt, text, profile)
        result['tokens_in'] = charge - 3
        result['provider_record']['usage']['input_tokens'] = charge - 3
        return result
    result = run(new, sha(new), tmp_path / 'fake-provider', reader, executor=fake)
    assert result['state'] == state and len(result['units']) == len(calls) == expected
    assert set(calls) == {(PACKAGE / 'vendor/prompt-quote-strict.txt').read_text()}
    assert result['token_cap'] == 2155532 and result['tokens_charged'] == charge * expected
    if state == 'complete':
        audit_run(tmp_path / 'fake-provider', load_scope(new), sha(new))
    else:
        assert result['tokens_charged'] + invocation_reserve(json.loads((PACKAGE / 'profile-v5.json').read_text()), load_scope(new)['input_admissions'][f'u{expected}']) > result['token_cap']


@pytest.mark.parametrize('fault', ['raw', 'incomplete', 'changed-unit', 'wrong-selection', 'cap'])
def test_graph_two_run_merge_rejects_invalid_inputs_before_database_creation(retry_job, tmp_path, fault):
    from knowledge_base.graph.build import build_runs
    old, new, old_run, new_run, _, reader = retry_job
    scope = load_scope(new)
    if fault == 'raw':
        (new_run / 'raw-1.txt').write_text('tampered')
    elif fault == 'incomplete':
        receipt = json.loads((new_run / 'run.json').read_text())
        receipt['state'] = 'token-cap-stop'
        (new_run / 'run.json').write_text(json.dumps(receipt))
    elif fault == 'changed-unit':
        scope['units'][0]['content_sha256'] = '0' * 64
    elif fault == 'wrong-selection':
        scope['units'][0] = load_scope(old)['units'][188]
    elif fault == 'cap':
        scope['token_cap'] += 1
    if fault in ('changed-unit', 'wrong-selection', 'cap'):
        new.write_text('```json\n' + json.dumps(scope) + '\n```\n')
    output = tmp_path / 'merged.duckdb'
    with pytest.raises(ValueError):
        build_runs([old, new], [sha(old), sha(new)], [old_run, new_run], output, reader=reader)
    assert not output.exists() and not output.with_suffix('.duckdb.building').exists()


def test_graph_v4_prompt_and_transport_pins_and_historical_v3():
    v3 = json.loads((PACKAGE / 'profile-v3.json').read_text())
    v4 = json.loads((PACKAGE / 'profile-v4.json').read_text())
    prompt = (PACKAGE / v4['prompt_file']).read_bytes()
    assert prompt.startswith((PACKAGE / 'vendor/prompt.txt').read_bytes())
    assert len(prompt) == v4['prompt_bytes']
    assert sha(PACKAGE / v4['prompt_file']) == v4['prompt_sha256']
    changed = {'schema_version','prompt_version','files_sha256','prompt_file','prompt_bytes',
               'prompt_sha256','historical_v3_assets_sha256','parent_profile_sha256'}
    assert {k:v for k,v in v3.items() if k not in changed} == {k:v for k,v in v4.items() if k not in changed}
    verify_profile(dict(profile_file='profile-v3.json',profile_sha256=sha(PACKAGE / 'profile-v3.json')), historical=True)
    with pytest.raises(ValueError, match='historical'):
        verify_profile(dict(profile_file='profile-v3.json',profile_sha256=sha(PACKAGE / 'profile-v3.json')))


def test_graph_real_frozen_retry_selection_matches_188_quarantine_rows():
    selection = json.loads((REPO / 'research/FP/units/P6p-selection-v4.json').read_text())
    scope = load_scope(REPO / 'research/FP/units/P6p-scope-v4.md')
    assert len(scope['units']) == len(selection['units']) == 188
    assert scope['units'] == selection['units']
    assert scope['token_cap'] == scope['approved_token_cap'] == 2155532
    verify_profile(scope, historical=True)
    import duckdb
    database = REPO / selection['reextraction']['base_database']
    if database.exists():
        with duckdb.connect(str(database), read_only=True) as db:
            actual = {u for u, errors in db.execute("select unit_id,errors from extractions where status='quarantined'").fetchall()
                      if json.loads(errors) == ['non-exact quotation']}
        assert {u['unit_id'] for u in scope['units']} == actual
