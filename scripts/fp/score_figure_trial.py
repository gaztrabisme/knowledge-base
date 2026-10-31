"""Recompute the frozen paired trial from anonymous scores, calls and citations.

File shapes and coordinator procedure: research/FP/units/P5F/handoff.md.
No field asserting PASS is accepted as evidence.
"""
import json
import hashlib
import uuid
import math
import argparse
import sqlite3
from contextlib import closing
from datetime import datetime
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from knowledge_base.figures import FigureReader
from knowledge_base.figure_sources import file_hash
from knowledge_base.embedder import GEMMA2_CHECKPOINT
from catalog_io import ROOT, load, qdrant
from trial_packet import RULE, sha, validate_frozen
from figure_trial_io import request_json


def require(condition,message):
    if not condition:raise ValueError(message)


def reconciled_score(left,right):
    """An unresolved reviewer disagreement always contributes zero."""
    return int(left==right==1)


def check_trial(home=None, packet_home=None, *, require_pass=True):
    home=Path(home or ROOT/'research/FP/units/P5F')
    packet_home=Path(packet_home or ROOT/'research/FP/units/P5F')
    validate_frozen(packet_home)
    run=load(home/'trial-run.json')
    require(run['packet_sha256']==sha(packet_home/'packet.json'),'trial packet fingerprint differs')
    required={'gpu-receipt.json','gpu-window.json','anonymous-answers.json','blind-key.json',
              'fable-scores.json','astra-scores.json','calls.jsonl','answer-prompt.txt'}
    require(set(run['files'])==required,'trial artifacts incomplete')
    for name,expected in {**run['files'],**run.get('audit_files',{})}.items():
        require(sha(home/name)==expected,'trial artifact changed: '+name)
    require(run['reconciliation_rounds']==1,'trial must have exactly one scoring reconciliation round')
    require(run['answer_model'] and run['randomization_seed'] is not None,'answer model/blind randomization record absent')
    require(run['text_collection']=='developer_knowledge_v11' and run['text_snapshot_sha256'], 'matched text snapshot absent')
    gate=load(ROOT/'data/bench/gate-v11.json')
    require(gate['verdict']=='PASS' and run['text_snapshot_sha256']==gate['snapshot']['sha256'],
            'trial text snapshot is not the passed v11 snapshot')
    receipt=load(home/'gpu-receipt.json');window=load(home/'gpu-window.json')
    approved=datetime.fromisoformat(load(packet_home/'approval.json')['approved_at'])
    window_start=datetime.fromisoformat(window['starts_at']);window_end=datetime.fromisoformat(window['ends_at'])
    require(window_start.tzinfo and window_end.tzinfo and window_start<window_end,'invalid booked trial window timestamps')
    window_matches=(receipt['gpu_window']==run['embedding_gpu_window'] and window['id']==run['trial_gpu_window']
                    if 'embedding_gpu_window' in run and 'trial_gpu_window' in run else receipt['gpu_window']==window['id'])
    require(receipt['mode']=='gpu' and receipt['state']=='complete' and window_matches
            and window['booked_with'] in ('Bob','Huy') and window['coordinator_approved'] is True,'booked GPU receipt missing')
    require(receipt['model']=='google/embeddinggemma-2' and receipt['checkpoint']==GEMMA2_CHECKPOINT
            and receipt['dim']==768 and receipt['vision'] is True,'GPU collection representation differs')
    collection=receipt['collection']
    require(collection.startswith('fp_gemma_images_p5f_'),'figure collection is not isolated')
    figure_index=run.get('figure_index',{})
    if figure_index:
        require(figure_index['mode'] in ('sqlite','qdrant') and figure_index['collection']==collection
                and figure_index['sha256']==receipt['state_sha256']
                and figure_index['receipt_sha256']==sha(home/'gpu-receipt.json')
                and figure_index['generation_sha256']==receipt['generation_sha256']
                and figure_index['fingerprint']==receipt['fingerprint'],'figure index provenance differs from GPU receipt')
    def service(route,body=None,*,figure=False):
        base=figure_index.get('url') if figure else run.get('text_qdrant_url')
        return request_json(base.rstrip('/')+'/'+route,body)['result'] if base else qdrant(route,body)
    state=None
    if figure_index.get('mode')=='sqlite':
        require(sha(Path(figure_index['path']))==figure_index['sha256']==receipt['state_sha256'],'figure state hash differs')
        state=sqlite3.connect(Path(figure_index['path']).resolve().as_uri()+'?mode=ro',uri=True)
        try:
            require(state.execute("SELECT value FROM meta WHERE key='fingerprint'").fetchone()==(receipt['fingerprint'],),
                    'figure state fingerprint differs')
        finally:
            state.close()
    else:
        live=service('collections/'+collection,figure=True)
        require(live['points_count']==receipt['occurrences']>0 and live['config']['params']['vectors']['size']==768,
                'GPU image collection count/dimension differs')
    questions={q['id']:q for q in load(packet_home/'questions-labels.json')['questions']}
    unresolved={r['id'] for r in load(packet_home/'astra-label-review.json')['reviews'] if r['verdict']=='unresolved'}
    answers=load(home/'anonymous-answers.json');key=load(home/'blind-key.json')
    require(len(answers)==48 and len(key)==48 and len({a['answer_id'] for a in answers})==48,'paired answers incomplete')
    require({(k['question_id'],k['arm']) for k in key.values()}=={(q,arm) for q in questions for arm in ('control','treatment')},'paired key differs')
    require(set(key)=={a['answer_id'] for a in answers},'blind key membership differs')
    grades=[]
    for name,model in [('fable-scores.json','claude-fable-5-1'),('astra-scores.json','gpt-6-astra')]:
        review=load(home/name)
        require(review['model']==model and review['blind'] is True,'reviewer identity/blinding differs')
        require(len(review['scores'])==48 and {r['answer_id'] for r in review['scores']}==set(key),'reviewer must score every anonymous answer')
        for r in review['scores']:
            require(type(r['initial_score']) is int and type(r['final_score']) is int
                    and r['initial_score'] in (0,1) and r['final_score'] in (0,1)
                    and isinstance(r['reason'],str) and r['reason'], 'invalid blind score')
        grades.append({r['answer_id']:r['final_score'] for r in review['scores']})
    calls=[json.loads(line) for line in (home/'calls.jsonl').read_text().splitlines() if line.strip()]
    require(all(c['answer_id'] in key for c in calls),'call log has unknown answers')
    reader=FigureReader(run.get('representation_manifest'))
    from knowledge_base.evidence import EvidenceReader
    evidence=EvidenceReader(representation=run.get('representation_manifest'))
    try:
        require(receipt['generation_sha256']==reader.manifest['sha256'],'trial collection/delivery generation differs')
        scores={arm:{} for arm in ('control','treatment')};invalid=0
        pages_hit={arm:0 for arm in scores};figures_hit={arm:0 for arm in scores}
        text_pages_hit={arm:0 for arm in scores};image_pages_hit={arm:0 for arm in scores}
        for answer in answers:
            aid=answer['answer_id'];identity=key[aid];qid=identity['question_id'];arm=identity['arm'];q=questions[qid]
            require('arm' not in answer and 'model' not in answer and answer['text'],'anonymous answer leaks arm or is empty')
            started=datetime.fromisoformat(answer['started_at']);ended=datetime.fromisoformat(answer['ended_at'])
            require(started.tzinfo and ended.tzinfo and max(window_start,approved)<=started<=ended<=window_end,
                    'answer run outside booked window or before Gary approval')
            full_ms=(ended-started).total_seconds()*1000
            require(full_ms<=60000,'full answer/decode/tool wall time exceeded matched budget')
            trace=sorted([c for c in calls if c['answer_id']==aid],key=lambda c:c['sequence'])
            require([c['sequence'] for c in trace]==list(range(len(trace))),'call sequence incomplete')
            require(all(isinstance(c['elapsed_ms'],(int,float)) and math.isfinite(c['elapsed_ms']) and c['elapsed_ms']>=0 for c in trace),
                    'invalid/nonfinite/negative tool latency')
            require(sum(c['elapsed_ms'] for c in trace)<=full_ms,'tool times exceed measured full answer wall time')
            reached=set();allowed_figures=set();text_hits=[];image_hits=[];reads={'page_read':0,'figure_read':0}
            for call in trace:
                tool=call['tool']
                status=call.get('status','ok')
                require(status in ('ok','error','timeout','budget_exhausted'),'invalid tool call status')
                if status!='ok':
                    require(not call.get('results') and not call.get('image') and not call.get('figures'),
                            'unsuccessful call exposed evidence')
                    continue
                require(tool in ('text_search','figure_search','page_read','figure_read'),'unregistered trial tool')
                require(tool!='figure_search' or arm=='treatment','control used figure search')
                if tool in ('text_search','figure_search'):
                    if tool=='figure_search':require(arm=='treatment','control used figure search')
                    hits=call['results'];(text_hits if tool=='text_search' else image_hits).extend(hits)
                    for hit in hits:
                        sid=hit['source_id'];loc=hit['locator']
                        if tool=='text_search':
                            frozen=evidence.read(chunk_id=hit['chunk_id'])
                            require(frozen['source_id']==sid and frozen['locator']==loc
                                    and frozen['source_revision']==hit['source_revision'], 'logged text hit source/locator differs')
                            points=service('collections/'+run['text_collection']+'/points',
                                dict(ids=[hit['point_id']],with_payload=True,with_vector=False))
                            require(len(points)==1 and points[0]['payload']['child_id']==hit['chunk_id'] and
                                hashlib.sha256(points[0]['payload']['child_text'].encode()).hexdigest()==frozen['content_sha256'],
                                'logged text hit does not exist in frozen live text collection')
                        else:
                            figure=reader.read(hit['figure_occurrence_id'],hit['source_revision'],'owner-private')
                            require(figure['source_id']==sid and figure['locator']==loc,'logged image hit source/locator differs')
                            point_id=str(uuid.uuid5(uuid.NAMESPACE_URL,hit['figure_occurrence_id']))
                            if figure_index.get('mode')=='sqlite':
                                with closing(sqlite3.connect(Path(figure_index['path']).resolve().as_uri()+'?mode=ro',uri=True)) as db:
                                    vector=db.execute('SELECT vector FROM vectors WHERE scope=? AND sha256=?',
                                        ('owner-private',figure['blob_sha256'])).fetchone()
                                require(vector is not None and len(vector[0])==768*4,'logged image hit not in booked GPU state')
                            else:
                                points=service('collections/'+collection+'/points',dict(ids=[point_id],with_payload=True,with_vector=False),figure=True)
                                require(len(points)==1 and points[0]['payload']['fingerprint']==receipt['fingerprint']
                                    and points[0]['payload']['record']['figure_id']==hit['figure_occurrence_id'],
                                    'logged image hit not in booked GPU collection')
                            allowed_figures.add(hit['figure_occurrence_id'])
                        if loc['kind']=='pdf-page':
                            reached.add((sid,loc['page']))
                            allowed_figures.update(f['figure_occurrence_id'] for f in reader.on_page(sid,loc))
                elif tool=='page_read':
                    reads[tool]+=1;loc=call['locator'];sid=call['source_id']
                    require((sid,loc['page']) in reached,'page access was not reached from permitted hits')
                    allowed_figures.update(f['figure_occurrence_id'] for f in reader.on_page(sid,loc))
                else:
                    reads[tool]+=1;require(call['figure_occurrence_id'] in allowed_figures,'figure access not reached from permitted hits/pages')
                    reader.read(call['figure_occurrence_id'],call['source_revision'],'owner-private')
            require(len(text_hits)<=10 and len(image_hits)<=10 and reads['page_read']<=10 and reads['figure_read']<=12,'matched retrieval/page/image budget exceeded')
            citation_ok=bool(answer['citations']);covered=set()
            for citation in answer['citations']:
                try:
                    figure=reader.read(citation['figure_occurrence_id'],citation['source_revision'],'owner-private')
                    require(figure['source_id']==citation['source_id']==q['source_id'] and
                            figure['locator']['page']==citation['page'] and citation['page'] in q['answer_pages'], 'unsupported answer citation')
                    require(figure['source_revision']=='sha256:'+q['original_sha256'],'answer figure is a different original revision')
                    require(citation['figure_occurrence_id'] in allowed_figures,'citation not reached during answer')
                    matched=[]
                    for index,gold in enumerate(q['figures']):
                        if gold['page']!=citation['page']:continue
                        box=pymupdf_rect(gold['rectangle']);actual=pymupdf_rect(figure['locator']['rectangle'])
                        if (box&actual).get_area()/max(1,box.get_area())>=.5:matched.append(index)
                    require(matched,'answer citation is unrelated artwork on the labelled page')
                    covered.update(matched)
                except (KeyError,ValueError):
                    invalid+=1;citation_ok=False
            citation_ok=citation_ok and len(covered)==len(q['figures'])
            score=reconciled_score(grades[0][aid],grades[1][aid]) if citation_ok and qid not in unresolved else 0
            scores[arm][qid]=score
            hits=text_hits+image_hits
            pages_hit[arm]+=int(any(h['source_id']==q['source_id'] and h['locator'].get('page') in q['answer_pages'] for h in hits))
            for selected,counter in ((text_hits,text_pages_hit),(image_hits,image_pages_hit)):
                counter[arm]+=int(any(h['source_id']==q['source_id'] and h['locator'].get('page') in q['answer_pages'] for h in selected))
            # Exact access is source+page+overlapping labelled figure region, not a caption hit alone.
            found=False
            for hit in image_hits:
                loc=hit['locator'];rect=loc.get('rectangle')
                if hit['source_id']!=q['source_id'] or rect is None:continue
                import pymupdf
                for gold in q['figures']:
                    if loc.get('page')==gold['page']:
                        box=pymupdf.Rect(gold['rectangle']);overlap=(box&pymupdf.Rect(rect)).get_area()/max(1,box.get_area())
                        found=found or overlap>=.5
            # Control can reach exact figures through the first ten text/page hits.
            if arm=='control':
                found=any((q['source_id'],g['page']) in reached and
                    any(f['locator']['rectangle'] and (pymupdf_rect(g['rectangle']) & pymupdf_rect(f['locator']['rectangle'])).get_area()/max(1,pymupdf_rect(g['rectangle']).get_area())>=.5
                        for f in reader.on_page(q['source_id'],{'kind':'pdf-page','page':g['page']})) for g in q['figures'])
            figures_hit[arm]+=int(found)
        correct={arm:sum(results.values()) for arm,results in scores.items()}
        wins=sum(scores['treatment'][q]>scores['control'][q] for q in questions)
        losses=sum(scores['treatment'][q]<scores['control'][q] for q in questions)
        result=dict(correct=correct,wins=wins,losses=losses,ties=24-wins-losses,
                    answer_page_access_any_tool=pages_hit,text_answer_page_hits_at_10=text_pages_hit,
                    figure_search_answer_page_hits_at_10=image_pages_hit['treatment'],
                    control_exact_figure_access_from_text_top_10=figures_hit['control'],
                    figure_search_exact_figure_hits_at_10=figures_hit['treatment'],invalid_locators=invalid)
        import numpy as np
        books=sorted({q['source_id'] for q in questions.values()})
        differences=[np.mean([scores['treatment'][qid]-scores['control'][qid] for qid,q in questions.items()
                              if q['source_id']==sid]) for sid in books]
        bootstrap=np.random.default_rng(RULE['bootstrap_seed']).choice(differences,
            size=(RULE['bootstrap_samples'],len(books)),replace=True).mean(axis=1)
        result['book_cluster_paired_difference_95_interval']=np.percentile(bootstrap,[2.5,97.5]).tolist()
        print('TRIAL MEASURED: '+json.dumps(result,sort_keys=True))
        passed=correct['treatment']>=RULE['minimum_correct'] and correct['treatment']>correct['control'] and invalid==0
        if require_pass:
            require(passed,'frozen one-subject pass rule did not pass')
        print(('PASS' if passed else 'FAIL')+': frozen one-subject trial by recomputed blind scores and source/figure citations')
        return result
    finally:
        evidence.__exit__()
        reader.close()


def pymupdf_rect(values):
    import pymupdf
    return pymupdf.Rect(values)


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--trial-dir',type=Path)
    ap.add_argument('--packet-dir',type=Path)
    args=ap.parse_args()
    try:check_trial(args.trial_dir,args.packet_dir)
    except (OSError,ValueError,KeyError) as error:
        print('PENDING/FAIL: '+str(error),file=sys.stderr);sys.exit(2)
