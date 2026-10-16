"""Offline graph boundary tests. No extraction or other model subprocesses."""
import copy
import json
import os
from pathlib import Path
import subprocess

import pytest

from knowledge_base.graph.store import GraphStore, digest
from knowledge_base.graph.tools import GraphTools

ROOT = Path(__file__).resolve().parents[1]
CONTEXT = {'owner_scope': 'gary', 'project_scope': 'fp', 'privacy_scope': 'owner-private'}


class Catalog:
    """Contract-faithful frozen catalog; tests also exercise the real catalog separately."""
    def __init__(self):
        self.texts = {}

    def read(self, *, source_id, locator, revision):
        text = self.texts[source_id]
        sha = digest(text)
        mapping = dict(source_id=source_id, source_revision=revision, source_hash='a' * 64,
                       privacy_scope='owner-private', producing_revision='fixture/v1',
                       returned_text_hash=sha, locator=locator)
        meta = dict(schema_version='mind-read/v1', read_id='fixture', backend_availability='ready',
                    source_snapshot='fixture-source/v1', index_snapshot=None, graph_snapshot=None,
                    privacy_scope='owner-private', sources=[mapping], legacy_character_truncation=False,
                    budget_truncation=False, omitted_count=0, cursor=None, errors=[], budget=None)
        return dict(schema_version='mind/evidence-read@1', evidence_id=source_id,
                    **{k: mapping[k] for k in ['source_id','source_revision','source_hash','privacy_scope']},
                    selected_snapshot=meta['source_snapshot'], producing_revision='fixture/v1', locator=locator,
                    content=text, content_sha256=sha, derivation='original', verification='exact',
                    annotations=[], metadata=meta)


def extraction(i=0, quote=None, edge='APPLIED_TO'):
    return json.dumps({'entities': [{'name': f'method-{i}', 'type': 'Method'},
                                    {'name': f'problem-{i}', 'type': 'Problem'}],
                       'relations': [dict(src_name=f'method-{i}', src_type='Method', edge_type=edge,
                                          dst_name=f'problem-{i}', dst_type='Problem',
                                          evidence=quote or f'method-{i} addresses problem-{i}.')]})


def setup_store(tmp_path, count=1, positive_count=None):
    reader = Catalog()
    store = GraphStore(tmp_path / 'graph.duckdb', create=True, snapshot='test/v1', profile='test-profile/v1', context=CONTEXT)
    for i in range(count):
        sid = f'book:fixture-{i}'
        text = f'method-{i} addresses problem-{i}. No other application is stated.'
        if positive_count is not None and i >= positive_count:
            text = f'This unit names method-{i} and problem-{i} separately. It states no application relationship.'
        reader.texts[sid] = text
        store.add_unit(dict(unit_id=f'u{i}', source_id=sid, source_revision='sha256:' + 'a' * 64,
                            locator=dict(kind='legacy-chunk', chunk_id=f'c{i}', parent_id=f'p{i}', page_mapping='not found'),
                            content_sha256=digest(text)), reader)
    store.add_scope('all', [f'u{i}' for i in range(count)])
    return store, reader


def request(op, **arguments):
    return dict(schema_version='mind-tool-request/v1', operation=op, arguments=arguments, context=CONTEXT.copy())


def accept(store):
    for row in store.rows('SELECT id FROM assertions'):
        store.review(row['id'], reviewer='offline fixture label', verdict='accepted', rationale='Fixture text explicitly states this application.',
                     conditions='', negated=False, applicability='fixture/v1 only')


