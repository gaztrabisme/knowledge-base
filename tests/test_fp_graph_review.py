"""Reviewer protocol tests use local Python processes, never a model CLI."""
import copy
import json
from pathlib import Path
import sys

import pytest

from test_fp_graph import setup_store, extraction, accept
from knowledge_base.graph.accept import c078
from knowledge_base.graph.store import digest, encoded
from knowledge_base.graph.tools import GraphTools
from scripts.fp.graph_review import assertion_packets, run_review, Reviewer, prompt, prompt_token_reserve
from scripts.fp.graph_c078 import propose, run_fixtures
from test_fp_graph_retry import retry_job


def fake(tmp_path, name, mode='accepted', invalid=False, unknown=False, invalid_packet=None, invalid_round=None):
    script = tmp_path / (name + '.py')
    script.write_text('''import json,sys
p=json.load(sys.stdin)
packet=p['packet']
verdict=MODE
if MODE=='reconcile': verdict='rejected' if p['round']=='initial' else 'accepted'
review=dict(packet_id=packet['packet_id'],packet_sha256=p['packet_sha256'],verdict=verdict,
 rationale='Checked the complete original text.',conditions='',negated=False,applicability=packet['originals'][0]['source_revision'],
 evidence=[dict(unit_id=u['unit_id'],content_sha256=u['content_sha256'],char_start=0,
 char_end=len(u['content']),quote=u['content'],assessment='checked') for u in packet['originals']])
if INVALID and (INVALID not in ('once','schema-once') or 'validation_error' not in p) and (not BAD_PACKET or packet['packet_id']==BAD_PACKET) and (not BAD_ROUND or p['round']==BAD_ROUND):
 if INVALID=='schema-once': review['negated']='false'
 else: review['applicability']='unreviewed; source revision '+review['applicability']
result=dict(review=review)
if not UNKNOWN: result['usage']=dict(input_tokens=100,output_tokens=50)
print(json.dumps(result))
'''.replace('MODE', repr(mode)).replace('INVALID', repr(invalid)).replace('UNKNOWN', repr(unknown)).replace('BAD_PACKET', repr(invalid_packet)).replace('BAD_ROUND', repr(invalid_round)))
    return Reviewer(name, [sys.executable, str(script)])


def packets(tmp_path, count=1):
    store, reader = setup_store(tmp_path, count)
    try:
        for i in range(count):
            store.ingest(f'u{i}', extraction(i), reader)
        return assertion_packets(store, reader)
    finally:
        store.db.close()


def test_graph_review_agreement_packets_and_cli_format(tmp_path):
    ps = packets(tmp_path)
    assert ps[0]['originals'][0]['content'][ps[0]['assertion']['char_start']:ps[0]['assertion']['char_end']] == ps[0]['assertion']['quote']
    out = tmp_path/'out'
    result = run_review(ps, out, [fake(tmp_path,'Fable'),fake(tmp_path,'Astra')])
    assert result['state'] == 'complete' and len(result['calls']) == 2
    rows = json.loads((out/'reviews.json').read_text())
    assert len(rows) == 1 and rows[0]['verdict'] == 'accepted'
    assert 'Fable' in rows[0]['reviewer'] and 'Astra' in rows[0]['reviewer']
    assert 'Evidence' in rows[0]['rationale']
    assert all(c['tokens_charged'] == 150 for c in result['calls'])
    # The generated rows are accepted by the authoritative writer without translation.
    path = tmp_path/'applied'; path.mkdir()
    store, reader = setup_store(path)
    try:
        store.ingest('u0',extraction(),reader)
        for row in rows: store.review(**row)
        assert store.check_quotes(reader) == 1
    finally: store.db.close()
    with pytest.raises(FileExistsError): run_review(ps,out,[fake(tmp_path,'new1'),fake(tmp_path,'new2')])


@pytest.mark.parametrize('second,expected', [('reconcile','accepted'),('rejected','rejected')])
def test_graph_review_one_reconciliation_then_reject(tmp_path, second, expected):
    out = tmp_path/'out'
    result = run_review(packets(tmp_path),out,[fake(tmp_path,'Fable'),fake(tmp_path,'Astra',second)])
    assert len(result['calls']) == 4
    assert json.loads((out/'reviews.json').read_text())[0]['verdict'] == expected
    ledger=json.loads((out/'disagreements.json').read_text())
    assert len(ledger) == 1 and ledger[0]['final_verdict'] == expected
    initial=[json.loads((out/c['prompt_file']).read_text()) for c in result['calls'][:2]]
    assert initial[0] == initial[1] and 'prior_reviews' not in initial[0]
    rec=[json.loads((out/c['prompt_file']).read_text()) for c in result['calls'][2:]]
    assert rec[0] == rec[1] and len(rec[0]['prior_reviews']) == 2


