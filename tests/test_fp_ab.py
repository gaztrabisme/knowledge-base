"""AB2 synthetic contracts; all subprocesses are deterministic fake commands."""
import copy
import json
from pathlib import Path
import shlex
import sys
from unittest.mock import patch

import pytest

from scripts.fp import ab_common as C
from scripts.fp import ab_label_check as L
from scripts.fp import ab_questions as Q

FAKE = Path(__file__).parent / 'fixtures/ab2/fake_lane.py'


def command(mode='accept'):
    return shlex.join([sys.executable, str(FAKE.resolve()), '--mode', mode])


def curation_fixture():
    works, units, evidence = [], [], {}
    for index in range(14):
        source = f'book:synthetic-{index:02}'
        revision = 'sha256:' + str(index % 10) * 64
        works.append(dict(source_id=source, revision=revision, source_group_id=source, medium='book',
                          processing_state=dict(archive='completed', index='completed', parse='pending', extraction='pending'),
                          omitted_modalities=['image', 'audio', 'video']))
        for number in range(4 if index < 6 else 3):
            uid = f'synthetic-{index:02}-p{number}'
            content = f'Source {index} unit {number}. Method A addresses problem B only under condition C; negation matters.'
            locator = dict(kind='legacy-chunk', chunk_id=uid, parent_id=uid, page_mapping='not found')
            units.append(dict(unit_id=uid, source_id=source, revision=revision, locator=locator,
                              content_sha256=C.sha(content), context_note='Complete synthetic bounded section.'))
            evidence[uid] = dict(evidence_id=uid, source_id=source, source_revision=revision, locator=locator,
                                 content=content, content_sha256=C.sha(content), verification='exact',
                                 metadata=dict(errors=[], legacy_character_truncation=False, budget_truncation=False))
    return dict(works=works, units=units, composition_table=[], shortfall_ledger=[]), evidence


class Reader:
    def __init__(self, evidence):
        self.evidence = evidence
        self.calls = []

    def read(self, **kwargs):
        self.calls.append(kwargs)
        return self.evidence[kwargs['locator']['chunk_id']]


@pytest.fixture
def source():
    curation, evidence = curation_fixture()
    reader = Reader(evidence)
    return curation, Q.prepare_bundle(curation, reader)


def author(tmp_path, source, mode='accept', **kwargs):
    curation, bundle = source
    output = Q.new_output(tmp_path / 'author')
    report = Q.prepare(curation, bundle, output, execute=True, fable_command=command(mode), **kwargs)
    return output, report


def checked(tmp_path, source, mode='accept', **kwargs):
    authored, _ = author(tmp_path, source)
    output = Q.new_output(tmp_path / 'checked')
    report = L.run(authored, output, source[1], execute=True, astra_command=command(mode),
                   fable_command=command(), **kwargs)
    return authored, output, report


def test_full_fake_outputs_pass_real_manifest_validator(tmp_path, source):
    authored, output, report = checked(tmp_path, source)
    assert report['state'] == 'checked-draft'
    assert report['accepted'] == 96 and report['unresolved'] == 0
    questions, labels = C.V.rows(output / 'questions.jsonl'), C.V.rows(output / 'labels.jsonl')
    assert {k: sum(q['class'] == k for q in questions) for k in C.CLASSES} == dict.fromkeys(C.CLASSES, 24)
    assert sum(label['expected_state'] == 'no_support' for label in labels if label['qid'].startswith('ab2-coverage')) == 12
    assert C.load(output / 'source-groups.json')['group_count'] == 14
    case = tmp_path / 'synthetic-freeze'
    case.mkdir()
    manifest = C.V.fixture(case, C.load(C.V.SCHEMA_PATH))
    C.jsonl(case / 'questions', questions)
    C.jsonl(case / 'labels', labels)
    C.V.seal_fixture(case, manifest)
    C.V.validate(case / 'manifest.json')
    assert C.load(output / 'freeze-packet-draft.json')['status'].startswith('DRAFT')
    audit = C.load(authored / 'materialization.json')['records']
    assert len(audit) == 96 and {r['qid'] for r in audit} == {q['qid'] for q in questions}
    assert all('/question/required_unit_ids' in r['filled_fields'] for r in audit)
    frozen_audit = next(a for a in C.load(authored / 'freeze-packet-draft.json')['authoring_artifacts']
                        if a['path'] == 'materialization.json')
    assert frozen_audit['sha256'] == C.sha((authored / 'materialization.json').read_bytes())
    for path in (authored / 'label_review/author/calls').glob('*/review.json'):
        value = C.load(path)
        if 'items' in value:
            assert all(set(i['question']) == {'qid', 'wording'} for i in value['items'])
    # Tasks were durably written before the first gap authoring prompt, and checks
    # carry only records/source ledger, never authoring reasoning or transcripts.
    assert len(C.load(authored / 'requirement-sets.json')) == 14
    for path in (output / 'label_review/checker/calls').glob('*/prompt.json'):
        packet = C.load(path)['packet']
        assert not set(packet) & {'authoring', 'transcript', 'prior_reviews', 'graph', 'answers'}


