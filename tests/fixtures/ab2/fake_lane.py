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
    return {**{k: original[k] for k in ('unit_id', 'passage_id', 'source_id', 'revision', 'locator', 'content_sha256')},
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
        sources = sorted({o['source_id'] for o in source_originals})
        state = slot['expected_state']
        q = dict(qid=slot['qid'], **{'class': slot['class']}, wording='What is supported in this explicitly bounded preserved-text scope?',
            source_ids=sources, source_revisions={o['source_id']: o['revision'] for o in source_originals},
            required_unit_ids=scope['required_unit_ids'], scope_id=slot['scope_id'], requirement_set_id=slot['requirement_set_id'],
            origin=dict(kind='new', original_qid=None, original_path=None, edits=[]), source_group_id=sources[0])
        label = dict(qid=q['qid'], source_group_id=q['source_group_id'], expected_state=state,
            required_atomic_claims=[] if state == 'no_support' else [dict(claim_id='c1', text='A source-grounded claim.',
            direction='method to problem', negated=False, conditions='bounded source revision', evidence=[ref(source_originals[0])])],
            acceptable_alternatives=[], evidence=[ref(o, state == 'no_support') for o in source_originals],
            scope_qualifications=dict(scope_id=q['scope_id'], processing_basis='preserved-original-text-read',
            limitations=['Only these preserved text passages; parse/extraction pending; no images.']))
        items.append(dict(question=q, label=label))
    review = dict(items=items)
elif message['role'] == 'reconcile':
    items = copy.deepcopy(packet['items'])
    for i in items:
        i['question']['wording'] += ' Reconciled.'
    review = dict(items=items, resolutions=[dict(qid=i['question']['qid'], reason='Clarified scope wording from originals.') for i in items])
else:
    findings = []
    for item in packet['items']:
        q, label = item['question'], item['label']
        scope = scopes[q['scope_id']]
        dispute = q['qid'] == 'ab2-lookup-001' and (args.mode == 'unresolved' or
            args.mode == 'dispute' and 'Reconciled.' not in q['wording'])
        evidence = [ref(o, label['expected_state'] == 'no_support') for o in originals if o['passage_id'] in scope['passage_ids']]
        findings.append(dict(qid=q['qid'], verdict='revise' if dispute else 'accept', reason='Bounded original-text check.',
            claim_checks=[dict(claim_id=c['claim_id'], verdict='supported', reason='Exact evidence.', evidence=c['evidence'])
            for c in label['required_atomic_claims']], scope_check=dict(scope_id=q['scope_id'], complete=True,
            checked_passage_ids=scope['passage_ids'], qualifications='All bounded originals read; pending extraction retained.'), evidence=evidence))
    review = dict(packet_sha256=message['packet_sha256'], findings=findings)
if args.mode == 'invalid' or args.mode == 'repair' and 'validation_error' not in message:
    review = {}
usage = dict(input_tokens=100, output_tokens=50)
if args.mode == 'missing-usage':
    usage = None
if args.mode == 'overspend':
    usage = dict(input_tokens=10**9, output_tokens=1)
print(json.dumps(dict(review=review, usage=usage)))
