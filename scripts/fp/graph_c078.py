#!/usr/bin/env python3
"""Propose C078 originals-based labels, review independently, then gate 12/12/12.

String absence only selects candidates; it is never an independent source label.
No graph/catalog write is performed. Blocked or rejected proposals remain drafts;
only a complete dual review passing the existing c078 gate publishes fixtures.json.
"""
import argparse
import copy
from collections import defaultdict
import json
from pathlib import Path
import sys

if __package__ in (None,''):
    sys.path.insert(0,str(Path(__file__).resolve().parents[2]))

from knowledge_base.evidence import EvidenceReader
from knowledge_base.graph.accept import C078_STANDING_GAPS, c078, c078_result
from knowledge_base.graph.store import GraphStore
from knowledge_base.graph.tools import GraphTools
from scripts.fp.graph_review import (add_runner_arguments, bind_scope, original, reference,
    reviewers_from, runner_options, run_review, write_json, load_scopes, named_scopes, scope_binding, scope_hashes,
    select_assertions, prompt, prompt_bytes, DEFAULT_MAX_PROMPT_BYTES)

STATES=('missing','locked','failed','skipped','truncated','pending')


def propose(store,reader,scope,scope_sha256,*,max_prompt_bytes=DEFAULT_MAX_PROMPT_BYTES,resume_from=None):
    if type(max_prompt_bytes) is not int or max_prompt_bytes<=0:
        raise ValueError('positive prompt byte cap required')
    scopes=bind_scope(store,scope,scope_sha256)
    tools=GraphTools(store,reader)
    members={u['unit_id']:u for u in store.rows('SELECT * FROM units')}
    # Only registered frozen scopes; never invent a small, convenient required set.
    named=named_scopes(scopes)
    named=sorted(named,key=lambda n:(len(n['required_units']),n['scope_id']))
    originals={}; units_by_scope={}
    def read_unit(uid):
        if uid not in originals: originals[uid]=original(store,reader,members[uid])
        return originals[uid]
    def read_scope(n):
        if n['scope_id'] not in units_by_scope:
            units_by_scope[n['scope_id']]=[read_unit(uid) for uid in n['required_units']]
        return units_by_scope[n['scope_id']]
    nodes=store.rows('SELECT * FROM canonical_nodes ORDER BY node_id')
    by_node={n['node_id']:n for n in nodes}
    cases=[]; packets=[]; blockers=[]; size_blocked=[]
    previous_cases=[]
    if resume_from is not None:
        previous_cases=json.loads((Path(resume_from)/'candidates.json').read_text())['cases']
    def request(topic,predicate,n):
        return dict(schema_version='mind-tool-request/v1',operation='coverage',context=store.context,
                    arguments=dict(topic=topic,requirement='predicate-linked support: '+predicate,predicate=predicate,
                                   scope=n['scope_id'],snapshot=store.snapshot))
    def add(kind,expected,req,n,*,assertion=None,base=None,overrides=None):
        index=sum(c['kind']==kind for c in cases)+1
        evs=read_scope(n) if assertion is None else [read_unit(assertion['unit_id'])]
        case=dict(case_id=f'{kind}-{index:02}',kind=kind,expected=expected,request=req,
                  original_text_checks={u['unit_id']:dict(content_sha256=u['content_sha256'],review_record='') for u in evs},
                  independent_review_record='')
        if base is not None: case.update(base_case_id=base,ledger_overrides=overrides)
        response=c078_result(tools,case)
        data=response['data']
        actual=data['conclusion'] if data else None
        case['case_result']=dict(conclusion=actual,stated_limits=data['stated_limits'] if data else [])
        local=[]
        if actual!=expected:
            local.append(dict(case_id=case['case_id'],expected=expected,observed=actual,
                              reason='current processing/review certificate cannot establish proposed label',
                              certificate=data['certificate'] if data else None,errors=response['metadata']['errors']))
        packet=dict(packet_id=case['case_id'],kind='c078',scope_sha256=scope_binding(scope_sha256),
                    scope_sha256s=scope_hashes(scope_sha256),snapshot=store.snapshot,
                    profile=store.profile,case=copy.deepcopy(case),topic=by_node[req['arguments']['topic']],
                    originals=evs,scope_notes=n,processing_certificate=data['certificate'] if data else None,
                    blockers=local)
        if assertion is not None:
            ev=evs[0]
            if (type(assertion['char_start']) is not int or type(assertion['char_end']) is not int
                    or not 0<=assertion['char_start']<assertion['char_end']<=len(ev['content'])
                    or ev['content'][assertion['char_start']:assertion['char_end']]!=assertion['quote']):
                raise ValueError('accepted assertion quote is not exact in original text')
            packet['accepted_assertion']=assertion
            packet['endpoints']={side:by_node[assertion[side]] for side in ('subject','object')}
        size=prompt_bytes(prompt(packet))
        if size>max_prompt_bytes:
            size_blocked.append(dict(case_id=case['case_id'],kind=kind,status='blocked',
                request=req,assertion_id=assertion['id'] if assertion is not None else None,
                passage_count=len(evs),prompt_bytes=size,max_prompt_bytes=max_prompt_bytes))
            return None
        blockers.extend(local)
        cases.append(case); packets.append(packet)
        return case
    seen=set()
    for a in store.rows('SELECT * FROM trusted_assertions WHERE NOT negated ORDER BY id'):
        n=next((n for n in named if a['unit_id'] in n['required_units']),None)
        if n is None: continue
        req=request(a['subject'],a['predicate'],n)
        key=json.dumps(req,sort_keys=True)
        if key in seen: continue
        if add('known-present','supported',req,n,assertion=a) is not None:
            seen.add(key)
        if sum(c['kind']=='known-present' for c in cases)==12: break
    # One deterministic alias-absent topic/APPLIED_TO candidate per frozen scope,
    # as before. Rank the whole pool, rather than stopping at the first 12 scopes.
    aliases=defaultdict(list)
    for row in store.rows('SELECT node_id,alias_name FROM aliases'):
        aliases[row['node_id']].append(row['alias_name'])
    pending=defaultdict(list)
    for row in store.rows("SELECT id,unit_id FROM assertions WHERE semantic_state='pending' ORDER BY id"):
        pending[row['unit_id']].append(row['id'])
    eligible={a['id'] for a in select_assertions(store)}
    candidates=[]
    for n in named:
        # Every required original is opened, hashed and supplied in full to BOTH reviewers.
        evs=read_scope(n)
        text='\n'.join(e['content'] for e in evs).casefold()
        sources={e['source_id'] for e in evs}
        ordered=sorted(nodes,key=lambda node:(node['namespace'] not in sources,node['node_id']))
        for node in ordered:
            names=[node['canonical_name']]+aliases[node['node_id']]
            if any(not alias.strip() or alias.casefold() in text for alias in names): continue
            req=request(node['node_id'],'APPLIED_TO',n)
            cov=tools.coverage(node['node_id'],req['arguments']['requirement'],'APPLIED_TO',n['scope_id'])
            if cov['evidence'] or cov['ambiguities']: continue
            cert=cov['certificate']
            ids=sorted({aid for uid in n['required_units'] for aid in pending[uid]})
            structural=[g for g in cert['omissions'] if g.startswith(('relation requires ontology/structural review:', 'unmapped'))]
            # Forecast eligibility only. Keep every original certificate omission
            # intact; actual labels still go through c078_result and the full gate.
            review_gap={f'{len(ids)} assertions await semantic review'} if ids else set()
            persisted={g for uid in n['required_units'] for g in json.loads(members[uid]['omissions'])}
            remaining=[g for g in cert['omissions'] if g not in C078_STANDING_GAPS
                       and (g not in review_gap or g in persisted)]
            stage=cert['processing']
            if (stage['state'] not in ('completed','valid-empty') or stage['errors']
                    or stage['completed']['value']!=len(n['required_units'])):
                remaining.append('required processing incomplete or has errors')
            if not set(ids)<=eligible:
                remaining.append('pending assertions not eligible for exact semantic review')
            candidates.append(dict(scope=n['scope_id'],books=sorted(sources),predicate='APPLIED_TO',
                topic=node['node_id'],required_units=list(n['required_units']),pending_assertion_ids=ids,
                pending_assertion_count=len(ids),structural_or_unmapped_items=structural,
                certifiable_after_review=not remaining,remaining_blockers=remaining,certificate=cert))
            break
    previous_absence={json.dumps(c['request'],sort_keys=True):i for i,c in enumerate(previous_cases) if c['kind']=='no-support'}
    def candidate_rank(c):
        req=request(c['topic'],c['predicate'],by_scope[c['scope']])
        return (previous_absence.get(json.dumps(req,sort_keys=True),len(previous_cases)),
                len(c['required_units']),c['pending_assertion_count'],c['scope'],c['topic'])
    by_scope={n['scope_id']:n for n in named}
    ranked=sorted((c for c in candidates if c['certifiable_after_review']),key=candidate_rank)
    negatives=[]; chosen=[]
    for candidate in ranked:
        n=by_scope[candidate['scope']]
        case=add('no-support','no-indexed-evidence-in-scope',request(candidate['topic'],candidate['predicate'],n),n)
        if case is None: continue
        twin=add('incomplete','unknown',copy.deepcopy(case['request']),n,base=case['case_id'],
            overrides={n['required_units'][0]:STATES[len(negatives)%len(STATES)]})
        if twin is None:
            cases.pop(); packets.pop()
            blockers[:]=[b for b in blockers if b['case_id']!=case['case_id']]
            continue
        negatives.append((case,n))
        chosen.append(dict(case_id=case['case_id'],**{k:v for k,v in candidate.items() if k!='certificate'},
            reason='eligible prior absence requests retained on resume; otherwise prefer required-unit count, pending assertion count, scope ID, topic ID; both full-scope prompts must fit cap'))
        if len(chosen)==12: break
    groups=[]
    for book in sorted({u['source_id'] for u in members.values()}):
        pool=[c for c in candidates if book in c['books']]
        groups.append(dict(book=book,predicate='APPLIED_TO',candidates=len(pool),
            clean_candidates=sum(not c['structural_or_unmapped_items'] for c in pool),
            certifiable_after_review_candidates=sum(c['certifiable_after_review'] for c in pool),
            selected=sum(book in c['books'] for c in chosen)))
    selection=dict(candidate_definition='one alias-absent topic/APPLIED_TO request per registered frozen scope; multi-book scopes count in each constituent book',
        frozen_scopes=len(named),candidates=len(candidates),
        clean_candidates=sum(not c['structural_or_unmapped_items'] for c in candidates),
        certifiable_after_review_candidates=len(ranked),requested=12,selected=len(chosen),shortfall=max(0,12-len(chosen)),
        by_book_predicate=groups,chosen=chosen,excluded=[c for c in candidates if not c['certifiable_after_review']])
    order={'known-present':0,'no-support':1,'incomplete':2}
    cases.sort(key=lambda c:order[c['kind']]); packets.sort(key=lambda p:order[p['case']['kind']])
    counts={k:sum(c['kind']==k for c in cases) for k in ('known-present','no-support','incomplete')}
    shortfalls={k:12-v for k,v in counts.items() if v!=12}
    proposal=dict(schema_version='fp-c078-candidates/v1',status='candidate-only; not independent labels',
                  scope_sha256=scope_binding(scope_sha256),scope_sha256s=scope_hashes(scope_sha256),
                  label_author='',independent_checker='',cases=cases,
                  counts=counts,shortfalls=shortfalls,blockers=blockers,ready=not shortfalls and not blockers,
                  max_prompt_bytes=max_prompt_bytes,size_blocked_cases=size_blocked,
                  absence_selection=selection,
                  selection_method='supported: accepted exact non-negated assertion evidence units and scope notes; absence: one alias-absent candidate per frozen scope, require certifiability after pending reviews, prefer few required units, retain eligible prior selections on resume, full original-text dual review; incomplete: identical no-support request with ledger-only overrides; oversized proposals blocked and replaced')
    return proposal,packets


