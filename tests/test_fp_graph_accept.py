"""Merged acceptance uses real graph/receipt gates and synthetic source labels only."""
import copy
import json
from contextlib import nullcontext

import pytest

from knowledge_base.graph import accept as gate
from knowledge_base.graph.build import build_runs
from knowledge_base.graph.scope import PACKAGE, load_scope, sha, verify_profile
from knowledge_base.graph.store import GraphStore, encoded
from scripts.fp.graph_review import scope_binding
from test_fp_graph import Catalog, accept, extraction, request
from test_fp_graph_retry import retry_job


@pytest.fixture
def acceptance_job(retry_job, tmp_path):
    old, new, old_run, new_run, _, reader = retry_job
    base, latest = load_scope(old), load_scope(new)
    for scope in (base, latest):
        for unit in scope['units']:
            i = unit['locator']['i']
            unit['locator'] = dict(kind='legacy-chunk', chunk_id=f'c{i}', parent_id=f'p{i}', page_mapping='not found')
    class Reader(Catalog):
        def read(self, *, source_id, locator, revision):
            i = int(locator['chunk_id'][1:])
            self.texts[source_id] = f'method-{i} addresses problem-{i}.'
            return super().read(source_id=source_id, locator=locator, revision=revision)
    reader = Reader()
    base['subscopes'] = [dict(scope_id=f'case-{i}', required_units=[f'u{i}']) for i in range(24)]
    latest.update(subscopes=[], snapshot='merged/v5')
    old.write_text('```json\n' + json.dumps(base) + '\n```\n')
    receipt = json.loads((old_run / 'run.json').read_text())
    receipt['approved_scope_sha256'] = sha(old)
    (old_run / 'run.json').write_text(json.dumps(receipt))
    latest['reextraction'].update(base_scope_sha256=sha(old), base_run_sha256=sha(old_run / 'run.json'))
    new.write_text('```json\n' + json.dumps(latest) + '\n```\n')
    receipt = json.loads((new_run / 'run.json').read_text())
    receipt['approved_scope_sha256'] = sha(new)
    for row in receipt['units']:
        i = int(row['unit_id'][1:])
        raw = new_run / row['raw_file']
        raw.write_text('{"entities":[],"relations":[]}' if 12 <= i < 24 else extraction(i))
        row['raw_sha256'] = sha(raw)
    (new_run / 'run.json').write_text(json.dumps(receipt))
    approvals = [sha(old), sha(new)]
    database = tmp_path / 'accept.duckdb'
    build_runs([old, new], approvals, [old_run, new_run], database, reader=reader)
    cases = []
    with GraphStore.writer(database) as store:
        accept(store)
        for i in range(24):
            unit = store.rows('SELECT * FROM units WHERE unit_id=?', [f'u{i}'])[0]
            if i >= 12:
                store.entity(f'method-{i}', 'Method', unit['source_id'], unit['source_revision'])
            req = request('coverage', topic=f'method-{i}', requirement='application',
                          predicate='APPLIED_TO', scope=f'case-{i}', snapshot=store.snapshot)
            cases.append(dict(case_id=f'case-{i}', kind='known-present' if i < 12 else 'no-support',
                              expected='supported' if i < 12 else 'no-indexed-evidence-in-scope', request=req,
                              original_text_checks={f'u{i}': dict(content_sha256=unit['content_sha256'],
                                                                review_record='synthetic original check')},
                              independent_review_record='synthetic independent review'))
    for i in range(12, 24):
        case = copy.deepcopy(cases[i])
        case.update(case_id=f'incomplete-{i}', kind='incomplete', expected='unknown',
                    base_case_id=f'case-{i}', ledger_overrides={f'u{i}': 'pending'})
        cases.append(case)
    fixtures = tmp_path / 'fixtures.json'
    fixtures.write_text(json.dumps(dict(scope_sha256=scope_binding(approvals), scope_sha256s=sorted(approvals),
                                        label_author='synthetic author', independent_checker='synthetic checker', cases=cases)))
    return [old, new], approvals, [old_run, new_run], database, fixtures, reader