def test_invalid_raw_quarantined_and_exact_is_separate_from_semantics(tmp_path):
    store, reader = setup_store(tmp_path, 4)
    try:
        for i, raw in enumerate(['{bad', extraction(1, quote='altered quote'), extraction(2), extraction(3, edge='IMPROVES_ON')]):
            store.ingest(f'u{i}', raw, reader)
        assert store.db.execute('SELECT count(*) FROM extractions').fetchone()[0] == 4
        assert store.db.execute('SELECT count(*) FROM trusted_assertions').fetchone()[0] == 0
        assert store.db.execute("SELECT count(*) FROM extractions WHERE status='quarantined'").fetchone()[0] == 2
        accept(store)
        assert store.check_quotes(reader) == 1
        assert json.loads(store.rows("SELECT omissions FROM units WHERE unit_id='u3'")[0]['omissions'])
        with pytest.raises(ValueError, match='immutable'):
            store.ingest('u2', extraction(2), reader)
    finally:
        store.db.close()


def test_c078_twelve_present_twelve_no_indexed_support_twelve_incomplete(tmp_path):
    store, reader = setup_store(tmp_path, 24, positive_count=12)
    try:
        for i in range(24):
            store.ingest(f'u{i}', extraction(i) if i < 12 else '{"entities":[],"relations":[]}', reader)
            store.add_scope(f'scope-{i}', [f'u{i}'])
        accept(store)
        tools = GraphTools(store, reader)
        for i in range(24):
            if i >= 12:
                store.entity(f'method-{i}', 'Method', f'book:fixture-{i}', 'fixture/v1')
            result = tools.call(request('coverage', topic=f'method-{i}', requirement='application', predicate='APPLIED_TO', scope=f'scope-{i}', snapshot='test/v1'))
            assert result['data']['conclusion'] == ('supported' if i < 12 else 'no-indexed-evidence-in-scope')
        # Each independent required-state fault prevents an absence conclusion.
        faults = ['missing','locked','failed','skipped','truncated','pending'] * 2
        for i, state in enumerate(faults, 12):
            store.db.execute('UPDATE units SET state=? WHERE unit_id=?', [state, f'u{i}'])
            result = tools.call(request('coverage', topic=f'method-{i}', requirement='application', predicate='APPLIED_TO', scope=f'scope-{i}', snapshot='test/v1'))
            assert result['data']['conclusion'] == 'unknown'
        assert store.check_quotes(reader) == 12
    finally:
        store.db.close()


def test_contracts_direction_snapshot_privacy_paging_and_unknown(tmp_path):
    store, reader = setup_store(tmp_path, 3)
    try:
        for i in range(3):
            store.ingest(f'u{i}', extraction(i), reader)
        accept(store)
        tools = GraphTools(store, reader, page_size=1)
        m = store.rows("SELECT node_id FROM canonical_nodes WHERE canonical_name='method-0'")[0]['node_id']
        p = store.rows("SELECT node_id FROM canonical_nodes WHERE canonical_name='problem-0'")[0]['node_id']
        requests = [request('graph_subgraph', entity_id=m, predicates=['APPLIED_TO'], direction='out'),
                    request('graph_evidence', entity_id=m, revision='test/v1'),
                    request('graph_who_tried', method_ids=[m], problem_ids=[p], predicate='APPLIED_TO', direction='out', scope='all'),
                    request('coverage', topic=m, requirement='application', predicate='APPLIED_TO', scope='all', snapshot='test/v1'),
                    request('coverage_gaps', requirement_set_id='reqs', scope='all', snapshot='test/v1')]
        store.db.execute('INSERT INTO requirements VALUES (?,?,?,?)', ['reqs','req1','unresolved','USES'])
        for req in requests:
            response = tools.call(req)
            assert response['metadata']['errors'] == []
            # The installed schema validator runs in a different local interpreter;
            # this subprocess is an offline schema check, never a model command.
            for direction, value in [('request', req), ('response', response)]:
                path = tmp_path / 'contract.json'
                path.write_text(json.dumps(value))
                proc = subprocess.run([os.environ.get('FP_CONTRACT_PYTHON', 'python3'), str(ROOT / 'scripts/fp/validate_contracts.py'),
                                       '--schema', direction + '.' + req['operation'], '--instance', str(path)], capture_output=True, text=True)
                assert proc.returncode == 0, proc.stderr
        assert tools.call(request('graph_subgraph', entity_id=m, predicates=['APPLIED_TO'], direction='in'))['data'] == []
        assert tools.call(request('graph_who_tried', method_ids=['missing'], problem_ids=[p], predicate='APPLIED_TO', direction='out', scope='all'))['data']['absence_state'] == 'unknown'
        bad = copy.deepcopy(requests[0]); bad['context']['owner_scope'] = 'other'
        assert tools.call(bad)['metadata']['errors'][0]['code'] == 'permission'
        assert tools.call(request('graph_evidence', entity_id=m, revision='stale'))['metadata']['errors'][0]['code'] == 'revision_conflict'
        # More than one supported relation on the same entity, preserving explicit cap disclosure.
        store.db.execute('UPDATE assertions SET subject=?', [m])
        first = tools.call(requests[0]); assert len(first['data']) == 1
        assert first['metadata']['omitted_count'] == 2 and first['metadata']['cursor']
        follow = copy.deepcopy(requests[0]); follow['arguments']['cursor'] = first['metadata']['cursor']
        assert tools.call(follow)['data'][0]['id'] != first['data'][0]['id']
        follow['arguments']['direction'] = 'in'
        assert tools.call(follow)['metadata']['errors'][0]['code'] == 'validation'
        follow['arguments']['direction'] = 'out'
        store.db.execute('UPDATE assertions SET conditions=?', ['changed after cursor'])
        assert tools.call(follow)['metadata']['errors'][0]['code'] == 'validation'
    finally:
        store.db.close()