def review_prerequisites(store, proposal):
    """Exact pending IDs needed by chosen absence cases and their incomplete twins."""
    cases=[c for c in proposal['cases'] if c['kind'] in ('no-support','incomplete')]
    units={uid for c in cases for uid in c['original_text_checks']}
    rows=[]
    for a in store.rows("SELECT a.id,a.unit_id,u.source_id FROM assertions a JOIN units u ON a.unit_id=u.unit_id WHERE a.semantic_state='pending' ORDER BY a.id"):
        if a['unit_id'] in units:
            rows.append(dict(assertion_id=a['id'],unit_id=a['unit_id'],book=a['source_id'],
                             case_ids=[c['case_id'] for c in cases if a['unit_id'] in c['original_text_checks']]))
    return dict(schema_version='fp-c078-review-prerequisites/v1',
        scope_sha256=proposal['scope_sha256'],scope_sha256s=proposal['scope_sha256s'],
        snapshot=store.snapshot,profile=store.profile,assertion_ids=[r['assertion_id'] for r in rows],
        assertion_count=len(rows),assertions=rows,
        estimate=dict(method='measured 33,000 tokens per reviewer call; two initial calls per assertion; excludes repairs/reconciliation and is not a bound',
            tokens_per_reviewer_call=33_000,initial_calls_per_assertion=2,initial_calls=2*len(rows),
            estimated_initial_tokens=66_000*len(rows)))