@pytest.mark.parametrize('kwargs', [dict(max_calls=1),dict(max_tokens='one-reserve')])
def test_graph_review_budget_stop_keeps_partial_untrusted(tmp_path,kwargs):
    out=tmp_path/'out'
    ps=packets(tmp_path)
    if kwargs.get('max_tokens')=='one-reserve': kwargs=dict(max_tokens=prompt_token_reserve(prompt(ps[0])))
    result=run_review(ps,out,[fake(tmp_path,'Fable'),fake(tmp_path,'Astra')],**kwargs)
    assert result['state'] == 'budget-stop' and len(result['calls']) == 1
    assert json.loads((out/'reviews.json').read_text()) == []
    assert result['pending_packets']


def test_graph_review_unknown_usage_stops_without_repair(tmp_path):
    out=tmp_path/'out'
    result=run_review(packets(tmp_path),out,[fake(tmp_path,'Fable',invalid=True,unknown=True),fake(tmp_path,'Astra')])
    assert result['state'] == 'usage-stop' and len(result['calls']) == 1
    assert json.loads((out/'reviews.json').read_text()) == []
    assert (out/result['calls'][0]['stdout_file']).is_file()
    assert result['calls'][0]['tokens_charged'] == result['calls'][0]['tokens_reserved']


@pytest.mark.parametrize('invalid', ['once','schema-once'])
def test_graph_review_invalid_then_valid_one_blind_repair(tmp_path,invalid):
    ps=packets(tmp_path)
    out=tmp_path/'out'
    result=run_review(ps,out,[fake(tmp_path,'Fable',invalid=invalid),fake(tmp_path,'Astra')])
    assert result['state']=='complete' and len(result['calls'])==3
    assert result['tokens_charged']==450
    assert result['decisions'][0]['verdict']=='accepted'
    first,repair,peer=result['calls']
    assert first['status']=='invalid-review' and repair['repair_of']==first['ordinal']
    assert repair['reviewer']==first['reviewer']
    original=json.loads((out/first['prompt_file']).read_text())
    fixed=json.loads((out/repair['prompt_file']).read_text())
    assert fixed.pop('validation_error')==first['error']
    assert fixed==original and 'prior_reviews' not in fixed
    assert json.loads((out/peer['prompt_file']).read_text())==original
    assert all((out/c['stdout_file']).is_file() for c in result['calls'])


def test_graph_review_invalid_reconciliation_repairs_once_then_continues(tmp_path):
    ps=packets(tmp_path,2)
    out=tmp_path/'out'
    result=run_review(ps,out,[fake(tmp_path,'Fable'),fake(tmp_path,'Astra','reconcile',invalid=True,
                      invalid_packet=ps[0]['packet_id'],invalid_round='reconciliation')])
    assert result['state']=='complete' and len(result['calls'])==9
    assert result['decisions'][0]['status']=='invalid-review'
    assert result['decisions'][1]['verdict']=='accepted'
    first,repair=result['calls'][3:5]
    assert first['round']=='reconciliation' and repair['repair_of']==first['ordinal']
    original=json.loads((out/first['prompt_file']).read_text())
    repaired=json.loads((out/repair['prompt_file']).read_text())
    assert repaired.pop('validation_error')==first['error'] and repaired==original


def test_graph_review_transport_failure_stops_without_repair(tmp_path):
    reviewers=[Reviewer('Fable',[sys.executable,'-c','import sys;sys.exit(7)']),fake(tmp_path,'Astra')]
    result=run_review(packets(tmp_path),tmp_path/'out',reviewers)
    assert result['state']=='reviewer-error-stop' and len(result['calls'])==1
    assert result['decisions']==[]
    assert result['calls'][0]['tokens_charged']==result['calls'][0]['tokens_reserved']


