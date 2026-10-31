"""One full v5 run must pass the same real acceptance gates as the historical pair."""
import copy
import json

import pytest

from knowledge_base.graph import accept as gate
from knowledge_base.graph.build import build_runs
from knowledge_base.graph.extract import run
from knowledge_base.graph.scope import PACKAGE, load_scope, sha
from knowledge_base.graph.store import GraphStore, digest
from knowledge_base.graph.transport import input_admission
from test_fp_graph import Catalog, accept, extraction, request
from test_fp_graph_job import write_scope, success
from test_fp_graph_accept import invoke, partial_review_job


@pytest.fixture
def full_v5_job(tmp_path):
    path, profile = write_scope(tmp_path)
    scope = load_scope(path)
    scope['token_cap'] = 6_141_862
    prompt = (PACKAGE / profile['prompt_file']).read_text()
    class Reader(Catalog):
        def read(self, *, source_id, locator, revision):
            i = int(locator['chunk_id'][1:])
            self.texts[source_id] = f'method-{i} addresses problem-{i}.'
            return super().read(source_id=source_id, locator=locator, revision=revision)
    reader = Reader()
    scope['units'] = [dict(unit_id=f'u{i}', **scope['sources'][i % 17], medium='book',
        locator=dict(kind='legacy-chunk', chunk_id=f'c{i}', parent_id=f'p{i}', page_mapping='not found'),
        content_sha256=digest(f'method-{i} addresses problem-{i}.'), source_tokens=10, omissions=[])
        for i in range(26)]
    scope['input_admissions'] = {f'u{i}': input_admission(prompt, f'method-{i} addresses problem-{i}.') for i in range(26)}
    scope['subscopes'] = [dict(scope_id=f'case-{i}', required_units=[f'u{i}']) for i in range(24)]
    path.write_text('```json\n' + json.dumps(scope) + '\n```\n')
    def executor(prompt, text, profile):
        i = int(text.split()[0][7:])
        result = success(prompt, text, profile)
        result['raw_output'] = '{"entities":[],"relations":[]}' if 12 <= i < 24 else extraction(i)
        return result
    directory = tmp_path / 'run'
    run(path, sha(path), directory, reader, executor=executor)
    database = tmp_path / 'graph.duckdb'
    build_runs([path], [sha(path)], [directory], database, reader=reader)
    cases = []
    with GraphStore.writer(database) as store:
        accept(store)
        for i in range(24):
            unit = store.rows('SELECT * FROM units WHERE unit_id=?', [f'u{i}'])[0]
            if i >= 12:
                store.entity(f'method-{i}', 'Method', unit['source_id'], unit['source_revision'])
            cases.append(dict(case_id=f'case-{i}', kind='known-present' if i < 12 else 'no-support',
                expected='supported' if i < 12 else 'no-indexed-evidence-in-scope',
                request=request('coverage', topic=f'method-{i}', requirement='application', predicate='APPLIED_TO',
                                scope=f'case-{i}', snapshot=store.snapshot),
                original_text_checks={f'u{i}':dict(content_sha256=unit['content_sha256'], review_record='synthetic text check')},
                independent_review_record='synthetic independent checker'))
    for i in range(12, 24):
        c = copy.deepcopy(cases[i])
        c.update(case_id=f'incomplete-{i}', kind='incomplete', expected='unknown', base_case_id=f'case-{i}',
                 ledger_overrides={f'u{i}':'pending'})
        cases.append(c)
    fixtures = tmp_path / 'fixtures.json'
    fixtures.write_text(json.dumps(dict(scope_sha256=sha(path), label_author='synthetic author',
                                        independent_checker='synthetic checker', cases=cases)))
    job = [path], [sha(path)], [directory], database, fixtures, reader
    partial_review_job(job)
    return job


def test_graph_accept_full_v5_single_run_and_default_approval(full_v5_job, monkeypatch, capsys, tmp_path):
    assert invoke(monkeypatch, full_v5_job) == 0
    out = capsys.readouterr().out
    for text in ('36 independently labeled', 'scoped semantic review', 'trusted exact quotes reopened', 'exact build scope/run binding'):
        assert text in out
    paths, hashes, directories, database, fixtures, _ = full_v5_job
    approval = tmp_path / 'approval.json'
    approval.write_text(json.dumps(dict(scope_file=str(paths[0]), approved_scope=hashes[0],
                                        approved_by='synthetic coordinator', reason='synthetic data loss')))
    for name, value in dict(DEFAULT_SCOPE=paths[0], DEFAULT_APPROVAL=approval,
                            DEFAULT_RUN=directories[0], DEFAULT_DATABASE=database, DEFAULT_FIXTURES=fixtures).items():
        monkeypatch.setattr(gate, name, value)
    # invoke installs the read-only catalog shim and outer-test software gate.
    # Remove explicit args to exercise the exact default-input branch.
    original_main = gate.main
    def defaults():
        monkeypatch.setattr('sys.argv', ['accept'])
        return original_main()
    monkeypatch.setattr(gate, 'main', defaults)
    assert invoke(monkeypatch, full_v5_job) == 0
    approval.write_text(approval.read_text().replace(hashes[0], '0' * 64))
    assert invoke(monkeypatch, full_v5_job) == 1


@pytest.mark.parametrize('fault', ['missing-unit', 'cap', 'build-binding', 'quote', 'fixture', 'review'])
def test_graph_accept_single_run_has_no_gate_bypass(full_v5_job, monkeypatch, capsys, fault):
    paths, hashes, directories, database, fixtures, _ = full_v5_job
    if fault in ('missing-unit', 'cap'):
        receipt = directories[0] / 'run.json'
        data = json.loads(receipt.read_text())
        if fault == 'missing-unit': data['units'].pop()
        else: data['token_cap'] += 1
        receipt.write_text(json.dumps(data))
    elif fault in ('build-binding', 'quote', 'review'):
        with GraphStore.writer(database) as store:
            if fault == 'build-binding':
                store.db.execute("DELETE FROM graph_meta WHERE key='build_runs'")
            elif fault == 'quote':
                store.db.execute("UPDATE assertions SET quote='fabricated' WHERE semantic_state='accepted'")
            else:
                store.db.execute("DELETE FROM reviews WHERE assertion_id IN (SELECT id FROM assertions WHERE unit_id='u0')")
    else:
        data = json.loads(fixtures.read_text()); data['cases'].pop()
        fixtures.write_text(json.dumps(data))
    assert invoke(monkeypatch, full_v5_job) == 1
    assert 'FAIL:' in capsys.readouterr().out