def run_fixtures(proposal,packets,output,reviewers,store,reader,scope_sha256,**options):
    # Do not spend calls on known failing coverage states. Dry-run still writes all packets.
    if not proposal['ready'] and not options.get('dry_run',False):
        output=Path(output); output.mkdir(parents=True,exist_ok=False)
        write_json(output/'candidates.json',proposal)
        result=dict(state='prerequisite-stop',shortfalls=proposal['shortfalls'],blockers=proposal['blockers'])
        write_json(output/'run.json',result)
        return result
    result=run_review(packets,output,reviewers,**options)
    output=Path(output).resolve()
    write_json(output/'candidates.json',proposal)
    if result['state']!='complete': return result
    if any(d['verdict']!='accepted' for d in result['decisions']):
        result['state']='labels-rejected'
        write_json(output/'run.json',result)
        return result
    fixture=copy.deepcopy(proposal)
    for key in ('schema_version','status','counts','shortfalls','blockers','ready','selection_method','absence_selection',
                'max_prompt_bytes','size_blocked_cases'):
        fixture.pop(key,None)
    fixture.update(label_author=reviewers[0].name,independent_checker=reviewers[1].name)
    by_id={d['packet_id']:d for d in result['decisions']}
    for case in fixture['cases']:
        path=output/'case-reviews'/(case['case_id']+'.json')
        write_json(path,dict(scope_sha256=scope_binding(scope_sha256),scope_sha256s=scope_hashes(scope_sha256),
                             case_id=case['case_id'],decision=by_id[case['case_id']],
                             call_records=[c for c in result['calls'] if c['packet_id']==case['case_id']]))
        case['independent_review_record']=reference(path)
        for check in case['original_text_checks'].values(): check['review_record']=reference(path)
    # Verify the authoritative C078 text-review gate BEFORE publishing the final name.
    staged=output/'fixtures.checking.json'; write_json(staged,fixture)
    try: c078(staged,GraphTools(store,reader),scope_binding(scope_sha256))
    except (ValueError,KeyError,TypeError) as exc:
        result.update(state='fixture-gate-stop',fixture_error=str(exc))
        write_json(output/'run.json',result)
        return result
    staged.rename(output/'fixtures.json')
    result['fixtures']=reference(output/'fixtures.json')
    write_json(output/'run.json',result)
    return result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--database',required=True,type=Path)
    parser.add_argument('--catalog',type=Path)
    parser.add_argument('--scope',required=True,type=Path,action='append',help='repeat for every build input scope')
    parser.add_argument('--approved-scope',required=True,action='append',help='repeat hashes in the same order as --scope')
    parser.add_argument('--output',required=True,type=Path)
    parser.add_argument('--review-prerequisites',type=Path,help='write the exact pending assertion IDs and measured initial token estimate to a new JSON file')
    add_runner_arguments(parser)
    args=parser.parse_args()
    if args.review_prerequisites is not None and args.review_prerequisites.exists():
        raise FileExistsError(args.review_prerequisites)
    scope=load_scopes(args.scope,args.approved_scope)
    with GraphStore(args.database) as store,EvidenceReader(args.catalog) as reader:
        proposal,packets=propose(store,reader,scope,args.approved_scope,
                                max_prompt_bytes=args.max_prompt_bytes,resume_from=args.resume_from)
        prerequisites=review_prerequisites(store,proposal)
        result=run_fixtures(proposal,packets,args.output,reviewers_from(args),store,reader,args.approved_scope,**runner_options(args))
        if args.review_prerequisites is not None: write_json(args.review_prerequisites,prerequisites)
    print(json.dumps(dict(state=result['state'],counts=proposal['counts'],shortfalls=proposal['shortfalls'],
                         blocked_cases=len(proposal['blockers']),estimate=result.get('estimate'),
                         size_blocked_cases=proposal['size_blocked_cases'],resume=result.get('resume'),
                         absence_selection={k:v for k,v in proposal['absence_selection'].items() if k!='excluded'},
                         review_prerequisites=dict(assertion_count=prerequisites['assertion_count'],estimate=prerequisites['estimate'])),sort_keys=True))
    return 0 if result['state'] in ('complete','dry-run') else 2


if __name__=='__main__':
    raise SystemExit(main())