def test_graph_review_invalid_twice_rejects_and_continues(tmp_path):
    ps=packets(tmp_path,2)
    out=tmp_path/'out'
    result=run_review(ps,out,[fake(tmp_path,'Fable',invalid=True,invalid_packet=ps[0]['packet_id']),fake(tmp_path,'Astra')])
    assert result['state']=='complete' and len(result['calls'])==4
    bad,good=result['decisions']
    assert bad['status']=='invalid-review' and bad['verdict']=='rejected'
    assert bad['invalid_calls']==[1,2] and good['verdict']=='accepted'
    assert result['pending_packets']==[] and result['tokens_charged']==600
    rows=json.loads((out/'reviews.json').read_text())
    assert [r['verdict'] for r in rows]==['rejected','accepted']
    path=tmp_path/'applied'; path.mkdir()
    store,reader=setup_store(path,2)
    try:
        for i in range(2): store.ingest(f'u{i}',extraction(i),reader)
        for row in rows: store.review(**row)
        assert store.rows('SELECT id FROM trusted_assertions')==[{'id':good['packet_id']}]
    finally: store.db.close()
    assert all((out/c['stdout_file']).is_file() for c in result['calls'])


@pytest.mark.parametrize('kwargs,expected_calls', [(dict(max_calls=1),1),
    (dict(max_tokens='one-reserve'),1),(dict(max_calls=2),2)])
def test_graph_review_repair_obeys_budget_and_leaves_undecided(tmp_path,kwargs,expected_calls):
    out=tmp_path/'out'
    ps=packets(tmp_path)
    if kwargs.get('max_tokens')=='one-reserve': kwargs=dict(max_tokens=prompt_token_reserve(prompt(ps[0])))
    result=run_review(ps,out,[fake(tmp_path,'Fable',invalid='once'),fake(tmp_path,'Astra')],**kwargs)
    assert result['state']=='budget-stop' and len(result['calls'])==expected_calls
    assert result['decisions']==[] and result['pending_packets']
    assert json.loads((out/'reviews.json').read_text())==[]


def test_graph_review_resume_skips_decided_and_preserves_previous_run(tmp_path):
    ps=packets(tmp_path,2)
    reviewers=[fake(tmp_path,'Fable'),fake(tmp_path,'Astra')]
    previous=tmp_path/'previous'
    old=run_review(ps,previous,reviewers,max_calls=2)
    assert len(old['decisions'])==1 and old['state']=='budget-stop'
    before={str(p.relative_to(previous)):p.read_bytes() for p in previous.rglob('*') if p.is_file()}
    out=tmp_path/'resumed'
    result=run_review(ps,out,reviewers,resume_from=previous)
    assert result['state']=='complete' and len(result['calls'])==4
    assert len(result['decisions'])==2 and result['decisions'][0]==old['decisions'][0]
    assert {c['packet_id'] for c in result['calls'][2:]}=={ps[1]['packet_id']}
    assert result['tokens_charged']==600 and result['resume']['calls_carried']==2
    assert len(json.loads((out/'reviews.json').read_text()))==2
    assert result['resume']['skipped_packets']==[ps[0]['packet_id']]
    assert before=={str(p.relative_to(previous)):p.read_bytes() for p in previous.rglob('*') if p.is_file()}
    # A chain of new directories also skips all inherited decisions.
    complete=run_review(ps,tmp_path/'again',reviewers,resume_from=out)
    assert complete['state']=='complete' and len(complete['calls'])==4
    assert complete['decisions']==result['decisions']


def test_graph_review_resume_refuses_changed_decided_packet(tmp_path):
    ps=packets(tmp_path)
    reviewers=[fake(tmp_path,'Fable'),fake(tmp_path,'Astra')]
    previous=tmp_path/'previous'
    run_review(ps,previous,reviewers)
    changed=copy.deepcopy(ps); changed[0]['originals'][0]['content']+='changed'
    with pytest.raises(ValueError,match='resume.*packet'):
        run_review(changed,tmp_path/'changed',reviewers,resume_from=previous)
    assert not (tmp_path/'changed').exists()


