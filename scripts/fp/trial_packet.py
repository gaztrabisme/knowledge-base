"""Freeze and verify P5F authoring/reviewer artifacts before any figure run."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RULE = dict(questions=24, per_book=8, minimum_correct=20, strictly_beats_control=True,
            invalid_locators=0, remaining_disagreement_score=0, reconciliation_rounds=1,
            interval='book-cluster bootstrap percentile 95%',bootstrap_samples=10000,bootstrap_seed=20261015,
            render_scale=2)


def sha(path):
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def read(path):
    return json.loads(Path(path).read_text())


def validate_inputs(home, verify_originals=True):
    originals = {r['source_id']:r for r in read(home/'originals.json')}
    authored = read(home/'questions-labels.json')
    review = read(home/'astra-label-review.json')
    if authored['model'] != 'claude-fable-5-1' or review['model'] != 'gpt-6-astra':
        raise ValueError('trial reviewer identities differ')
    questions = authored['questions']
    ids = {q['id'] for q in questions}
    if len(questions) != 24 or len(ids) != 24:
        raise ValueError('trial requires 24 fresh uniquely identified questions')
    for sid, original in originals.items():
        if sum(q['source_id'] == sid for q in questions) != 8:
            raise ValueError('trial requires eight questions per named book')
        if verify_originals and sha(original['path']) != original['sha256']:
            raise ValueError('trial original changed')
    for q in questions:
        original = originals[q['source_id']]
        if q['source_revision'] != original['source_revision'] or q['original_sha256'] != original['sha256']:
            raise ValueError('trial question source differs')
        if not all(q.get(k) for k in ('question','answer_pages','figures','required_visual_facts',
                                     'gold_answer','supporting_spans','visually_dependent_reason')):
            raise ValueError('incomplete visual question/label')
        if not verify_originals:
            continue  # GPU consumes Gary-approved frozen bytes, not Mac file paths.
        import pymupdf
        with pymupdf.open(original['path']) as doc:
            for figure in q['figures']:
                page = figure['page']
                if page not in q['answer_pages'] or not 1 <= page <= len(doc) or not figure['printed_label']:
                    raise ValueError('invalid gold figure/page')
                rect = pymupdf.Rect(figure['rectangle'])
                if rect.is_empty or not doc[page-1].cropbox.contains(rect):
                    raise ValueError('invalid gold figure rectangle')
            for span in q['supporting_spans']:
                if not span['text'] or span['text'] not in doc[span['page']-1].get_text('text',sort=True):
                    raise ValueError('gold supporting span not exact on original page')
    reviews = review['reviews']
    if len(reviews) != 24 or {r['id'] for r in reviews} != ids:
        raise ValueError('Astra must check every label exactly once')
    if review['reconciliation_rounds'] != 1:
        raise ValueError('exactly one label reconciliation round required')
    for r in reviews:
        if r['verdict'] not in ('agree','unresolved') or not r['reason'] or not r['pages_inspected']:
            raise ValueError('incomplete every-label Astra review')
        question=next(q for q in questions if q['id']==r['id'])
        expected=set(question['answer_pages'])|{f['page'] for f in question['figures']}
        if not expected.issubset(set(r['pages_inspected'])):
            raise ValueError('Astra did not inspect every labelled answer/figure page')
    return questions, review


def freeze(home):
    validate_inputs(home)
    files = ['originals.json','questions-labels.json','astra-label-review.json',
             'fable-author.txt','author-prompt.txt','astra-label-prompt.txt','astra-label-raw.txt']
    record = dict(schema_version='fp/figure-trial-packet@1',rule=RULE,
                  protocol_sha256=sha(home.parent/'P5F-trial.md'),
                  files={name:sha(home/name) for name in files})
    target = home/'packet.json'
    if target.exists():
        raise ValueError('packet is immutable; archive a superseded packet explicitly before a new freeze')
    target.write_text(json.dumps(record,sort_keys=True,indent=2)+'\n')
    return sha(target)


def validate_frozen(home, require_approval=True, verify_originals=True):
    packet = read(home/'packet.json')
    if packet['rule'] != RULE or packet['protocol_sha256'] != sha(home.parent/'P5F-trial.md'):
        raise ValueError('frozen protocol/rule differs')
    required = {'originals.json','questions-labels.json','astra-label-review.json','fable-author.txt',
                'author-prompt.txt','astra-label-prompt.txt','astra-label-raw.txt'}
    if set(packet['files']) != required:
        raise ValueError('frozen packet files incomplete')
    for name, expected in packet['files'].items():
        if sha(home/name) != expected:
            raise ValueError('frozen packet file changed: '+name)
    validate_inputs(home,verify_originals=verify_originals)
    if require_approval:
        approval = read(home/'approval.json')
        if approval['approved_by'] != 'Gary' or approval['decision'] != 'APPROVED' or approval['packet_sha256'] != sha(home/'packet.json'):
            raise ValueError('Gary approval does not match frozen packet')
        from datetime import datetime
        if not datetime.fromisoformat(approval['approved_at']).tzinfo or not approval['provenance']:
            raise ValueError('Gary approval timestamp/provenance missing')
    return packet


if __name__ == '__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--freeze',action='store_true')
    args=ap.parse_args(); home=ROOT/'research/FP/units/P5F'
    try:
        print(freeze(home) if args.freeze else validate_frozen(home))
    except (OSError,ValueError,KeyError) as error:
        ap.exit(2,'PENDING: '+str(error)+'\n')