def test_identifier_first_resolution_does_not_merge_ambiguous_names(tmp_path):
    store, reader = setup_store(tmp_path)
    try:
        a = store.entity('Adam', 'Method', 'optimizers', 'v1', external_id='adam:2014')
        assert a == store.entity('ADAM', 'Method', 'optimizers', 'v1', external_id='adam:2014')
        b = store.entity('Adam', 'Method', 'optimizers', 'v2', external_id='adam:2014')
        assert a != b
        assert len(store.candidates('Adam', 'Method', 'optimizers')) == 2
        store.resolution(a, b, 'merge', 'fixture reviewer', 'Explicit version equivalence for fixture')
        assert store.resolve(a) == b
        with pytest.raises(ValueError):
            store.resolution(b, a, 'merge', 'fixture reviewer', 'cycle')
        store.resolution(a, b, 'split', 'fixture reviewer', 'Undo fixture equivalence')
        assert store.resolve(a) == a
    finally:
        store.db.close()


def test_reader_does_not_create_missing_database(tmp_path):
    p = tmp_path / 'missing.duckdb'
    with pytest.raises(Exception):
        GraphStore(p)
    assert not p.exists()


def test_real_catalog_locator_and_revision_open_without_services(tmp_path):
    from knowledge_base.evidence import EvidenceReader, default_data_dir
    if not (default_data_dir() / 'catalog.sqlite').exists():
        pytest.skip('real catalog snapshot is supplied by coordinator')
    with EvidenceReader() as reader:
        row = reader.db.execute("SELECT chunk_id FROM chunks WHERE source_id='book:lbdl' AND role='parent' ORDER BY chunk_id LIMIT 1").fetchone()
        assert row is not None
        ev = reader.read(chunk_id=row[0])
        with GraphStore(tmp_path / 'real-catalog.duckdb', create=True, snapshot='catalog-probe/v1', profile='test', context=CONTEXT) as store:
            unit = dict(unit_id='catalog-probe', source_id=ev['source_id'], source_revision=ev['source_revision'],
                        locator=ev['locator'], content_sha256=ev['content_sha256'])
            store.add_unit(unit, reader)
            store.add_scope('probe', ['catalog-probe'])
            store.ingest('catalog-probe', '{"entities":[],"relations":[]}', reader)
            result = GraphTools(store, reader).call(request('coverage',topic='unresolved',requirement='application',predicate='APPLIED_TO',scope='probe',snapshot='catalog-probe/v1'))
            assert result['data']['conclusion'] == 'unknown'
            assert result['data']['certificate']['processing']['completed']['value'] == 1
            wrong = dict(unit,unit_id='stale',source_revision='sha256:' + '0' * 64)
            with pytest.raises(ValueError, match='revision'):
                store.add_unit(wrong, reader)


