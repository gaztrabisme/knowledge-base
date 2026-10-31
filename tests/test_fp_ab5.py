"""AB5 source-span ownership and cumulative budgets; deterministic fake lanes only."""
import copy
from unittest.mock import patch

import pytest

from scripts.fp import ab_common as C
from scripts.fp import ab_label_check as L
from scripts.fp import ab_questions as Q
from test_fp_ab import Reader, command, curation_fixture


@pytest.fixture
def case():
    curation, evidence = curation_fixture()
    original = next(iter(evidence.values()))
    original['content'] = 'α Same words. middle Same words.\nWhite\t \nspace end.'
    original['content_sha256'] = C.sha(original['content'])
    curation['units'][0]['content_sha256'] = original['content_sha256']
    bundle = Q.prepare_bundle(curation, Reader(evidence))
    slot = Q.slots_for(bundle)[0]
    ref = dict(unit_id=bundle['originals'][0]['unit_id'], passage_id=bundle['originals'][0]['passage_id'],
               char_start=999, char_end=1000, quote='Same words.')
    raw = dict(question=dict(qid=slot['qid'], wording='What does the source say?'), label=dict(
        expected_state='answer', required_atomic_claims=[dict(claim_id='c1', text='Same words.',
        direction='', negated=False, conditions='', evidence=[copy.deepcopy(ref)])],
        acceptable_alternatives=[], evidence=[ref], scope_qualifications=dict(limitations=['Bounded.'])))
    return curation, bundle, slot, raw


@pytest.mark.parametrize('quote,hint,expected,rule', [
    ('Same words.', 2, 'Same words.', 'exact-substring'),
    ('Same words.', 25, 'Same words.', 'exact-substring'),
    ('White space', 0, 'White\t \nspace', 'whitespace-only'),
    ('White \n\t space', 999, 'White\t \nspace', 'whitespace-only'),
])
def test_quote_positions_are_derived_and_audited_without_mutating_raw(case, quote, hint, expected, rule):
    _, bundle, slot, raw = case
    for ref in [raw['label']['evidence'][0], raw['label']['required_atomic_claims'][0]['evidence'][0]]:
        ref.update(quote=quote, char_start=hint, char_end=9999)
    before, audit = copy.deepcopy(raw), []
    item, = C.materialize_items([raw], [slot], bundle, {}, audit=audit)
    ref = item['label']['evidence'][0]
    source = bundle['originals'][0]['content']
    assert ref['quote'] == source[ref['char_start']:ref['char_end']] == expected
    if quote == 'Same words.':
        assert ref['char_start'] == (2 if hint == 2 else 21)
    assert raw == before
    corrections = audit[0]['quote_corrections']
    assert len(corrections) == 2 and all(c['rule'] == rule for c in corrections)
    assert corrections[0]['model'] == {k: before['label']['evidence'][0][k] for k in ('char_start', 'char_end', 'quote')}
    assert corrections[0]['harness'] == {k: ref[k] for k in ('char_start', 'char_end', 'quote')}
    assert audit[0]['item_sha256'] == C.sha(C.encoded(item))


@pytest.mark.parametrize('quote', ['Same Words.', 'Same, words.', 'WhiteSPACE', 'fabricated witness'])
def test_nonmatching_quotes_still_fail(case, quote):
    _, bundle, slot, raw = case
    raw['label']['evidence'][0]['quote'] = quote
    audit = []
    with pytest.raises(ValueError, match='quote does not reopen'):
        C.materialize_items([raw], [slot], bundle, {}, audit=audit)
    assert audit == []


@pytest.mark.parametrize('negated,state,valid', [(True, 'no_support', True),
    (False, 'no_support', False), (True, 'answer', False)])
def test_bounded_absence_claim_refs_match_the_prompt_and_checker(case, negated, state, valid):
    _, bundle, slot, raw = case
    slot['class'], slot['expected_state'] = 'coverage', state
    label = raw['label']
    label['expected_state'] = state
    label['evidence'] = [dict(unit_id=o['unit_id'], passage_id=o['passage_id'],
        char_start=0, char_end=0, quote='') for o in bundle['originals']
        if o['unit_id'] in bundle['scopes'][0]['required_unit_ids']]
    label['required_atomic_claims'][0].update(negated=negated, evidence=copy.deepcopy(label['evidence'][:1]))
    if not valid:
        with pytest.raises(ValueError, match='atomic claim requires a witness'):
            C.materialize_items([raw], [slot], bundle, {})
        return
    item, = C.materialize_items([raw], [slot], bundle, {})
    packet = Q.make_packet([slot], bundle, {}, items=[item])
    runner_value = dict(packet_sha256=C.sha(C.encoded(packet)), findings=[dict(qid=slot['qid'], verdict='accept',
        reason='All originals read.', scope_check=dict(scope_id=slot['scope_id'], complete=True,
        checked_passage_ids=bundle['scopes'][0]['passage_ids'], qualifications='Bounded.'),
        claim_checks=[dict(claim_id='c1', verdict='supported', reason='Bounded absence read.',
        evidence=[{k: r[k] for k in ('passage_id', 'char_start', 'char_end', 'quote')}
                  for r in item['label']['required_atomic_claims'][0]['evidence']])],
        evidence=[{k: r[k] for k in ('passage_id', 'char_start', 'char_end', 'quote')}
                  for r in item['label']['evidence']])])
    L.validate_check(runner_value, packet, bundle)
    item['label']['evidence'].pop()
    with pytest.raises(ValueError, match='every preserved scope original'):
        C.validate_items([item], [slot], bundle, {})