def test_real_dry_run_never_starts_subprocess(tmp_path, source):
    curation, bundle = source
    with patch('subprocess.run', side_effect=AssertionError('NO MODEL CALL')):
        authored = Q.new_output(tmp_path / 'author')
        report = Q.prepare(curation, bundle, authored)
        output = Q.new_output(tmp_path / 'check')
        check = L.run(authored, output, bundle)
    assert report['model_calls'] == check['model_calls'] == 0
    assert not (authored / 'questions.jsonl').read_text()
    assert not (output / 'labels.jsonl').read_text()
    assert 'pending' in C.load(output / 'source-groups.json')['state']


def test_one_reconciliation_then_fresh_recheck(tmp_path, source):
    _, output, report = checked(tmp_path, source, 'dispute')
    assert report['accepted'] == 96
    calls = C.load(output / 'label_review/checker/run.json')['calls']
    assert sum(c['role'] == 'reconcile' for c in calls) == 1
    assert report['model_calls'] == report['planned_initial_check_calls'] + 2
    assert len(C.load(output / 'label_review/resolutions.json')) == 1
    assert len(C.load(output / 'materialization.json')['records']) == 97
    freeze = C.load(output / 'freeze-packet-draft.json')
    for artifact in freeze['authoring_artifacts'] + freeze['checked_artifacts']:
        assert artifact == C.artifact(output / artifact['path'], output)
    assert C.load(output / 'label_review/decisions.json')['ab2-lookup-001']['round'] == 1


def test_unresolved_excluded_but_preserved_in_full_closure(tmp_path, source):
    _, output, report = checked(tmp_path, source, 'unresolved')
    assert report['state'] == 'blocked' and report['accepted'] == 95
    assert all(label['qid'] != 'ab2-lookup-001' for label in C.V.rows(output / 'labels.jsonl'))
    assert len(C.load(output / 'label_review/all-items.json')) == 96
    assert len(C.load(output / 'source-groups.json')['question_dependencies']) == 96
    assert len(C.load(output / 'unresolved.json')) == 1


def test_invalid_checker_gets_one_repair_no_semantic_reconciliation(tmp_path, source):
    _, output, report = checked(tmp_path, source, 'invalid')
    calls = C.load(output / 'label_review/checker/run.json')['calls']
    assert len(calls) == 2 * report['planned_initial_check_calls']
    assert all(c['role'] == 'check' for c in calls)
    assert report['accepted'] == 0 and report['unresolved'] == 96
    assert all(c['status'] == 'invalid-output' for c in calls)


def test_repair_is_a_fresh_bounded_call_with_usage(tmp_path, source):
    _, output, report = checked(tmp_path, source, 'repair')
    calls = C.load(output / 'label_review/checker/run.json')['calls']
    assert report['accepted'] == 96
    assert len(calls) == 2 * report['planned_initial_check_calls']
    assert sum(c['tokens_charged'] for c in calls) == 150 * len(calls)
    assert all(c['usage'] == dict(input_tokens=100, output_tokens=50) for c in calls)


@pytest.mark.parametrize('limits', [dict(max_calls=0), dict(max_tokens=1)])
def test_budget_stops_before_subprocess(tmp_path, source, limits):
    with patch('subprocess.run', side_effect=AssertionError('must not start')):
        output, report = author(tmp_path, source, runner_options=limits)
    assert report['state'] == 'incomplete' and report['model_calls'] == 0
    assert C.load(output / 'label_review/author/run.json')['state'] == 'budget-stop'


def test_call_budget_stop_retains_all_unchecked_as_unresolved(tmp_path, source):
    _, output, report = checked(tmp_path, source, runner_options=dict(max_calls=1))
    assert report['model_calls'] == 1 and report['state'] == 'blocked'
    assert report['accepted'] + report['unresolved'] == 96
    assert C.load(output / 'label_review/checker/run.json')['state'] == 'budget-stop'


@pytest.mark.parametrize('mode,state', [('missing-usage', 'usage-or-command-stop'), ('overspend', 'reservation-exceeded')])
def test_unknown_or_excess_usage_stops_without_retry(tmp_path, source, mode, state):
    _, output, report = checked(tmp_path, source, mode)
    run = C.load(output / 'label_review/checker/run.json')
    assert run['state'] == state and len(run['calls']) == 1
    assert report['accepted'] == (len(C.load(output / 'batches.json')[0]) if mode == 'overspend' else 0)


