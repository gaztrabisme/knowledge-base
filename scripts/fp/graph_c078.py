#!/usr/bin/env python3
"""Propose C078 originals-based labels, review independently, then gate 12/12/12.

String absence only selects candidates; it is never an independent source label.
No graph/catalog write is performed. Blocked or rejected proposals remain drafts;
only a complete dual review passing the existing c078 gate publishes fixtures.json.
"""
import argparse
import copy
import json
from pathlib import Path
import sys

if __package__ in (None,''):
    sys.path.insert(0,str(Path(__file__).resolve().parents[2]))

from knowledge_base.evidence import EvidenceReader
from knowledge_base.graph.accept import c078, c078_result
from knowledge_base.graph.store import GraphStore
from knowledge_base.graph.tools import GraphTools
from scripts.fp.graph_review import (add_runner_arguments, bind_scope, original, reference,
    reviewers_from, runner_options, run_review, write_json, load_scopes, named_scopes, scope_binding, scope_hashes)

STATES=('missing','locked','failed','skipped','truncated','pending')


def propose(store,reader,scope,scope_sha256):
    scopes=bind_scope(store,scope,scope_sha256)
    tools=GraphTools(store,reader)
    members={u['unit_id']:u for u in store.rows('SELECT * FROM units')}
    # Only registered frozen scopes; never invent a small, convenient required set.
    named=named_scopes(scopes)
    named=sorted(named,key=lambda n:(len(n['required_units']),n['scope_id']))
    originals={}; units_by_scope={}
    def read_scope(n):
        if n['scope_id'] not in units_by_scope:
            opened=[]
            for uid in n['required_units']:
                if uid not in originals: originals[uid]=original(store,reader,members[uid])
                opened.append(originals[uid])
            units_by_scope[n['scope_id']]=opened
        return units_by_scope[n['scope_id']]
    nodes=store.rows('SELECT * FROM canonical_nodes ORDER BY node_id')
    by_node={n['node_id']:n for n in nodes}
    cases=[]; packets=[]; blockers=[]
    def request(topic,predicate,n):
        return dict(schema_version='mind-tool-request/v1',operation='coverage',context=store.context,
                    arguments=dict(topic=topic,requirement='predicate-linked support: '+predicate,predicate=predicate,
                                   scope=n['scope_id'],snapshot=store.snapshot))
    def add(kind,expected,req,n,*,assertion=None,base=None,overrides=None):
        index=sum(c['kind']==kind for c in cases)+1
        case=dict(case_id=f'{kind}-{index:02}',kind=kind,expected=expected,request=req,
                  original_text_checks={u['unit_id']:dict(content_sha256=u['content_sha256'],review_record='') for u in read_scope(n)},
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
            blockers.extend(local)
        packet=dict(packet_id=case['case_id'],kind='c078',scope_sha256=scope_binding(scope_sha256),
                    scope_sha256s=scope_hashes(scope_sha256),snapshot=store.snapshot,
                    profile=store.profile,case=copy.deepcopy(case),topic=by_node[req['arguments']['topic']],
                    originals=read_scope(n),scope_notes=n,processing_certificate=data['certificate'] if data else None,
                    blockers=local)
        if assertion is not None:
            packet['accepted_assertion']=assertion
            packet['endpoints']={side:by_node[assertion[side]] for side in ('subject','object')}
        cases.append(case); packets.append(packet)
        return case
    seen=set()
    for a in store.rows('SELECT * FROM trusted_assertions WHERE NOT negated ORDER BY id'):
        n=next((n for n in named if a['unit_id'] in n['required_units']),None)
        if n is None: continue
        req=request(a['subject'],a['predicate'],n)
        key=json.dumps(req,sort_keys=True)
        if key in seen: continue
        seen.add(key)
        add('known-present','supported',req,n,assertion=a)
        if sum(c['kind']=='known-present' for c in cases)==12: break
    negatives=[]
    for n in named:
        # Every required original is opened, hashed and supplied in full to BOTH reviewers.
        evs=read_scope(n)
        text='\n'.join(e['content'] for e in evs).casefold()
        sources={e['source_id'] for e in evs}
        ordered=sorted(nodes,key=lambda node:(node['namespace'] not in sources,node['node_id']))
        for node in ordered:
            aliases=[node['canonical_name']]+[r['alias_name'] for r in store.rows('SELECT alias_name FROM aliases WHERE node_id=?',[node['node_id']])]
            if any(not alias.strip() or alias.casefold() in text for alias in aliases): continue
            req=request(node['node_id'],'APPLIED_TO',n)
            cov=tools.coverage(node['node_id'],req['arguments']['requirement'],'APPLIED_TO',n['scope_id'])
            if cov['evidence']: continue
            # Unknown is preserved as a blocker, never silently changed to absence.
            case=add('no-support','no-indexed-evidence-in-scope',req,n)
            negatives.append((case,n)); break
        if len(negatives)==12: break
    for i,(base,n) in enumerate(negatives):
        add('incomplete','unknown',copy.deepcopy(base['request']),n,base=base['case_id'],
            overrides={n['required_units'][0]:STATES[i%len(STATES)]})
    counts={k:sum(c['kind']==k for c in cases) for k in ('known-present','no-support','incomplete')}
    shortfalls={k:12-v for k,v in counts.items() if v!=12}
    proposal=dict(schema_version='fp-c078-candidates/v1',status='candidate-only; not independent labels',
                  scope_sha256=scope_binding(scope_sha256),scope_sha256s=scope_hashes(scope_sha256),
                  label_author='',independent_checker='',cases=cases,
                  counts=counts,shortfalls=shortfalls,blockers=blockers,ready=not shortfalls and not blockers,
                  selection_method='supported: accepted exact non-negated assertions; absence: all aliases absent in all required original texts (proposal only), then full original-text dual review; incomplete: identical no-support request with ledger-only overrides')
    return proposal,packets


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
    for key in ('schema_version','status','counts','shortfalls','blockers','ready','selection_method'):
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
    add_runner_arguments(parser)
    args=parser.parse_args()
    scope=load_scopes(args.scope,args.approved_scope)
    with GraphStore(args.database) as store,EvidenceReader(args.catalog) as reader:
        proposal,packets=propose(store,reader,scope,args.approved_scope)
        result=run_fixtures(proposal,packets,args.output,reviewers_from(args),store,reader,args.approved_scope,**runner_options(args))
    print(json.dumps(dict(state=result['state'],counts=proposal['counts'],shortfalls=proposal['shortfalls'],
                         blocked_cases=len(proposal['blockers']),estimate=result.get('estimate')),sort_keys=True))
    return 0 if result['state'] in ('complete','dry-run') else 2


if __name__=='__main__':
    raise SystemExit(main())