@pytest.mark.parametrize('cap,state,count', [(4_000_000, 'budget-stop', 2), (125_000, 'token-cap-exceeded', 1)])
def test_overrun_keeps_valid_output_and_only_cumulative_cap_stops(tmp_path, case, cap, state, count):
    curation, bundle, _, _ = case
    output = Q.new_output(tmp_path / 'run')
    result = Q.prepare(curation, bundle, output, execute=True, fable_command=command('overrun'),
                       runner_options=dict(max_tokens=cap, max_calls=2))
    run = C.load(output / 'label_review/author/run.json')
    assert run['state'] == state and len(run['calls']) == count
    assert result['authored_items'] == 2 * count
    assert all(c['status'] == 'returned' and c['reservation_overrun_tokens'] == 10_000 for c in run['calls'])
    assert run['tokens_charged'] == 130_000 * count
    assert all((output / 'label_review/author' / c['directory'] / 'review.json').exists() for c in run['calls'])


def test_role_reservations_and_default_cumulative_cap(tmp_path):
    runner = C.Runner(tmp_path / 'run')
    assert runner.limits['max_tokens'] == 4_000_000
    assert runner.reservation(C.prompt('author', {})) == 120_000
    assert runner.reservation(C.prompt('tasks', {})) == 200_000
    assert runner.reservation(C.prompt('reconcile', {})) == 120_000
    assert runner.reservation(C.prompt('check', {})) == 3_000_000


@pytest.mark.parametrize('content,quote,hint,span', [
    ('abc abc', 'abc', 2, (0, 3)),  # Tie goes to the earlier occurrence.
    ('aaaaa', 'aaa', 2, (2, 5)),  # Overlapping occurrences count.
    ('α\n\twhite \nspace', ' white space', 0, (1, 15)),
])
def test_matching_keeps_unicode_boundaries_and_deterministic_ties(content, quote, hint, span):
    ref = dict(char_start=hint, char_end=9999, quote=quote)
    C.rederive_quote(ref, dict(content=content), '/ref/')
    assert (ref['char_start'], ref['char_end']) == span
    assert ref['quote'] == content[slice(*span)]


def test_task_and_checker_corrections_are_audited_and_identity_checks_survive(case):
    _, bundle, slot, raw = case
    item, = C.materialize_items([raw], [slot], bundle, {})
    ref = copy.deepcopy(item['label']['evidence'][0])
    ref.update(char_start=0, char_end=9999, quote='White space')
    task_slot = dict(slot, requirement_set_id='task1')
    task = dict(requirement_sets=[dict(requirement_set_id='task1', scope_id=slot['scope_id'], task='Bounded task',
        requirements=[dict(requirement_id='r1', kind='implementation', text='Bounded support', evidence=[ref])])])
    original_task, audit = copy.deepcopy(task), []
    fixed = Q.validate_tasks(task, [task_slot], bundle, audit=audit)
    assert task == original_task
    assert audit[0]['quote_corrections'][0]['rule'] == 'whitespace-only'
    assert fixed['requirement_sets'][0]['requirements'][0]['evidence'][0]['quote'] == 'White\t \nspace'
    packet = Q.make_packet([slot], bundle, {}, items=[item])
    check_ref = {k: ref[k] for k in ('passage_id', 'char_start', 'char_end', 'quote')}
    value = dict(packet_sha256=C.sha(C.encoded(packet)), findings=[dict(qid=slot['qid'], verdict='accept',
        reason='Full bounded read.', scope_check=dict(scope_id=slot['scope_id'], complete=True,
        checked_passage_ids=bundle['scopes'][0]['passage_ids'], qualifications='Bounded.'),
        claim_checks=[dict(claim_id='c1', verdict='supported', reason='Exact witness.', evidence=[check_ref])], evidence=[])])
    before, audit = copy.deepcopy(value), []
    fixed = L.validate_check(value, packet, bundle, audit=audit)
    assert value == before and audit[0]['quote_corrections'][0]['rule'] == 'whitespace-only'
    assert fixed['findings'][0]['claim_checks'][0]['evidence'][0]['char_end'] < 9999
    ref['content_sha256'] = 'forged'
    with pytest.raises(ValueError, match='identity/locator/hash drift'):
        Q.validate_tasks(task, [task_slot], bundle)
    check_ref['content_sha256'] = 'forged'
    with pytest.raises(ValueError, match='harness-owned field'):
        L.validate_check(value, packet, bundle)


