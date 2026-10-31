"""Deterministic transport fixture. Never imports or invokes a model client."""
import argparse
import copy
import json
from pathlib import Path
import sys

parser = argparse.ArgumentParser()
parser.add_argument('--mode', default='accept')
args = parser.parse_args()
message = json.load(sys.stdin)
packet = message['packet']
assert not list(Path.cwd().iterdir()), 'runner must use a fresh empty cwd'
assert not set(packet) & {'graph', 'answers', 'author_transcript', 'author_reasoning'}
originals = packet['originals']
scopes = {s['scope_id']: s for s in packet['scope_ledger']}

def ref(original, empty=False):
    fields = (('passage_id',) if message['role'] == 'check' else
        ('unit_id', 'passage_id') if message['role'] == 'author' else
        ('unit_id', 'passage_id', 'source_id', 'revision', 'locator', 'content_sha256'))
    return {**{k: original[k] for k in fields},
            'char_start': 0, 'char_end': 0 if empty else min(12, len(original['content'])),
            'quote': '' if empty else original['content'][:12]}

if message['role'] == 'tasks':
    tasks = {}
    for slot in packet['slots']:
        scope = scopes[slot['scope_id']]
        original = next(o for o in originals if o['passage_id'] in scope['passage_ids'])
        tasks[slot['requirement_set_id']] = dict(requirement_set_id=slot['requirement_set_id'], scope_id=slot['scope_id'],
            task='Assess evidence for the method.', requirements=[dict(requirement_id='r1', kind='implementation',
            text='Identify the bounded implementation support.', evidence=[ref(original)])])
    review = dict(requirement_sets=list(tasks.values()))
elif message['role'] == 'author':
    items = []
    for slot in packet['slots']:
        scope = scopes[slot['scope_id']]
        source_originals = [o for o in originals if o['passage_id'] in scope['passage_ids']]
        state = slot['expected_state']
        q = dict(qid=slot['qid'], wording='What is supported in this explicitly bounded preserved-text scope?')
        label = dict(expected_state=state,
            required_atomic_claims=[] if state == 'no_support' else [dict(claim_id='c1', text='A source-grounded claim.',
            direction='method to problem', negated=False, conditions='bounded source revision', evidence=[ref(source_originals[0])])],
            acceptable_alternatives=[], evidence=[ref(o, True) for o in source_originals] if state == 'no_support' else [ref(source_originals[0])],
            scope_qualifications=dict(limitations=['Only these preserved text passages; parse/extraction pending; no images.']))
        items.append(dict(question=q, label=label))
    review = dict(items=items)
elif message['role'] == 'reconcile':
    items = copy.deepcopy(packet['items'])
    for i in items:
        i['question']['wording'] += ' Reconciled.'
        i['question'] = {k: i['question'][k] for k in ('qid', 'wording')}
        label = i['label']
        for key in ('qid', 'source_group_id'):
            del label[key]
        label['scope_qualifications'] = dict(limitations=label['scope_qualifications']['limitations'])
        for evidence in [label['evidence']] + [c['evidence'] for c in label['required_atomic_claims']]:
            for n, r in enumerate(evidence):
                evidence[n] = {k: r[k] for k in ('unit_id', 'passage_id', 'char_start', 'char_end', 'quote')}
    review = dict(items=items, resolutions=[dict(qid=i['question']['qid'], reason='Clarified scope wording from originals.') for i in items])
else:
    findings = []
    for item in packet['items']:
        q, label = item['question'], item['label']
        scope = scopes[q['scope_id']]
        dispute = q['qid'] == 'ab2-lookup-001' and (args.mode == 'unresolved' or
            args.mode == 'dispute' and 'Reconciled.' not in q['wording'])
        if args.mode == 'two-disputes' and any(s['qid'] == 'ab2-lookup-001' for s in packet['slots']) and 'Reconciled.' not in q['wording']:
            dispute = True
        if args.mode == 'large-dispute' and any(s['qid'] == 'ab2-lookup-001' for s in packet['slots']):
            dispute = True
        evidence = [ref(o, label['expected_state'] == 'no_support') for o in originals if o['passage_id'] in scope['passage_ids']]
        findings.append(dict(qid=q['qid'], verdict='revise' if dispute else 'accept',
            reason='x' * 100_000 if args.mode == 'large-dispute' and dispute else 'Bounded original-text check.',
            claim_checks=[dict(claim_id=c['claim_id'], verdict='supported', reason='Exact evidence.',
            evidence=[{k: r[k] for k in ('passage_id', 'char_start', 'char_end', 'quote')} for r in c['evidence']])
            for c in label['required_atomic_claims']], scope_check=dict(scope_id=q['scope_id'], complete=True,
            checked_passage_ids=scope['passage_ids'], qualifications='All bounded originals read; pending extraction retained.'), evidence=evidence))
    review = dict(packet_sha256=message['packet_sha256'], findings=findings)
if message['role'] == 'reconcile' and args.mode == 'reverse':
    review['items'].reverse()
    review['resolutions'].reverse()
if message['role'] == 'check' and args.mode == 'two-disputes':
    review['findings'].reverse()
if message['role'] == 'check' and 'validation_error' not in message:
    if args.mode == 'invent-claims':
        for finding in review['findings']:
            finding['claim_checks'] = [dict(claim_id='invented', verdict='supported', reason='Invented ID.', evidence=[])]
    elif args.mode == 'omit-claims':
        for finding in review['findings']:
            finding['claim_checks'] = []
if args.mode == 'invalid' or args.mode == 'repair' and 'validation_error' not in message:
    review = {}
usage = dict(input_tokens=100, output_tokens=50)
if args.mode == 'missing-usage':
    usage = None
if args.mode == 'overspend':
    usage = dict(input_tokens=10**9, output_tokens=1)
if args.mode == 'overrun':
    usage = dict(input_tokens=30_000, output_tokens=100_000)
print(json.dumps(dict(review=review, usage=usage)))