def test_graph_review_resume_reuses_fifth_invalid_answer_and_preserves_budget(tmp_path):
    ps=packets(tmp_path,2)
    reviewers=[fake(tmp_path,'Fable',invalid='once',invalid_packet=ps[1]['packet_id']),fake(tmp_path,'Astra','rejected')]
    previous=tmp_path/'previous'
    old=run_review(ps,previous,reviewers,max_calls=5)
    assert len(old['calls'])==5 and len(old['decisions'])==1
    assert old['calls'][-1]['status']=='invalid-review'
    # Legacy runs stopped immediately on this fifth call rather than trying repair admission.
    old['state']='invalid-review-stop'
    (previous/'run.json').write_text(json.dumps(old))
    before={str(p.relative_to(previous)):p.read_bytes() for p in previous.rglob('*') if p.is_file()}
    stopped=run_review(ps,tmp_path/'stopped',reviewers,resume_from=previous,max_calls=5)
    assert stopped['state']=='budget-stop' and len(stopped['calls'])==5
    out=tmp_path/'resumed'
    result=run_review(ps,out,reviewers,resume_from=previous,max_calls=10)
    assert result['state']=='complete' and len(result['calls'])==10
    assert len(result['decisions'])==2 and result['tokens_charged']==1500
    assert result['calls'][5]['repair_of']==5
    assert len(json.loads((out/'disagreements.json').read_text()))==2
    repair=json.loads((out/result['calls'][5]['prompt_file']).read_text())
    assert repair.pop('validation_error')==old['calls'][4]['error']
    assert repair==json.loads((previous/old['calls'][4]['prompt_file']).read_text())
    assert before=={str(p.relative_to(previous)):p.read_bytes() for p in previous.rglob('*') if p.is_file()}


@pytest.mark.parametrize('unknown', [False,True])
def test_graph_review_resume_refuses_uncertain_call(tmp_path,unknown):
    ps=packets(tmp_path)
    reviewers=[fake(tmp_path,'Fable',unknown=unknown),fake(tmp_path,'Astra')]
    previous=tmp_path/'previous'
    old=run_review(ps,previous,reviewers,max_calls=1)
    if not unknown:
        old['calls'][0]['status']='reserved'
        (previous/'run.json').write_text(json.dumps(old))
    with pytest.raises(ValueError,match='unknown usage|uncertain'):
        run_review(ps,tmp_path/'resumed',reviewers,resume_from=previous)
    assert not (tmp_path/'resumed').exists()


def test_graph_review_dry_run_never_launches(tmp_path,monkeypatch):
    ps=packets(tmp_path,2)
    def forbidden(*a,**kw): raise AssertionError('No subprocess may start during a dry run')
    monkeypatch.setattr('scripts.fp.graph_review.subprocess.run',forbidden)
    out=tmp_path/'out'
    result=run_review(ps,out,[Reviewer('Fable',['missing-claude']),Reviewer('Astra',['missing-codex'])],dry_run=True)
    assert result['state']=='dry-run' and not result['calls']
    assert result['estimate']['initial_calls']==4 and result['estimate']['maximum_calls']==16
    assert len(list((out/'packets').glob('*.json')))==2
    assert len(json.loads((out/'commands.json').read_text()))==4


def test_graph_review_quote_drift_fails_before_packet(tmp_path):
    store,reader=setup_store(tmp_path)
    try:
        store.ingest('u0',extraction(),reader)
        reader.texts['book:fixture-0']+='changed'
        with pytest.raises(ValueError,match='text|hash|drift'): assertion_packets(store,reader)
    finally: store.db.close()


def fixture_graph(tmp_path):
    store,reader=setup_store(tmp_path,24,positive_count=12)
    for i in range(24):
        store.ingest(f'u{i}',extraction(i) if i<12 else '{"entities":[],"relations":[]}',reader)
        store.add_scope(f'scope-{i:02}',[f'u{i}'])
    accept(store)
    scope=dict(snapshot=store.snapshot,profile_sha256=store.profile,context=store.context,scope_id='all',
               units=[dict(u,locator=json.loads(u['locator'])) for u in store.rows('SELECT * FROM units')],
               subscopes=[dict(scope_id=f'scope-{i:02}',required_units=[f'u{i}']) for i in range(24)])
    return store,reader,scope


def test_graph_c078_shape_originals_independence_and_acceptance(tmp_path):
    store,reader,scope=fixture_graph(tmp_path)
    try:
        proposal,ps=propose(store,reader,scope,'a'*64)
        assert len(proposal['cases'])==36 and len(ps)==36
        assert not proposal['shortfalls']
        for case in proposal['cases']:
            required=GraphTools(store,reader).scope(case['request']['arguments']['scope'])[0]
            assert set(case['original_text_checks'])==set(required)
        out=tmp_path/'out'
        result=run_fixtures(proposal,ps,out,[fake(tmp_path,'Fable'),fake(tmp_path,'Astra')],store,reader,'a'*64)
        assert result['state']=='complete'
        final=json.loads((out/'fixtures.json').read_text())
        assert c078(out/'fixtures.json',GraphTools(store,reader),'a'*64)==36
        for case in final['cases']:
            p,h=case['independent_review_record'].split('#sha256=')
            assert digest(Path(p).read_text())==h
        assert store.db.execute('SELECT count(*) FROM reviews').fetchone()[0]==12
    finally: store.db.close()