def test_partial_real_records_can_be_planned_but_never_checked(tmp_path, case):
    curation, bundle, _, _ = case
    author = Q.new_output(tmp_path / 'author')
    Q.prepare(curation, bundle, author, execute=True, fable_command=command(), runner_options=dict(max_calls=1))
    with patch('subprocess.run', side_effect=AssertionError('NO MODEL CALL')):
        result = L.run(author, Q.new_output(tmp_path / 'dry'), bundle)
        with pytest.raises(ValueError, match='all 96 authored pairs'):
            L.run(author, Q.new_output(tmp_path / 'live'), bundle, execute=True)
    assert result['model_calls'] == 0 and result['authored_input_items'] == 2
    assert result['accepted'] == 0 and result['planned_initial_check_calls'] == 48


def test_repeated_resume_retains_author_measurements_after_a_task_only_run(tmp_path, case):
    curation, bundle, _, _ = case
    batches = Q.batch_slots(Q.slots_for(bundle), bundle)
    first_gap = next(n for n, b in enumerate(batches) if b[0]['class'] == 'gap_review')
    source = Q.new_output(tmp_path / 'initial')
    Q.prepare(curation, bundle, source, execute=True, fable_command=command(),
              runner_options=dict(max_calls=first_gap + 1))
    for index in range(2):
        target = Q.new_output(tmp_path / f'resume-{index}')
        Q.prepare(curation, bundle, target, execute=True, fable_command=command(), resume_from=source,
                  runner_options=dict(max_calls=1))
        source = target
    calls = C.load(source / 'label_review/author/run.json')['calls']
    assert [c['role'] for c in calls] == ['tasks']
    with patch('subprocess.run', side_effect=AssertionError('NO MODEL CALL')):
        report = Q.prepare(curation, bundle, Q.new_output(tmp_path / 'dry'), resume_from=source)
    assert {s.get('role', 'author') for s in report['measurements']} == {'author', 'tasks'}
    assert report['estimates']['roles']['author']['proxy'] is False


@pytest.mark.parametrize('repair_status', ['invalid-output', 'returned'])
def test_resume_revalidates_invalid_outputs_salvages_siblings_and_preserves_accepted_versions(tmp_path, case, repair_status):
    curation, bundle, _, _ = case
    old = Q.new_output(tmp_path / 'old')
    Q.prepare(curation, bundle, old, execute=True, fable_command=command(), runner_options=dict(max_calls=2))
    run_path = old / 'label_review/author/run.json'
    run = C.load(run_path)
    base = old / 'label_review/author/calls/0001'
    raw = C.load(base / 'stdout.txt')
    raw['review']['items'][0]['label']['evidence'][0]['char_end'] = 9999
    raw['review']['items'][1]['label']['evidence'][0]['quote'] = 'not in the source'
    C.write(base / 'stdout.txt', raw)
    run['calls'][0].update(status='invalid-output', error='evidence quote does not reopen',
                          stdout_sha256=C.sha((base / 'stdout.txt').read_bytes()))
    # A returned repair for this packet takes precedence over recovered initial output.
    other = old / 'label_review/author/calls/0002'
    for name in ('prompt.json', 'schema.json'):
        (other / name).write_bytes((base / name).read_bytes())
    value = copy.deepcopy(raw)
    value['review']['items'][0]['question']['wording'] = 'Previously accepted version.'
    if repair_status == 'returned':
        value['review']['items'][1]['label']['evidence'][0]['quote'] = bundle['originals'][0]['content'][:12]
    C.write(other / 'stdout.txt', value)
    run['calls'][1].update(status=repair_status, packet_sha256=run['calls'][0]['packet_sha256'],
                          stdout_sha256=C.sha((other / 'stdout.txt').read_bytes()))
    C.write(run_path, run)
    before = {str(p.relative_to(old)): p.read_bytes() for p in old.rglob('*') if p.is_file()}
    with patch('subprocess.run', side_effect=AssertionError('NO MODEL CALL')):
        report = Q.prepare(curation, bundle, Q.new_output(tmp_path / 'new'), resume_from=old)
    assert report['reused_items'] == (2 if repair_status == 'returned' else 1) and report['model_calls'] == 0
    replay = C.load(tmp_path / 'new/resume.json')
    assert replay['calls'][0]['reused_qids'] == ([] if repair_status == 'returned' else ['ab2-lookup-001'])
    if repair_status == 'returned':
        assert C.V.rows(tmp_path / 'new/questions.jsonl')[0]['wording'] == 'Previously accepted version.'
    assert replay['calls'][0]['invalid_items'][0]['qid'] == 'ab2-lookup-015'
    assert replay['prior_tokens_charged'] == run['tokens_charged']
    assert before == {str(p.relative_to(old)): p.read_bytes() for p in old.rglob('*') if p.is_file()}
