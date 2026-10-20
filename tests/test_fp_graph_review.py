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
from scripts.fp.graph_review import assertion_packets, run_review, Reviewer
from scripts.fp.graph_c078 import propose, run_fixtures


def fake(tmp_path, name, mode='accepted', invalid=False, unknown=False):
    script = tmp_path / (name + '.py')
    script.write_text('''import json,sys
p=json.load(sys.stdin)
packet=p['packet']
verdict=MODE
if MODE=='reconcile': verdict='rejected' if p['round']=='initial' else 'accepted'
review=dict(packet_id=packet['packet_id'],packet_sha256=p['packet_sha256'],verdict=verdict,
 rationale='Checked the complete original text.',conditions='',negated=False,applicability='frozen scope only',
 evidence=[dict(unit_id=u['unit_id'],content_sha256=u['content_sha256'],char_start=0,
 char_end=len(u['content']),quote=u['content'],assessment='checked') for u in packet['originals']])
if INVALID: review['negated']='false'
result=dict(review=review)
if not UNKNOWN: result['usage']=dict(input_tokens=100,output_tokens=50)
print(json.dumps(result))
'''.replace('MODE', repr(mode)).replace('INVALID', repr(invalid)).replace('UNKNOWN', repr(unknown)))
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


@pytest.mark.parametrize('kwargs', [dict(max_calls=1),dict(max_tokens=1000,call_token_reserve=1000)])
def test_graph_review_budget_stop_keeps_partial_untrusted(tmp_path,kwargs):
    out=tmp_path/'out'
    result=run_review(packets(tmp_path),out,[fake(tmp_path,'Fable'),fake(tmp_path,'Astra')],**kwargs)
    assert result['state'] == 'budget-stop' and len(result['calls']) == 1
    assert json.loads((out/'reviews.json').read_text()) == []
    assert result['pending_packets']


@pytest.mark.parametrize('invalid,unknown,state', [(True,False,'invalid-review-stop'),(False,True,'usage-stop')])
def test_graph_review_schema_invalid_and_unknown_usage_stop(tmp_path,invalid,unknown,state):
    out=tmp_path/'out'
    result=run_review(packets(tmp_path),out,[fake(tmp_path,'Fable',invalid=invalid,unknown=unknown),fake(tmp_path,'Astra')])
    assert result['state'] == state and len(result['calls']) == 1
    assert json.loads((out/'reviews.json').read_text()) == []
    assert (out/result['calls'][0]['stdout_file']).is_file()
    if unknown: assert result['calls'][0]['tokens_charged'] == result['call_token_reserve']


def test_graph_review_dry_run_never_launches(tmp_path,monkeypatch):
    ps=packets(tmp_path,2)
    def forbidden(*a,**kw): raise AssertionError('No subprocess may start during a dry run')
    monkeypatch.setattr('scripts.fp.graph_review.subprocess.run',forbidden)
    out=tmp_path/'out'
    result=run_review(ps,out,[Reviewer('Fable',['missing-claude']),Reviewer('Astra',['missing-codex'])],dry_run=True)
    assert result['state']=='dry-run' and not result['calls']
    assert result['estimate']['initial_calls']==4 and result['estimate']['maximum_calls']==8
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
        assert all(len(p['originals'])==2 for p in ps)
        store.db.execute("UPDATE units SET omissions='[\"unavailable image\"]'")
        proposal,ps=propose(store,reader,scope,'a'*64)
        assert proposal['blockers'] and not proposal['ready']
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
    with pytest.raises(ValueError): token_usage(dict(input_tokens=True,output_tokens=0),'custom')


def test_graph_review_zero_budget_and_durable_admission(tmp_path,monkeypatch):
    ps=packets(tmp_path)
    out=tmp_path/'out'
    def crash(*args,**kwargs):
        ledger=json.loads((out/'run.json').read_text())
        assert ledger['calls'][0]['status']=='reserved'
        assert ledger['tokens_charged']==ledger['call_token_reserve']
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
        verdict='accepted',rationale='Read original',conditions='',negated=False,applicability='v1',
        evidence=[dict(unit_id=ev['unit_id'],content_sha256=ev['content_sha256'],char_start=0,char_end=1,
                       quote=ev['content'][:1],assessment='checked')])
    assert validate_review(value,p)==value
    other=copy.deepcopy(value); other['conditions']='only in simulation'
    assert not agreement([value,other])
    other=copy.deepcopy(value); other['evidence'][0]['quote']='fabrication'
    with pytest.raises(ValueError,match='exactly'): validate_review(other,p)
    other=copy.deepcopy(value); other['packet_sha256']='0'*64
    with pytest.raises(ValueError,match='binding'): validate_review(other,p)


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
    result=run_review(packets(tmp_path),out,[fake(tmp_path,'Fable'),fake(tmp_path,'Astra')],call_token_reserve=100)
    assert result['state']=='usage-stop' and result['tokens_charged']==150
    assert result['calls'][0]['status']=='reservation-exceeded'
    assert result['calls'][0]['usage']==dict(input_tokens=100,output_tokens=50)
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
