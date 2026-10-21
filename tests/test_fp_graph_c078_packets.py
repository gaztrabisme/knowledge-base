"""P6u packet admission and recovery regressions; local fake reviewers only."""
import copy
import json

import pytest

from knowledge_base.graph.store import digest, encoded
from scripts.fp import graph_c078, graph_review
from test_fp_graph import accept, extraction, setup_store
from test_fp_graph_review import fake, packets


def case_graph(tmp_path):
    store, reader = setup_store(tmp_path, 26, positive_count=13)
    for i in range(26):
        store.ingest(f'u{i}', extraction(i) if i < 13 else '{"entities":[],"relations":[]}', reader)
        store.add_scope(f'scope-{i:02}', [f'u{i}'])
    accept(store)
    scope = dict(snapshot=store.snapshot, profile_sha256=store.profile, context=store.context,
        scope_id='all', units=[dict(u, locator=json.loads(u['locator'])) for u in store.rows('SELECT * FROM units')],
        subscopes=[dict(scope_id=f'scope-{i:02}', required_units=[f'u{i}']) for i in range(26)])
    return store, reader, scope


def test_graph_c078_supported_packet_only_evidence_units_and_scope_notes(tmp_path):
    store, reader, scope = case_graph(tmp_path)
    try:
        # All supported assertions now fall in a large registered scope.
        store.db.execute("DELETE FROM scopes WHERE scope_id!='all'")
        scope['subscopes'] = []
        proposal, ps = graph_c078.propose(store, reader, scope, 'a'*64)
        assert proposal['counts']['known-present'] == 12
        for p in ps:
            if p['case']['kind'] != 'known-present':
                continue
            assert [u['unit_id'] for u in p['originals']] == [p['accepted_assertion']['unit_id']]
            assert set(p['case']['original_text_checks']) == {p['accepted_assertion']['unit_id']}
            assert len(p['scope_notes']['required_units']) == 26
            u = p['originals'][0]; a = p['accepted_assertion']
            assert u['content'][a['char_start']:a['char_end']] == a['quote']
    finally:
        store.db.close()


def test_graph_c078_prompt_cap_blocks_and_reselects_same_populations(tmp_path, monkeypatch):
    store, reader, scope = case_graph(tmp_path)
    real_original = graph_c078.original
    def large_original(store, reader, unit):
        value = real_original(store, reader, unit)
        if unit['unit_id'] == 'u0':
            value['metadata']['large_note'] = 'é'*120_000
        return value
    monkeypatch.setattr(graph_c078, 'original', large_original)
    try:
        proposal, ps = graph_c078.propose(store, reader, scope, 'a'*64, max_prompt_bytes=120_000)
        assert proposal['counts'] == {'known-present':12, 'no-support':12, 'incomplete':12}
        assert proposal['ready'] and proposal['size_blocked_cases']
        assert {'known-present','no-support'} <= {c['kind'] for c in proposal['size_blocked_cases']}
        assert all(c['status']=='blocked' and c['prompt_bytes']>120_000 for c in proposal['size_blocked_cases'])
        for p in ps:
            assert len(graph_review.json_text(graph_review.prompt(p)).encode('utf-8')) <= 120_000
            assert 'u0' not in {u['unit_id'] for u in p['originals']}
            if p['case']['kind'] != 'known-present':
                assert {u['unit_id'] for u in p['originals']} == set(p['scope_notes']['required_units'])
    finally:
        store.db.close()


def test_graph_review_prompt_reservation_and_utf8_cap_never_launches(tmp_path, monkeypatch):
    ps = packets(tmp_path)
    message = graph_review.prompt(ps[0])
    size = len(graph_review.json_text(message).encode('utf-8'))
    reserve = (size+1)//2 + 12_000 + 64_000
    assert graph_review.prompt_token_reserve(message) == reserve
    reviewers = [fake(tmp_path,'Fable'), fake(tmp_path,'Astra')]
    result = graph_review.run_review(ps, tmp_path/'reserved', reviewers, max_calls=1)
    assert result['calls'][0]['tokens_reserved'] == reserve
    def forbidden(*a, **kw):
        pytest.fail('oversized prompt launched a subprocess')
    monkeypatch.setattr(graph_review.subprocess, 'run', forbidden)
    blocked = graph_review.run_review(ps, tmp_path/'blocked', reviewers, max_prompt_bytes=size-1)
    assert blocked['state'] == 'prompt-size-stop' and blocked['calls'] == []
    assert blocked['blocked_packets'][0]['prompt_bytes'] == size
    assert blocked['decisions'] == []