def test_graph_c078_checks_all_originals_and_preserves_blockers(tmp_path):
    store,reader,scope=fixture_graph(tmp_path)
    try:
        # Add a second required original to each selected scope; absence must read both.
        for i in range(24):
            members=[f'u{i}','u23' if i!=23 else 'u22']
            store.db.execute('UPDATE scopes SET required_units=? WHERE scope_id=?',[json.dumps(members),f'scope-{i:02}'])
            scope['subscopes'][i]['required_units']=members
        proposal,ps=propose(store,reader,scope,'a'*64)
        assert all(len(p['originals'])==(1 if p['case']['kind']=='known-present' else 2) for p in ps)
        # The unchanged authoritative gate accepts evidence-only positive packets
        # while both negative populations still review their two full originals.
        reviewed=run_fixtures(proposal,ps,tmp_path/'subset-positive',
            [fake(tmp_path,'Fable'),fake(tmp_path,'Astra')],store,reader,'a'*64)
        assert reviewed['state']=='complete'
        assert c078(tmp_path/'subset-positive'/'fixtures.json',GraphTools(store,reader),'a'*64)==36
        store.db.execute("UPDATE units SET omissions='[\"unavailable image\"]'")
        proposal,ps=propose(store,reader,scope,'a'*64)
        assert proposal['shortfalls']=={'no-support':12,'incomplete':12} and not proposal['ready']
        assert all('unavailable image' in c['certificate']['omissions'] for c in proposal['absence_selection']['excluded'])
        out=tmp_path/'blocked'
        result=run_fixtures(proposal,ps,out,[fake(tmp_path,'Fable'),fake(tmp_path,'Astra')],store,reader,'a'*64,dry_run=True)
        assert result['state']=='dry-run' and not (out/'fixtures.json').exists()
    finally: store.db.close()


def test_graph_c078_rejected_label_never_published(tmp_path):
    store,reader,scope=fixture_graph(tmp_path)
    try:
        proposal,ps=propose(store,reader,scope,'a'*64)
        out=tmp_path/'out'
        result=run_fixtures(proposal,ps,out,[fake(tmp_path,'Fable'),fake(tmp_path,'Astra','rejected')],store,reader,'a'*64,max_calls=144)
        assert result['state']=='labels-rejected' and not (out/'fixtures.json').exists()
    finally: store.db.close()


def test_graph_c078_invalid_review_rejects_label_and_continues(tmp_path):
    store,reader,scope=fixture_graph(tmp_path)
    try:
        proposal,ps=propose(store,reader,scope,'a'*64)
        out=tmp_path/'out'
        result=run_fixtures(proposal,ps,out,[fake(tmp_path,'Fable',invalid=True,invalid_packet=ps[0]['packet_id']),
                            fake(tmp_path,'Astra')],store,reader,'a'*64,max_calls=144)
        assert result['state']=='labels-rejected' and not (out/'fixtures.json').exists()
        assert len(result['decisions'])==36 and not result['pending_packets']
        assert result['decisions'][0]['status']=='invalid-review'
        assert result['decisions'][0]['verdict']=='rejected'
        assert all(d['verdict']=='accepted' for d in result['decisions'][1:])
    finally: store.db.close()


def test_graph_review_cli_envelopes_and_cache_accounting(tmp_path):
    from scripts.fp.graph_review import decode_output, token_usage, prompt
    packet=packets(tmp_path)[0]
    p=prompt(packet)
    ev=packet['originals'][0]
    verdict=dict(packet_id=packet['packet_id'],packet_sha256=p['packet_sha256'],verdict='rejected',
        rationale='The quoted source does not support the proposed direction.',conditions='',negated=False,
        applicability=ev['source_revision'],evidence=[dict(unit_id=ev['unit_id'],content_sha256=ev['content_sha256'],
        char_start=0,char_end=len(ev['content']),quote=ev['content'],assessment='checked')])
    claude=json.dumps(dict(structured_output=verdict,usage=dict(input_tokens=100,output_tokens=20,
                       cache_creation_input_tokens=30,cache_read_input_tokens=50)))
    v,u=decode_output(claude,'claude')
    assert v==verdict and token_usage(u,'claude')==200
    codex='\n'.join(json.dumps(e) for e in [dict(type='thread.started',thread_id='fake'),
        dict(type='item.completed',item=dict(type='agent_message',text=json.dumps(verdict))),
        dict(type='turn.completed',usage=dict(input_tokens=100,cached_input_tokens=30,output_tokens=20))])
    v,u=decode_output(codex,'codex')
    assert v==verdict and token_usage(u,'codex')==120
    # Broken verdict JSON inside a valid usage envelope is repairable too.
    v,u=decode_output(json.dumps(dict(result='{broken',usage=dict(input_tokens=1,output_tokens=2))),'claude')
    assert v=='{broken' and token_usage(u,'claude')==3
    bad_codex='\n'.join(json.dumps(e) for e in [dict(type='item.completed',item=dict(type='agent_message',text='{broken')),
        dict(type='turn.completed',usage=dict(input_tokens=1,output_tokens=2))])
    v,u=decode_output(bad_codex,'codex')
    assert v=='{broken' and token_usage(u,'codex')==3
    with pytest.raises(ValueError): token_usage(dict(input_tokens=True,output_tokens=0),'custom')


