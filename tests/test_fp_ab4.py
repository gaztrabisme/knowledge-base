"""AB4 authored content versus harness-owned scope; no model clients."""
import copy
from unittest.mock import patch

import pytest

from scripts.fp import ab_common as C
from scripts.fp import ab_questions as Q
from test_fp_ab import Reader, command, curation_fixture


@pytest.fixture
def case():
    curation, evidence = curation_fixture()
    bundle = Q.prepare_bundle(curation, Reader(evidence))
    slot = Q.slots_for(bundle)[0]
    original = bundle['originals'][0]
    ref = {k: original[k] for k in ('unit_id', 'passage_id')}
    ref.update(char_start=0, char_end=12, quote=original['content'][:12])
    item = dict(question=dict(qid=slot['qid'], wording='What method addresses problem B?'),
                label=dict(expected_state='answer', required_atomic_claims=[dict(
                    claim_id='c1', text='Method A addresses B under C.', direction='A to B',
                    negated=False, conditions='C', evidence=[copy.deepcopy(ref)])],
                    acceptable_alternatives=[], evidence=[ref],
                    scope_qualifications=dict(limitations=['Bounded text; other modalities omitted.'])))
    return curation, bundle, slot, item


def test_one_unit_witness_keeps_full_scope_and_records_every_fill(case):
    _, bundle, slot, raw = case
    before, audit = copy.deepcopy(raw), []
    item, = C.materialize_items([raw], [slot], bundle, {}, audit=audit)
    assert raw == before
    assert len(item['question']['required_unit_ids']) == 4
    assert item['question']['required_unit_ids'] == bundle['scopes'][0]['required_unit_ids']
    assert len(item['label']['evidence']) == 1
    C.validate_items([item], [slot], bundle, {})
    record, = audit
    assert record['slot_sha256'] == C.sha(C.encoded(slot))
    assert record['scope_sha256'] == C.sha(C.encoded(bundle['scopes'][0]))
    assert record['item_sha256'] == C.sha(C.encoded(item))
    assert record['filled_fields']['/question/required_unit_ids'] == bundle['scopes'][0]['required_unit_ids']

    def walk(old, new, path=''):
        if isinstance(new, dict):
            for key, value in new.items():
                pointer = path + '/' + key
                if key not in old:
                    assert record['filled_fields'][pointer] == value
                else:
                    walk(old[key], value, pointer)
        elif isinstance(new, list):
            for n, value in enumerate(new):
                walk(old[n], value, path + '/' + str(n))
        else:
            assert old == new
    walk(raw, item)


@pytest.mark.parametrize('path,key', [
    ('question', key) for key in ('class', 'scope_id', 'required_unit_ids', 'source_ids',
        'source_revisions', 'requirement_set_id', 'origin', 'source_group_id')
] + [('label', 'qid'), ('label', 'source_group_id'),
     ('scope', 'scope_id'), ('scope', 'processing_basis'),
     ('ref', 'source_id'), ('ref', 'revision'), ('ref', 'locator'), ('ref', 'content_sha256')])
def test_model_cannot_supply_harness_owned_fields(case, path, key):
    _, bundle, slot, raw = case
    full, = C.materialize_items([raw], [slot], bundle, {})
    def target(item):
        return (item['label']['scope_qualifications'] if path == 'scope' else
                item['label']['evidence'][0] if path == 'ref' else item[path])
    target(raw)[key] = target(full)[key]  # Even a correct redundant value is forbidden.
    with pytest.raises(ValueError):
        C.materialize_items([raw], [slot], bundle, {})


@pytest.mark.parametrize('fault', ['unknown-qid', 'wrong-state', 'outside-unit', 'unknown-passage',
                                  'unit-passage-mismatch', 'quote', 'offset', 'missing-claims',
                                  'empty-claim-witness', 'missing-limitations', 'extra-field'])
def test_authored_content_and_evidence_stay_strict(case, fault):
    _, bundle, slot, raw = case
    label, ref = raw['label'], raw['label']['evidence'][0]
    if fault == 'unknown-qid':
        raw['question']['qid'] = 'unassigned'
    elif fault == 'wrong-state':
        label['expected_state'] = 'unknown'
    elif fault == 'outside-unit':
        other = next(o for o in bundle['originals'] if o['unit_id'] not in bundle['scopes'][0]['required_unit_ids'])
        ref.update(unit_id=other['unit_id'], passage_id=other['passage_id'])
    elif fault == 'unknown-passage':
        ref['passage_id'] = 'not-a-passage'
    elif fault == 'unit-passage-mismatch':
        ref['unit_id'] = bundle['scopes'][0]['required_unit_ids'][1]
    elif fault == 'quote':
        ref['quote'] = 'forged quote'
    elif fault == 'offset':
        ref['char_end'] = 100_000
    elif fault == 'missing-claims':
        label['required_atomic_claims'] = []
    elif fault == 'empty-claim-witness':
        label['required_atomic_claims'][0]['evidence'] = []
    elif fault == 'missing-limitations':
        label['scope_qualifications']['limitations'] = []
    else:
        raw['extra'] = 'forbidden'
    audit = []
    with pytest.raises(ValueError):
        C.materialize_items([raw], [slot], bundle, {}, audit=audit)
    assert audit == []