def test_original_drift_and_truncation_fail_closed(source):
    curation, evidence = curation_fixture()
    evidence[next(iter(evidence))]['content'] = 'drift'
    with pytest.raises(ValueError, match='hash/locator/read failure'):
        Q.prepare_bundle(curation, Reader(evidence))
    curation, evidence = curation_fixture()
    evidence[next(iter(evidence))]['metadata']['budget_truncation'] = True
    with pytest.raises(ValueError, match='hash/locator/read failure'):
        Q.prepare_bundle(curation, Reader(evidence))


def test_continuation_is_in_every_complete_scope(source):
    curation, evidence = curation_fixture()
    unit = curation['units'][0]
    part = copy.deepcopy(evidence[unit['unit_id']])
    part['evidence_id'] = part['locator']['chunk_id'] = part['locator']['parent_id'] = 'continuation'
    evidence['continuation'] = part
    unit['scope_extension'] = [dict(parent_id='continuation', locator=part['locator'], content_sha256=part['content_sha256'])]
    bundle = Q.prepare_bundle(curation, Reader(evidence))
    assert len(bundle['originals']) == 49
    assert 'continuation' in bundle['scopes'][0]['passage_ids']


def test_no_support_requires_all_scope_passages(tmp_path, source):
    authored, _ = author(tmp_path, source)
    items = C.load(authored / 'label_review/original-items.json')
    item = next(i for i in items if i['label']['expected_state'] == 'no_support')
    item['label']['evidence'].pop()
    slot = next(s for s in C.load(authored / 'slots.json') if s['qid'] == item['question']['qid'])
    with pytest.raises(ValueError, match='every preserved scope original'):
        C.validate_items([item], [slot], source[1], {})


def test_claim_direction_negation_conditions_and_exact_hash_contract(tmp_path, source):
    authored, _ = author(tmp_path, source)
    items = C.load(authored / 'label_review/original-items.json')
    claim = items[0]['label']['required_atomic_claims'][0]
    assert {'direction', 'negated', 'conditions'} <= set(claim)
    claim['evidence'][0]['quote'] = 'not in source'
    slots = C.load(authored / 'slots.json')
    with pytest.raises(ValueError, match='quote does not reopen'):
        C.validate_items([items[0]], [next(s for s in slots if s['qid'] == items[0]['question']['qid'])], source[1], {})


def test_checker_cannot_accept_incomplete_scope_or_missing_claim(tmp_path, source):
    authored, _ = author(tmp_path, source)
    batch = C.load(authored / 'batches.json')[0]
    items = C.load(authored / 'label_review/original-items.json')
    items = [i for i in items if i['question']['qid'] in {s['qid'] for s in batch}]
    packet = Q.make_packet(batch, source[1], {}, items=items)
    runner = C.Runner(tmp_path / 'runner')
    value = runner.call(C.prompt('check', packet), command(), 'custom', 'check', lambda v: None)
    value['findings'][0]['scope_check']['checked_passage_ids'].pop()
    with pytest.raises(ValueError, match='omitted required originals'):
        L.validate_check(value, packet, source[1])


def test_transitive_closure_joins_question_label_and_editions(tmp_path, source):
    authored, _ = author(tmp_path, source)
    items = C.load(authored / 'label_review/original-items.json')
    bundle = copy.deepcopy(source[1])
    sources = [w['source_id'] for w in bundle['works']]
    items[0]['question']['source_ids'] += [sources[1]]
    items[1]['label']['evidence'][0]['source_id'] = sources[2]
    items[1]['question']['source_ids'] += [sources[1]]
    bundle['works'][3]['source_group_id'] = bundle['works'][2]['source_group_id']
    grouping = C.assign_groups(items, bundle)
    mapping = grouping['source_to_group']
    assert len({mapping[s] for s in sources[:4]}) == 1
    assert grouping['group_count'] == 11


def test_fewer_than_eight_groups_blocks(tmp_path, source):
    authored, _ = author(tmp_path, source)
    items = C.load(authored / 'label_review/original-items.json')
    items[0]['question']['source_ids'] = [w['source_id'] for w in source[1]['works']]
    grouping = C.assign_groups(items, source[1])
    assert grouping['group_count'] == 1 and 'fewer than 8' in grouping['issues'][0]


@pytest.mark.parametrize('field', ['source_ids', 'source_group_ids'])
def test_development_never_uses_test_work_or_neighbors(tmp_path, source, field):
    authored, _ = author(tmp_path, source)
    development = dict(source_ids=[], source_group_ids=[])
    development[field] = [source[1]['works'][0]['source_id']]
    with pytest.raises(ValueError, match='development/calibration overlaps'):
        C.assign_groups(C.load(authored / 'label_review/original-items.json'), source[1], development)