def test_graph_review_zero_budget_and_durable_admission(tmp_path,monkeypatch):
    ps=packets(tmp_path)
    out=tmp_path/'out'
    def crash(*args,**kwargs):
        ledger=json.loads((out/'run.json').read_text())
        assert ledger['calls'][0]['status']=='reserved'
        assert ledger['tokens_charged']==ledger['calls'][0]['tokens_reserved']
        raise KeyboardInterrupt('simulated crash after admission')
    reviewers=[Reviewer('Fable',['fake-fable']),Reviewer('Astra',['fake-astra'])]
    monkeypatch.setattr('scripts.fp.graph_review.subprocess.run',crash)
    zero=run_review(ps,tmp_path/'zero',reviewers,max_calls=0)
    assert zero['state']=='budget-stop' and zero['calls']==[]
    with pytest.raises(KeyboardInterrupt): run_review(ps,out,reviewers)
    ledger=json.loads((out/'run.json').read_text())
    assert ledger['calls'][0]['status']=='reserved' and ledger['pending_packets']==[ps[0]['packet_id']]
    assert json.loads((out/'reviews.json').read_text())==[]
    with pytest.raises(FileExistsError): run_review(ps,out,reviewers)


def test_graph_review_checks_evidence_and_accepted_annotation_agreement(tmp_path):
    from scripts.fp.graph_review import validate_review, agreement
    p=packets(tmp_path)[0]
    ev=p['originals'][0]
    value=dict(packet_id=p['packet_id'],packet_sha256=digest(encoded(p)),
        verdict='accepted',rationale='Read original',conditions='',negated=False,applicability=ev['source_revision'],
        evidence=[dict(unit_id=ev['unit_id'],content_sha256=ev['content_sha256'],char_start=0,char_end=1,
                       quote=ev['content'][:1],assessment='checked')])
    assert validate_review(value,p)==value
    other=copy.deepcopy(value); other['conditions']='only in simulation'
    assert not agreement([value,other])
    other=copy.deepcopy(value); other['evidence'][0]['quote']='fabrication'
    with pytest.raises(ValueError,match='exactly'): validate_review(other,p)
    other=copy.deepcopy(value); other['packet_sha256']='0'*64
    with pytest.raises(ValueError,match='binding'): validate_review(other,p)


def test_graph_review_applicability_only_exact_revision_or_original_qualifier(tmp_path):
    from scripts.fp.graph_review import prompt,validate_review
    p=packets(tmp_path)[0]; ev=p['originals'][0]
    value=dict(packet_id=p['packet_id'],packet_sha256=digest(encoded(p)),verdict='rejected',
        rationale='Read original',conditions='',negated=False,applicability=ev['source_revision'],
        evidence=[dict(unit_id=ev['unit_id'],content_sha256=ev['content_sha256'],char_start=0,char_end=1,
                       quote=ev['content'][:1],assessment='checked')])
    assert validate_review(value,p)==value
    value['applicability']=ev['content']
    assert validate_review(value,p)==value  # Exact text provenance; narrower meaning is the reviewers' job.
    for invalid in ('unreviewed; source revision '+ev['source_revision'],ev['source_revision']+' (only)', 'invented scope'):
        value['applicability']=invalid
        with pytest.raises(ValueError,match='applicability'): validate_review(value,p)
    message=prompt(p)
    assert message['applicability_source_revisions']==[ev['source_revision']]
    assert 'prefixes' in message['instructions'].lower()