def test_all_assigned_qids_are_required_exactly_once(case):
    _, bundle, slot, raw = case
    for items in ([], [raw, copy.deepcopy(raw)]):
        with pytest.raises(ValueError):
            C.materialize_items(items, [slot], bundle, {})
    second = copy.deepcopy(slot)
    second['qid'] = 'another-slot'
    with pytest.raises(ValueError, match='duplicate/unexpected qid'):
        C.materialize_items([raw, copy.deepcopy(raw)], [slot, second], bundle, {})


def test_continuation_can_support_answer_but_no_support_needs_every_passage(case):
    _, bundle, slot, raw = case
    continuation = copy.deepcopy(bundle['originals'][0])
    continuation['passage_id'] = 'continuation'
    bundle['originals'].append(continuation)
    bundle['scopes'][0]['passage_ids'].append('continuation')
    for ref in [raw['label']['evidence'][0], raw['label']['required_atomic_claims'][0]['evidence'][0]]:
        ref['passage_id'] = 'continuation'
    C.materialize_items([raw], [slot], bundle, {})
    slot['class'], slot['expected_state'] = 'coverage', 'no_support'
    raw['label']['expected_state'], raw['label']['required_atomic_claims'] = 'no_support', []
    raw['label']['evidence'] = [dict(unit_id=o['unit_id'], passage_id=o['passage_id'],
        char_start=0, char_end=0, quote='') for o in bundle['originals']
        if o['passage_id'] in bundle['scopes'][0]['passage_ids']]
    C.materialize_items([raw], [slot], bundle, {})
    raw['label']['evidence'].pop()
    with pytest.raises(ValueError, match='every preserved scope original'):
        C.materialize_items([raw], [slot], bundle, {})


def test_reconcile_and_author_share_authored_schema_and_full_records_remain_strict(case):
    _, bundle, slot, raw = case
    assert C.schema('author')['properties']['items'] == C.schema('reconcile')['properties']['items']
    with pytest.raises(ValueError):
        C.check_schema(raw, 'item')
    slot['class'], slot['requirement_set_id'] = 'gap_review', 'task-fixed-first'
    with pytest.raises(ValueError, match='task must precede'):
        C.materialize_items([raw], [slot], bundle, {})


@pytest.mark.parametrize('narrowed', [False, True])
def test_legacy_replay_is_strict_and_keeps_measurements_without_rewriting(tmp_path, case, narrowed):
    curation, bundle, _, _ = case
    old = Q.new_output(tmp_path / 'old')
    Q.prepare(curation, bundle, old, execute=True, fable_command=command(), runner_options=dict(max_calls=1))
    base = old / 'label_review/author/calls/0001'
    value = C.load(base / 'stdout.txt')
    slots = C.load(base / 'prompt.json')['packet']['slots']
    value['review']['items'] = C.materialize_items(value['review']['items'], slots, bundle, {})
    if narrowed:
        for item in value['review']['items']:
            item['question']['required_unit_ids'] = item['question']['required_unit_ids'][:1]
    C.write(base / 'schema.json', C.legacy_author_schema())
    C.write(base / 'stdout.txt', value)
    run_path = old / 'label_review/author/run.json'
    run = C.load(run_path)
    run['calls'][0]['stdout_sha256'] = C.sha((base / 'stdout.txt').read_bytes())
    C.write(run_path, run)
    before = {str(p.relative_to(old)): p.read_bytes() for p in old.rglob('*') if p.is_file()}
    new = Q.new_output(tmp_path / 'new')
    with patch('subprocess.run', side_effect=AssertionError('NO MODEL CALL')):
        report = Q.prepare(curation, bundle, new, resume_from=old)
    assert report['reused_items'] == (0 if narrowed else 2)
    replay = C.load(new / 'resume.json')
    assert replay['measurements'][0]['questions'] == 2
    assert replay['prior_tokens_charged'] == run['tokens_charged']
    if narrowed:
        assert 'scope required units' in replay['calls'][0]['validation_error']
    assert before == {str(p.relative_to(old)): p.read_bytes() for p in old.rglob('*') if p.is_file()}