@pytest.mark.parametrize('round_name', ['repair','reconciliation'])
def test_graph_review_cap_checks_actual_followup_prompt(tmp_path, round_name):
    ps = packets(tmp_path)
    size = graph_review.prompt_bytes(graph_review.prompt(ps[0]))
    reviewers = [fake(tmp_path,'Fable',invalid='once' if round_name=='repair' else False),
                 fake(tmp_path,'Astra',mode='rejected')]
    result = graph_review.run_review(ps, tmp_path/'followup', reviewers, max_prompt_bytes=size)
    assert result['state'] == 'prompt-size-stop'
    assert len(result['calls']) == (1 if round_name=='repair' else 2)
    assert result['blocked_packets'][-1]['prompt_bytes'] > size
    assert result['pending_packets'] == [ps[0]['packet_id']] and result['decisions'] == []


def test_graph_c078_small_scope_preference_and_resume_keeps_prior_absences(tmp_path):
    store, reader, scope = case_graph(tmp_path)
    try:
        # This two-unit scope sorts first by ID but must lose to one-unit scopes.
        scope['subscopes'][0]['required_units'] = ['u0','u25']
        store.db.execute("UPDATE scopes SET required_units='[\"u0\",\"u25\"]' WHERE scope_id='scope-00'")
        proposal, _ = graph_c078.propose(store, reader, scope, 'a'*64)
        assert all(len(c['required_units'])==1 for c in proposal['absence_selection']['chosen'])
        # A valid earlier selection remains the first candidate on resume.
        prior = tmp_path/'prior'; prior.mkdir()
        prior_case = copy.deepcopy(next(c for c in proposal['cases'] if c['kind']=='no-support'))
        prior_case['request']['arguments']['scope'] = 'scope-00'
        (prior/'candidates.json').write_text(json.dumps(dict(cases=[prior_case])))
        retained, _ = graph_c078.propose(store, reader, scope, 'a'*64, resume_from=prior)
        assert retained['absence_selection']['chosen'][0]['scope'] == 'scope-00'
        assert len(retained['absence_selection']['chosen'][0]['required_units']) == 2
    finally:
        store.db.close()


def test_graph_review_resume_reuses_decisions_accounts_changed_known_oversize_call(tmp_path):
    ps = packets(tmp_path, 2)
    # Use C078 packets so recovery of a resized, undecided source case is explicit.
    for p in ps:
        p['kind'] = 'c078'
    reviewers = [fake(tmp_path,'Fable'), fake(tmp_path,'Astra')]
    previous = tmp_path/'previous'
    old = graph_review.run_review(ps, previous, reviewers, max_calls=3)
    old['state'] = 'usage-stop'
    old['calls'][-1]['status'] = 'reservation-exceeded'
    (previous/'run.json').write_text(json.dumps(old))
    before = {str(p):p.read_bytes() for p in previous.rglob('*') if p.is_file()}
    changed = copy.deepcopy(ps)
    changed[1]['scope_notes'] = ['new evidence-only packet']
    result = graph_review.run_review(changed, tmp_path/'resumed', reviewers, resume_from=previous)
    assert result['state'] == 'complete'
    assert result['decisions'][0] == old['decisions'][0]
    assert result['resume']['calls_reused'] == 2
    assert result['resume']['tokens_carried'] == 450
    assert result['tokens_charged'] == 750 and len(result['calls']) == 5
    assert result['calls'][2]['reusable'] is False
    assert result['calls'][3]['packet_sha256'] == digest(encoded(changed[1]))
    assert before == {str(p):p.read_bytes() for p in previous.rglob('*') if p.is_file()}
    again = graph_review.run_review(changed, tmp_path/'again', reviewers, resume_from=tmp_path/'resumed', dry_run=True)
    assert again['resume']['calls_reused'] == 4 and again['pending_packets'] == []