def test_graph_c078_pending_assertions_are_not_positive_candidates(tmp_path):
    store,reader,scope=fixture_graph(tmp_path)
    try:
        store.db.execute("UPDATE assertions SET semantic_state='pending'")
        proposal,ps=propose(store,reader,scope,'a'*64)
        assert proposal['counts']['known-present']==0 and proposal['shortfalls']=={'known-present':12}
        out=tmp_path/'out'
        result=run_fixtures(proposal,ps,out,[Reviewer('Fable',['must-not-run']),Reviewer('Astra',['must-not-run'])],store,reader,'a'*64)
        assert result['state']=='prerequisite-stop' and not (out/'fixtures.json').exists()
    finally: store.db.close()


def test_graph_review_budget_during_reconciliation_keeps_no_final_verdict(tmp_path):
    out=tmp_path/'out'
    result=run_review(packets(tmp_path),out,[fake(tmp_path,'Fable'),fake(tmp_path,'Astra','rejected')],max_calls=3)
    assert result['state']=='budget-stop' and len(result['calls'])==3
    assert json.loads((out/'reviews.json').read_text())==[]
    ledger=json.loads((out/'disagreements.json').read_text())
    assert len(ledger)==1 and len(ledger[0]['reconciliation'])==1 and ledger[0]['final_verdict'] is None


def test_graph_review_reservation_breach_stops_and_records_known_usage(tmp_path):
    out=tmp_path/'out'
    reviewers=[fake(tmp_path,'Fable'),fake(tmp_path,'Astra')]
    script=Path(reviewers[0].command[1])
    script.write_text(script.read_text().replace('input_tokens=100','input_tokens=200000'))
    result=run_review(packets(tmp_path),out,reviewers)
    assert result['state']=='usage-stop' and result['tokens_charged']==200050
    assert result['calls'][0]['status']=='reservation-exceeded'
    assert result['calls'][0]['usage']==dict(input_tokens=200000,output_tokens=50)
    assert json.loads((out/'reviews.json').read_text())==[]


def test_graph_review_packet_hash_excludes_ephemeral_evidence_read_id(tmp_path):
    store,reader=setup_store(tmp_path)
    try:
        store.ingest('u0',extraction(),reader)
        read=reader.read
        ordinal=iter(range(100))
        def changing_read(**kwargs):
            result=read(**kwargs)
            result['metadata']['read_id']='random-read-'+str(next(ordinal))
            return result
        reader.read=changing_read
        first=assertion_packets(store,reader)
        second=assertion_packets(store,reader)
        assert digest(encoded(first))==digest(encoded(second))
    finally: store.db.close()


@pytest.fixture
def merged_review_graph(retry_job, tmp_path):
    from knowledge_base.graph.build import build_runs
    from knowledge_base.graph.scope import load_scope, sha
    from knowledge_base.graph.store import GraphStore
    old, new, old_run, new_run, _, reader = retry_job
    database = tmp_path/'merged-review.duckdb'
    hashes = [sha(old), sha(new)]
    build_runs([old,new], hashes, [old_run,new_run], database, reader=reader)
    with GraphStore(database) as store:
        yield store, reader, [load_scope(old),load_scope(new)], hashes


def test_graph_review_and_c078_bind_exact_build_scope_set(merged_review_graph):
    from scripts.fp.graph_review import bind_scope
    store, reader, scopes, hashes = merged_review_graph
    assert bind_scope(store,scopes,hashes) == scopes
    # CLI pair order does not change the graph's build order or binding.
    assert bind_scope(store,scopes[::-1],hashes[::-1]) == scopes
    proposal, ps = propose(store,reader,scopes,hashes)
    assert proposal['scope_sha256s'] == sorted(hashes)
    assert all(p['scope_sha256s']==sorted(hashes) for p in ps)
    assert proposal['counts']['known-present'] == 0


