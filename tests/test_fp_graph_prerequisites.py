"""C078 prerequisite selection and exact assertion review; no model calls."""
import copy
import json
import sys

import pytest

from test_fp_graph_review import fixture_graph, fake
from knowledge_base.graph.accept import c078_result
from knowledge_base.graph.tools import GraphTools
from scripts.fp import graph_c078, graph_review


def test_graph_c078_prefers_clean_scopes_then_fewer_pending_assertions(tmp_path):
    store, reader, scope = fixture_graph(tmp_path)
    try:
        store.db.execute("UPDATE units SET omissions='[\"unmapped endpoint\"]' WHERE unit_id='u12'")
        store.db.execute("UPDATE assertions SET semantic_state='pending'")
        before = store.rows('SELECT * FROM units ORDER BY unit_id')
        proposal, packets = graph_c078.propose(store, reader, scope, 'a'*64)
        chosen = proposal['absence_selection']['chosen']
        assert len(chosen) == 12
        assert [c['pending_assertion_count'] for c in chosen] == [0]*11 + [1]
        assert all('u12' not in c['required_units'] for c in chosen)
        assert chosen[-1]['scope'] == 'scope-00'
        assert all(c['reason'] for c in chosen)
        report = proposal['absence_selection']
        assert report['certifiable_after_review_candidates'] == 23
        assert sum(r['clean_candidates'] for r in report['by_book_predicate']) == 23
        assert len([p for p in packets if p['case']['kind']=='incomplete']) == 12
        # Preference never grants a label or removes the pending-review omission.
        last = next(p for p in packets if p['packet_id']==chosen[-1]['case_id'])
        assert last['case']['case_result']['conclusion'] == 'unknown'
        assert '1 assertions await semantic review' in last['processing_certificate']['omissions']
        assert store.rows('SELECT * FROM units ORDER BY unit_id') == before
    finally:
        store.db.close()


@pytest.mark.parametrize('gap', ['unmapped entity type Module',
    'relation requires ontology/structural review: CITES', 'extra unit omission', 'failed'])
def test_graph_c078_shortfall_never_filled_with_uncertifiable_cases(tmp_path, gap):
    store, reader, scope = fixture_graph(tmp_path)
    try:
        if gap == 'failed':
            store.db.execute("UPDATE units SET state='failed'")
        else:
            store.db.execute('UPDATE units SET omissions=?', [json.dumps([gap])])
        proposal, _ = graph_c078.propose(store, reader, scope, 'a'*64)
        assert proposal['counts']['no-support'] == proposal['counts']['incomplete'] == 0
        assert proposal['shortfalls'] == {'no-support':12, 'incomplete':12}
        assert proposal['absence_selection']['certifiable_after_review_candidates'] == 0
        assert proposal['absence_selection']['shortfall'] == 12
        assert proposal['absence_selection']['excluded'] and not proposal['ready']
        # The existing certificate still returns unknown for the rejected scope.
        probe = dict(kind='no-support', request=proposal['cases'][0]['request'],
                     original_text_checks={'u0':{}})
        probe['request'] = copy.deepcopy(probe['request'])
        probe['request']['arguments']['topic'] = store.rows("SELECT subject FROM assertions WHERE unit_id='u1'")[0]['subject']
        assert c078_result(GraphTools(store,reader),probe)['data']['conclusion']=='unknown'
    finally:
        store.db.close()


def test_graph_c078_prerequisites_are_exact_deduplicated_and_measured(tmp_path):
    store, reader, scope = fixture_graph(tmp_path)
    try:
        store.db.execute("UPDATE assertions SET semantic_state='pending'")
        store.db.execute("UPDATE units SET omissions='[\"unmapped endpoint\"]' WHERE CAST(substr(unit_id,2) AS INTEGER)>=12")
        # Two frozen scopes require u0; each incomplete probe also repeats its base.
        scope['subscopes'][1]['required_units'] = ['u0','u1']
        store.db.execute("UPDATE scopes SET required_units='[\"u0\",\"u1\"]' WHERE scope_id='scope-01'")
        proposal, _ = graph_c078.propose(store,reader,scope,'a'*64)
        result = graph_c078.review_prerequisites(store,proposal)
        expected = sorted(r['id'] for r in store.rows("SELECT id FROM assertions WHERE semantic_state='pending'"))
        assert result['assertion_ids'] == expected
        assert result['assertion_count'] == 12
        assert result['estimate']['tokens_per_reviewer_call'] == 33_000
        assert result['estimate']['initial_calls'] == 24
        assert result['estimate']['estimated_initial_tokens'] == 792_000
        assert all(r['case_ids'] for r in result['assertions'])
        assert any(len(r['case_ids'])==4 for r in result['assertions'])
        selected = graph_review.assertion_packets(store,reader,assertions=result['assertion_ids'])
        assert [p['packet_id'] for p in selected] == expected
    finally:
        store.db.close()