def test_cli_envelopes_and_cache_accounting():
    usage = dict(input_tokens=10, output_tokens=3, cached_input_tokens=7)
    raw = '\n'.join(json.dumps(e) for e in [dict(type='item.completed', item=dict(type='agent_message', text='{"x":1}')),
                                                dict(type='turn.completed', usage=usage)])
    assert C.decode_output(raw, 'codex') == (dict(x=1), usage)
    assert C.token_usage(usage, 'codex') == 13
    usage = dict(input_tokens=10, output_tokens=3, cache_creation_input_tokens=5, cache_read_input_tokens=7)
    assert C.token_usage(usage, 'claude') == 25
    assert C.decode_output(json.dumps(dict(structured_output=dict(x=1), usage=usage)), 'claude') == (dict(x=1), usage)
    with pytest.raises(ValueError):
        C.token_usage(dict(input_tokens=True, output_tokens=1), 'custom')


def test_native_commands_pin_models_and_fresh_sessions(tmp_path):
    path = tmp_path / 'schema.json'
    C.write(path, C.schema('check'))
    fable = C.argv(C.FABLE, 'claude', path)
    astra = C.argv(C.ASTRA, 'codex', path)
    assert fable[:7] == ['claude', '-p', '--model', 'claude-fable-5-1', '--tools', '', '--output-format']
    assert '--no-session-persistence' in fable and '--safe-mode' in fable
    assert '--ephemeral' in astra and '--ignore-user-config' in astra
    assert 'model_reasoning_effort=xhigh' in astra and 'read-only' in astra


def test_no_overwrite_or_main_checkout_writes(tmp_path):
    path = Q.new_output(tmp_path / 'new')
    with pytest.raises(FileExistsError):
        Q.new_output(path)
    with pytest.raises(ValueError, match='this worktree'):
        Q.new_output(C.ROOT.parent.parent / 'knowledge-base' / 'ab2-not-allowed')


def test_batch_caps_reject_instead_of_truncate(source):
    with pytest.raises(ValueError, match='complete work packet exceeds'):
        Q.batch_slots(Q.slots_for(source[1]), source[1], max_bytes=5)


def test_budgets_validate_and_prompt_cap_precedes_process(tmp_path):
    with pytest.raises(ValueError, match='runner limits'):
        C.Runner(tmp_path / 'bad', max_calls=-1)
    runner = C.Runner(tmp_path / 'small', max_prompt_bytes=5)
    with patch('subprocess.run', side_effect=AssertionError('must not start')):
        assert runner.call(C.prompt('check', {}), command(), 'custom', 'check', lambda v: None) is None
    assert runner.report['state'] == 'prompt-size-stop' and not runner.report['calls']


def test_invalid_author_gets_one_repair_then_every_slot_is_unresolved(tmp_path, source):
    output, report = author(tmp_path, source, 'invalid')
    calls = C.load(output / 'label_review/author/run.json')['calls']
    assert report['authored_items'] == 0 and report['state'] == 'incomplete'
    assert len(C.load(output / 'unresolved.json')) == 96
    assert all(c['status'] == 'invalid-output' for c in calls)
    assert len(calls) == 2 * report['planned_authoring_calls']


def test_protocol_drift_before_checker_fails_closed(tmp_path, source):
    authored, _ = author(tmp_path, source)
    (authored / 'protocol/prompts/check.txt').write_text('changed prompt')
    with pytest.raises(ValueError, match='prompt/schema changed'):
        L.run(authored, Q.new_output(tmp_path / 'check'), source[1], execute=True,
              astra_command=command(), fable_command=command())


def test_invalid_fable_reconciliation_does_not_get_second_round(tmp_path, source):
    authored, _ = author(tmp_path, source)
    output = Q.new_output(tmp_path / 'check')
    report = L.run(authored, output, source[1], execute=True, astra_command=command('dispute'),
                   fable_command=command('invalid'))
    calls = C.load(output / 'label_review/checker/run.json')['calls']
    assert sum(c['role'] == 'reconcile' for c in calls) == 2  # initial + one format repair
    assert sum(c['role'] == 'check' for c in calls) == report['planned_initial_check_calls']
    assert report['accepted'] == 95 and report['unresolved'] == 1


def test_unknown_command_outcome_keeps_reservation_and_no_retry(tmp_path):
    runner = C.Runner(tmp_path / 'runner')
    with patch('subprocess.run', side_effect=OSError('fixture transport failure')):
        assert runner.call(C.prompt('check', {}), command(), 'custom', 'check', lambda v: None) is None
    assert runner.report['state'] == 'usage-or-command-stop'
    assert len(runner.report['calls']) == 1
    assert runner.report['tokens_charged'] == runner.report['calls'][0]['tokens_reserved']