def invoke(monkeypatch, job, *, paths=None, approvals=None, runs=None, software=True):
    import knowledge_base.evidence
    scopes, hashes, directories, database, fixtures, reader = job
    argv = ['accept', '--database', str(database), '--c078-fixtures', str(fixtures)]
    for flag, values in [('--scope', paths if paths is not None else scopes),
                         ('--approved-scope', approvals if approvals is not None else hashes),
                         ('--run', runs if runs is not None else directories)]:
        for value in values:
            argv.extend([flag, str(value)])
    if not software:
        argv.append('--skip-software-tests')
    monkeypatch.setattr('sys.argv', argv)
    monkeypatch.setattr(knowledge_base.evidence, 'EvidenceReader', lambda _: nullcontext(reader))
    # The outer pytest run is the software gate; never recursively start pytest here.
    original = gate.subprocess.run
    def subprocess_run(args, **kwargs):
        if 'pytest' in args:
            from types import SimpleNamespace
            return SimpleNamespace(returncode=0)
        return original(args, **kwargs)
    monkeypatch.setattr(gate.subprocess, 'run', subprocess_run)
    return gate.main()


@pytest.mark.parametrize('reverse', [False, True])
def test_graph_accept_two_approved_runs_and_all_c078_cases_pass(acceptance_job, monkeypatch, capsys, reverse):
    paths, approvals, runs, database, _, _ = acceptance_job
    before = sha(database)
    if reverse:
        result = invoke(monkeypatch, acceptance_job, paths=paths[::-1], approvals=approvals[::-1], runs=runs[::-1])
    else:
        result = invoke(monkeypatch, acceptance_job)
    out = capsys.readouterr().out
    assert result == 0, out
    assert 'v3' in out and 'v5' in out
    assert 'combined' in out and '6,141,862' in out
    assert '36 independently labeled C078' in out
    assert sha(database) == before


@pytest.mark.parametrize('fault', ['missing-triple', 'extra-triple', 'missing-run', 'extra-run', 'swapped-runs', 'changed-receipt'])
def test_graph_accept_refuses_missing_extra_or_misbound_runs(acceptance_job, monkeypatch, capsys, fault):
    paths, approvals, runs, _, _, _ = acceptance_job
    paths, approvals, runs = paths.copy(), approvals.copy(), runs.copy()
    if fault == 'missing-triple':
        paths, approvals, runs = paths[:1], approvals[:1], runs[:1]
    elif fault == 'extra-triple':
        paths.append(paths[0]); approvals.append(approvals[0]); runs.append(runs[0])
    elif fault == 'missing-run': runs.pop()
    elif fault == 'extra-run': runs.append(runs[0])
    elif fault == 'swapped-runs': runs.reverse()
    else:
        path = runs[0] / 'run.json'
        path.write_text(path.read_text() + '\n')  # Semantically equal, different build receipt hash.
    assert invoke(monkeypatch, acceptance_job, paths=paths, approvals=approvals, runs=runs) == 1
    assert 'FAIL:' in capsys.readouterr().out


@pytest.mark.parametrize('fault', ['build-tokens', 'profile-raw', 'extra-extraction', 'combined-cap', 'missing-build'])
def test_graph_accept_checks_build_totals_profile_raws_and_combined_cap(acceptance_job, monkeypatch, capsys, fault):
    _, _, runs, database, _, _ = acceptance_job
    if fault == 'combined-cap':
        monkeypatch.setattr(gate, 'APPROVED_TOKEN_CAP', 3_988_209)  # One less than the fixture's sum.
    else:
        with GraphStore.writer(database) as store:
            if fault == 'build-tokens':
                rows = json.loads(store.rows("SELECT value FROM graph_meta WHERE key='build_runs'")[0]['value'])
                rows[0]['tokens_charged'] += 1
                store.db.execute("UPDATE graph_meta SET value=? WHERE key='build_runs'", [encoded(rows)])
            elif fault == 'profile-raw':
                store.db.execute("UPDATE extractions SET raw_output='{}' WHERE unit_id='u1' AND profile=?",
                                 [load_scope(acceptance_job[0][0])['profile_sha256']])
            elif fault == 'missing-build':
                store.db.execute("DELETE FROM graph_meta WHERE key='build_runs'")
            else:
                # A duplicate quarantined row must not be hidden by a trusted current extraction.
                store.db.execute("INSERT INTO extractions SELECT 'extra',unit_id,profile,raw_output,status,errors,created_at,superseded_by FROM extractions LIMIT 1")
    assert invoke(monkeypatch, acceptance_job) == 1
    assert 'FAIL:' in capsys.readouterr().out