def test_fuzzy_match_context_omission_and_unreviewed_evidence_never_prove_absence(tmp_path):
    store, reader = setup_store(tmp_path)
    try:
        store.ingest('u0', extraction(0), reader)
        tools = GraphTools(store, reader)
        req = request('coverage',topic='method-0',requirement='application',predicate='APPLIED_TO',scope='all',snapshot='test/v1')
        assert tools.call(req)['data']['conclusion'] == 'unknown'
        accept(store)
        store.db.execute("UPDATE assertions SET verification='fuzzy'")
        # An accepted fuzzy assertion must not establish positive support or absence.
        assert tools.call(req)['data']['conclusion'] == 'unknown'
        store.db.execute("UPDATE assertions SET verification='exact',negated=true")
        assert tools.call(req)['data']['conclusion'] == 'no-indexed-evidence-in-scope'
        store.db.execute("UPDATE units SET omissions='[\"missing image modality\"]'")
        assert tools.call(req)['data']['conclusion'] == 'unknown'
        assert tools.call(request('coverage',topic='method-0',requirement='application',scope='all',snapshot='test/v1'))['data']['conclusion'] == 'unknown'
        bad = copy.deepcopy(req); bad['arguments']['surprise'] = 'extra'
        assert tools.call(bad)['metadata']['errors'][0]['code'] == 'validation'
    finally:
        store.db.close()


def test_source_fixture_gate_requires_every_original_and_independent_labels(tmp_path):
    from knowledge_base.graph.accept import c078, validate_live_contracts
    store, reader = setup_store(tmp_path, 24, positive_count=12)
    try:
        cases = []
        for i in range(24):
            store.ingest(f'u{i}', extraction(i) if i < 12 else '{"entities":[],"relations":[]}', reader)
            if i >= 12:
                store.entity(f'method-{i}', 'Method', f'book:fixture-{i}', 'fixture/v1')
            store.add_scope(f'scope-{i}', [f'u{i}'])
            u = store.rows('SELECT content_sha256 FROM units WHERE unit_id=?', [f'u{i}'])[0]
            cases.append(dict(case_id=f'case-{i}', kind='known-present' if i<12 else 'no-support',
                              expected='supported' if i<12 else 'no-indexed-evidence-in-scope',
                              request=request('coverage',topic=f'method-{i}',requirement='application',predicate='APPLIED_TO',scope=f'scope-{i}',snapshot='test/v1'),
                              original_text_checks={f'u{i}':dict(content_sha256=u['content_sha256'],review_record='synthetic fixture source check')},
                              independent_review_record='synthetic fixture label record'))
        for i in range(12,24):
            probe = copy.deepcopy(cases[i])
            probe.update(case_id=f'incomplete-{i}',kind='incomplete',expected='unknown',base_case_id=f'case-{i}',ledger_overrides={f'u{i}':'pending'})
            cases.append(probe)
        accept(store)
        path = tmp_path/'c078.json'
        data = dict(scope_sha256='a'*64,label_author='fixture author',independent_checker='fixture checker',cases=cases)
        path.write_text(json.dumps(data))
        assert c078(path,GraphTools(store,reader),'a'*64) == 36
        assert validate_live_contracts(store,reader,dict(context=CONTEXT,scope_id='all')) == 22
        data['cases'][12]['original_text_checks'] = {}
        path.write_text(json.dumps(data))
        with pytest.raises(ValueError,match='lacks|every'):
            c078(path,GraphTools(store,reader),'a'*64)
    finally:
        store.db.close()