def test_graph_c078_eleven_certifiable_candidates_report_one_shortfall(tmp_path):
    store, reader, scope = fixture_graph(tmp_path)
    try:
        store.db.execute("UPDATE units SET omissions='[\"unmapped endpoint\"]' WHERE CAST(substr(unit_id,2) AS INTEGER)>=11")
        proposal, packets = graph_c078.propose(store,reader,scope,'a'*64)
        assert proposal['counts'] == {'known-present':12,'no-support':11,'incomplete':11}
        assert proposal['shortfalls'] == {'no-support':1,'incomplete':1}
        assert proposal['absence_selection']['certifiable_after_review_candidates'] == 11
        assert proposal['absence_selection']['shortfall'] == 1
        result = graph_c078.run_fixtures(proposal,packets,tmp_path/'stop',
            [graph_review.Reviewer('Fable',['must-not-run']),graph_review.Reviewer('Astra',['must-not-run'])],
            store,reader,'a'*64)
        assert result['state'] == 'prerequisite-stop'
        assert not (tmp_path/'stop'/'fixtures.json').exists()
    finally:
        store.db.close()


@pytest.mark.parametrize('bad', ['missing','duplicate','accepted','quarantined'])
def test_graph_review_explicit_ids_fail_closed_before_packets(tmp_path, bad):
    store, reader, _ = fixture_graph(tmp_path)
    try:
        store.db.execute("UPDATE assertions SET semantic_state='pending'")
        aid = store.rows('SELECT id FROM assertions ORDER BY id')[0]['id']
        ids = [aid]
        if bad=='missing': ids.append('does-not-exist')
        elif bad=='duplicate': ids.append(aid)
        elif bad=='accepted': store.db.execute("UPDATE assertions SET semantic_state='accepted' WHERE id=?",[aid])
        else: store.db.execute("UPDATE extractions SET status='quarantined' WHERE extraction_id=(SELECT extraction_id FROM assertions WHERE id=?)",[aid])
        with pytest.raises(ValueError): graph_review.assertion_packets(store,reader,assertions=ids)
        with pytest.raises(ValueError): graph_review.assertion_packets(store,reader,assertions=[],select=0)
    finally:
        store.db.close()


@pytest.mark.parametrize('dry_run,budget,expected_calls', [(True,100,0),(False,100,2),(False,1,1)])
def test_graph_review_assertions_cli_exact_list_protocol_and_budgets(tmp_path, monkeypatch, dry_run, budget, expected_calls):
    store, reader, scope = fixture_graph(tmp_path)
    try:
        store.db.execute("UPDATE assertions SET semantic_state='pending'")
        ids = [r['id'] for r in store.rows('SELECT id FROM assertions ORDER BY id DESC LIMIT 1')]
        path = tmp_path/'assertions.json'; path.write_text(json.dumps(ids))
        reviewers = [fake(tmp_path,'Fable'),fake(tmp_path,'Astra')]
        monkeypatch.setattr(graph_review,'GraphStore',lambda _:store)
        monkeypatch.setattr(graph_review,'EvidenceReader',lambda _:reader)
        monkeypatch.setattr(graph_review,'load_scopes',lambda *_:scope)
        # Preserve the fixture connection; the CLI itself opens the graph read-only.
        monkeypatch.setattr(type(store),'__exit__',lambda *_:None)
        monkeypatch.setattr(type(reader),'__enter__',lambda s:s,raising=False)
        monkeypatch.setattr(type(reader),'__exit__',lambda *_:None,raising=False)
        monkeypatch.setattr(graph_review,'reviewers_from',lambda _:reviewers)
        out = tmp_path/'cli'
        argv = ['graph_review.py','--database',str(store.path),'--scope','frozen',
                '--approved-scope','a'*64,'--output',str(out),'--assertions',str(path),'--max-calls',str(budget)]
        if dry_run:
            argv.append('--dry-run')
            monkeypatch.setattr(graph_review.subprocess,'run',lambda *a,**k:pytest.fail('dry run launched subprocess'))
        monkeypatch.setattr(sys,'argv',argv)
        assert graph_review.main() == (2 if budget==1 and not dry_run else 0)
        run = json.loads((out/'run.json').read_text())
        selection = json.loads((out/'selection.json').read_text())
        assert selection['packet_ids'] == ids
        assert selection['strategy'] == 'assertions'
        assert len(run['calls']) == expected_calls
        assert store.rows('SELECT count(*) AS n FROM reviews') == [{'n':12}]
        assert len(run['decisions']) == (0 if budget==1 or dry_run else 1)
    finally:
        store.db.close()


def test_graph_review_assertions_manifest_scope_binding_and_empty_list(tmp_path):
    store, reader, scope = fixture_graph(tmp_path)
    try:
        proposal, _ = graph_c078.propose(store,reader,scope,'a'*64)
        manifest = graph_c078.review_prerequisites(store,proposal)
        path = tmp_path/'prerequisites.json'; path.write_text(json.dumps(manifest))
        assert graph_review.load_assertions(path,store,'a'*64) == []
        assert graph_review.assertion_packets(store,reader,assertions=[]) == []
        changed = copy.deepcopy(manifest); changed['scope_sha256s'] = ['b'*64]
        path.write_text(json.dumps(changed))
        with pytest.raises(ValueError,match='binding'):
            graph_review.load_assertions(path,store,'a'*64)
    finally:
        store.db.close()