@pytest.mark.parametrize('fault', ['cap', 'incomplete', 'unattested', 'original-hash', 'review-record', 'scope-binding'])
def test_graph_accept_keeps_run_and_c078_checks_strict(acceptance_job, monkeypatch, capsys, fault):
    paths, approvals, runs, _, fixtures, _ = acceptance_job
    if fault in ('cap', 'incomplete'):
        path = runs[0] / 'run.json'
        value = json.loads(path.read_text())
        if fault == 'cap': value['token_cap'] += 1
        else: value['state'] = 'running'
        path.write_text(json.dumps(value))
    elif fault == 'unattested':
        value = load_scope(paths[0])
        value['transport_bound_review']['invocation_bound_verified'] = False
        paths[0].write_text('```json\n' + json.dumps(value) + '\n```\n')
        approvals[0] = sha(paths[0])
    else:
        value = json.loads(fixtures.read_text())
        if fault == 'original-hash': value['cases'][0]['original_text_checks']['u0']['content_sha256'] = '0' * 64
        elif fault == 'review-record': value['cases'][0]['independent_review_record'] = ''
        else: value['scope_sha256'] = approvals[0]
        fixtures.write_text(json.dumps(value))
    assert invoke(monkeypatch, acceptance_job) == 1
    out = capsys.readouterr().out
    assert 'FAIL:' in out
    if fault == 'cap': assert 'approval/profile/cap differs' in out
    elif fault == 'incomplete': assert 'extraction is incomplete' in out
    elif fault == 'unattested': assert 'transport-bound verification required' in out
    elif fault == 'original-hash': assert 'review/check hash differs' in out
    elif fault == 'review-record': assert 'lacks original-text evidence/review' in out
    else: assert 'scope binding' in out


def test_graph_accept_skip_software_remains_pending(acceptance_job, monkeypatch, capsys):
    assert invoke(monkeypatch, acceptance_job, software=False) == 2
    assert 'PENDING: offline software' in capsys.readouterr().out


@pytest.mark.parametrize('version', ['v3', 'v4'])
def test_graph_accept_historical_profile_never_authorizes_new_extraction(retry_job, tmp_path, version):
    from knowledge_base.graph.extract import run
    old, _, old_run, _, _, reader = retry_job
    scope = load_scope(old)
    scope.update(profile_file=f'profile-{version}.json', profile_sha256=sha(PACKAGE / f'profile-{version}.json'))
    scope['transport_bound_review']['profile_sha256'] = scope['profile_sha256']
    path = tmp_path / f'{version}.md'
    path.write_text('```json\n' + json.dumps(scope) + '\n```\n')
    output = tmp_path / f'new-{version}'
    with pytest.raises(ValueError, match='historical audit only'):
        run(path, sha(path), output, reader, executor=lambda *a: pytest.fail('model dispatched'))
    assert not output.exists()
    assert verify_profile(scope, historical=True)['schema_version'] == f'fp-graph-profile/{version}'
    receipt_path = old_run / 'run.json'
    receipt = json.loads(receipt_path.read_text())
    receipt.update(approved_scope_sha256=sha(path), profile_sha256=scope['profile_sha256'])
    receipt_path.write_text(json.dumps(receipt))
    assert gate.audit_run(old_run, load_scope(path, sha(path)), sha(path))['state'] == 'complete'


@pytest.mark.parametrize('asset', ['transport.py', 'profile-v5-audit-assets.zip'])
def test_graph_accept_frozen_runtime_and_audit_archive_still_reject_changed_hashes(monkeypatch, asset):
    import knowledge_base.graph.scope as module
    original = module.sha
    monkeypatch.setattr(module, 'sha', lambda p: '0' * 64 if p.name == asset else original(p))
    with pytest.raises(ValueError, match='archive differs|profile asset changed'):
        verify_profile(dict(profile_file='profile-v5.json', profile_sha256=original(PACKAGE / 'profile-v5.json')))