@pytest.mark.parametrize('fault', ['missing','extra','duplicate','wrong-hash','profile','snapshot','context','unit','membership'])
def test_graph_review_and_c078_refuse_other_scope_sets(merged_review_graph, fault):
    from scripts.fp.graph_review import bind_scope
    store, reader, scopes, hashes = merged_review_graph
    scopes, hashes = copy.deepcopy(scopes), hashes.copy()
    if fault == 'missing': scopes, hashes = scopes[:1], hashes[:1]
    elif fault == 'extra': scopes.append(copy.deepcopy(scopes[0])); hashes.append('c'*64)
    elif fault == 'duplicate': scopes.append(scopes[0]); hashes.append(hashes[0])
    elif fault == 'wrong-hash': hashes[0] = 'c'*64
    elif fault == 'profile': scopes[0]['profile_sha256'] = '0'*64
    elif fault == 'snapshot': scopes[-1]['snapshot'] += '-other'
    elif fault == 'context': scopes[0]['context']['project_scope'] = 'other'
    elif fault == 'unit': scopes[0]['units'][0]['locator'] = {'other':1}
    elif fault == 'membership': scopes[0].setdefault('subscopes',[]).append(dict(scope_id='extra',required_units=['u0']))
    for operation in (lambda: bind_scope(store,scopes,hashes),lambda: propose(store,reader,scopes,hashes)):
        with pytest.raises(ValueError): operation()


def spread_graph(tmp_path):
    store, reader = setup_store(tmp_path,18)
    # Three books, three predicates per book, two assertions in every cell.
    for i in range(18):
        book = f'book:spread-{i//6}'
        reader.texts[book] = reader.texts['book:fixture-0']
        store.db.execute('UPDATE units SET source_id=?,content_sha256=? WHERE unit_id=?',
                         [book,digest(reader.texts[book]),f'u{i}'])
        store.ingest(f'u{i}',extraction(edge=('APPLIED_TO','USES','EXPLAINS')[(i%6)//2]),reader)
    return store, reader


def test_graph_review_spread_deterministic_books_predicates_and_count(tmp_path):
    store, reader = spread_graph(tmp_path)
    try:
        first = assertion_packets(store,reader,select=9,strategy='spread',seed=78)
        again = assertion_packets(store,reader,select=9,strategy='spread',seed=78)
        assert first == again and len(first) == 9
        assert len({p['packet_id'] for p in first}) == 9
        books = [p['originals'][0]['source_id'] for p in first]
        assert all(len(set(books[i:i+3]))==3 for i in range(0,9,3))
        for book in set(books):
            assert {p['assertion']['predicate'] for p in first if p['originals'][0]['source_id']==book} == {'APPLIED_TO','USES','EXPLAINS'}
        assert first != assertion_packets(store,reader,select=9,seed=79)
        for count in (0,1,17,18):
            assert len(assertion_packets(store,reader,select=count,seed=78)) == count
        for count in (-1,19):
            with pytest.raises(ValueError): assertion_packets(store,reader,select=count)
    finally: store.db.close()


@pytest.mark.parametrize('excluded', ['quarantined','superseded','accepted','rejected'])
def test_graph_review_selection_excludes_ineligible_assertions(tmp_path, excluded):
    store, reader = setup_store(tmp_path,2)
    try:
        for i in range(2): store.ingest(f'u{i}',extraction(i),reader)
        excluded_id = store.rows("SELECT id FROM assertions WHERE unit_id='u0'")[0]['id']
        if excluded == 'quarantined':
            store.db.execute("UPDATE extractions SET status='quarantined' WHERE unit_id='u0'")
        elif excluded == 'superseded':
            store.db.execute("UPDATE extractions SET superseded_by='replacement' WHERE unit_id='u0'")
        else: store.db.execute("UPDATE assertions SET semantic_state=? WHERE unit_id='u0'",[excluded])
        ps = assertion_packets(store,reader,select=1)
        assert len(ps)==1 and ps[0]['packet_id'] != excluded_id
        with pytest.raises(ValueError): assertion_packets(store,reader,select=2)
    finally: store.db.close()


def test_graph_review_selected_ids_durable_before_call_and_budget_applies(tmp_path, monkeypatch):
    store, reader = spread_graph(tmp_path)
    try: ps = assertion_packets(store,reader,select=4,seed=78)
    finally: store.db.close()
    out = tmp_path/'selected'
    real_run = __import__('subprocess').run
    def check_selection(*args,**kwargs):
        selection = json.loads((out/'selection.json').read_text())
        assert selection['packet_ids'] == [p['packet_id'] for p in ps]
        assert selection['seed']==78 and selection['requested']==4 and selection['strategy']=='spread'
        return real_run(*args,**kwargs)
    monkeypatch.setattr('scripts.fp.graph_review.subprocess.run',check_selection)
    result = run_review(ps,out,[fake(tmp_path,'Fable'),fake(tmp_path,'Astra')],max_calls=1,
                        selection=dict(strategy='spread',seed=78,requested=4))
    assert result['state']=='budget-stop' and len(result['calls'])==1
    assert len(result['pending_packets'])==4
