"""AB3 recovery contracts, using only local deterministic fake lanes."""
import subprocess
from unittest.mock import patch

import pytest

from scripts.fp import ab_common as C
from scripts.fp import ab_questions as Q
from test_fp_ab import Reader, command, curation_fixture


@pytest.fixture
def source():
    curation, evidence = curation_fixture()
    return curation, Q.prepare_bundle(curation, Reader(evidence))


@pytest.mark.parametrize('failure', ['budget', 'timeout', 'interrupt'])
def test_valid_batch_is_durable_before_later_stop(tmp_path, source, failure):
    output = Q.new_output(tmp_path / 'author')
    real_run = subprocess.run
    count = 0

    def lane(*args, **kwargs):
        nonlocal count
        count += 1
        if count == 2:
            assert len(C.V.rows(output / 'questions.jsonl')) == 2
            assert len(C.V.rows(output / 'labels.jsonl')) == 2
            assert len(C.load(output / 'progress.json')['items']) == 2
            assert len(C.load(output / 'materialization.json')['records']) == 2
            if failure == 'interrupt':
                raise KeyboardInterrupt
            raise subprocess.TimeoutExpired(args[0], kwargs['timeout'])
        return real_run(*args, **kwargs)

    options = dict(max_calls=1) if failure == 'budget' else {}
    with patch('subprocess.run', side_effect=lane):
        if failure == 'interrupt':
            with pytest.raises(KeyboardInterrupt):
                Q.prepare(*source, output, execute=True, fable_command=command(), runner_options=options)
        else:
            report = Q.prepare(*source, output, execute=True, fable_command=command(), runner_options=options)
            assert report['authored_items'] == 2
    assert len(C.V.rows(output / 'questions.jsonl')) == 2
    run = C.load(output / 'label_review/author/run.json')
    if failure == 'timeout':
        assert run['calls'][-1]['status'] == 'timeout'
        assert run['calls'][-1]['tokens_charged'] == run['calls'][-1]['tokens_reserved']
    # Resume twice, exercising recovery again rather than trusting a one-off copy.
    for index in range(2):
        resumed = Q.new_output(tmp_path / f'resumed-{index}')
        result = Q.prepare(*source, resumed, execute=True, fable_command=command(), resume_from=output,
                           runner_options=dict(max_calls=0, max_tokens=4_000_000))
        assert result['authored_items'] == result['reused_items'] == 2
        assert len(C.V.rows(resumed / 'labels.jsonl')) == 2
        assert len(C.load(resumed / 'materialization.json')['records']) == 2
        assert C.load(resumed / 'label_review/author/run.json')['tokens_charged'] == run['tokens_charged']


def test_resume_replans_only_missing_qids_and_never_writes_source(tmp_path, source):
    old = Q.new_output(tmp_path / 'old')
    Q.prepare(*source, old, execute=True, fable_command=command(), batch_questions=1,
              runner_options=dict(max_calls=1))
    before = {str(p.relative_to(old)): p.read_bytes() for p in old.rglob('*') if p.is_file()}
    new = Q.new_output(tmp_path / 'new')
    report = Q.prepare(*source, new, execute=True, fable_command=command(), resume_from=old)
    assert report['authored_items'] == 96 and report['reused_items'] == 1
    assert 'ab2-lookup-001' not in {s['qid'] for b in C.load(new / 'pending-batches.json') for s in b}
    assert len(C.V.rows(new / 'questions.jsonl')) == 96
    assert before == {str(p.relative_to(old)): p.read_bytes() for p in old.rglob('*') if p.is_file()}
    run = C.load(new / 'label_review/author/run.json')
    assert run['tokens_charged'] == run['prior_tokens_charged'] + sum(c['tokens_charged'] for c in run['calls'])


def test_small_batch_caps_split_same_scope_without_truncating_sources(source):
    slots = Q.slots_for(source[1])
    # Put more than three slots in one scope to prove this no longer fails whole-work packing.
    for slot in slots[:4]:
        slot['scope_id'] = slots[0]['scope_id']
    batches = Q.batch_slots(slots, source[1], max_questions=3, max_bytes=15_000)
    assert sum(map(len, batches)) == 96
    assert all(len(b) <= 2 for b in batches)  # 10,000 output-token allowance per question.
    assert all(len(C.encoded(Q.make_packet(b, source[1])).encode()) <= 15_000 for b in batches)
    assert all(len(b) * Q.OUTPUT_TOKENS_PER_QUESTION <= Q.BATCH_OUTPUT_TOKENS for b in batches)


def test_byte_cap_alone_splits_batches_and_output_cap_can_force_singletons(source):
    slots = Q.slots_for(source[1])
    # Every complete single-slot scope fits; larger combined packets must split.
    cap = max(len(C.encoded(Q.make_packet([s], source[1])).encode()) for s in slots)
    batches = Q.batch_slots(slots, source[1], max_bytes=cap)
    assert len(batches) > 48
    assert all(len(C.encoded(Q.make_packet(b, source[1])).encode()) <= cap for b in batches)
    assert all(len(b) == 1 for b in Q.batch_slots(slots, source[1], max_output_tokens=10_000))


def test_resume_charges_prevent_call_when_remaining_budget_cannot_reserve(tmp_path, source):
    old = Q.new_output(tmp_path / 'old')
    Q.prepare(*source, old, execute=True, fable_command=command(), runner_options=dict(max_calls=1))
    spent = C.load(old / 'label_review/author/run.json')['tokens_charged']
    new = Q.new_output(tmp_path / 'new')
    with patch('subprocess.run', side_effect=AssertionError('must not repay or overspend')):
        report = Q.prepare(*source, new, execute=True, resume_from=old,
                           runner_options=dict(max_tokens=spent + 119_999))
    assert report['reused_items'] == 2 and report['model_calls'] == 0
    assert C.load(new / 'label_review/author/run.json')['state'] == 'budget-stop'


def test_resume_revalidates_instead_of_trusting_returned_status(tmp_path, source):
    old = Q.new_output(tmp_path / 'old')
    Q.prepare(*source, old, execute=True, fable_command=command(), runner_options=dict(max_calls=1))
    raw = old / 'label_review/author/calls/0001/stdout.txt'
    value = C.load(raw)
    value['review']['items'][0]['label']['evidence'][0]['quote'] = 'forged quote'
    C.write(raw, value)
    run_path = old / 'label_review/author/run.json'
    run = C.load(run_path)
    run['calls'][0]['stdout_sha256'] = C.sha(raw.read_bytes())
    C.write(run_path, run)
    new = Q.new_output(tmp_path / 'new')
    with patch('subprocess.run', side_effect=AssertionError('NO MODEL CALL')):
        result = Q.prepare(*source, new, resume_from=old)
    assert result['reused_items'] == 1  # Keep the valid sibling, never the forged item.
    assert 'quote does not reopen' in C.load(new / 'resume.json')['calls'][0]['validation_error']


def test_reservation_overrun_keeps_valid_author_output(tmp_path, source):
    output = Q.new_output(tmp_path / 'author')
    report = Q.prepare(*source, output, execute=True, fable_command=command('overspend'))
    assert report['authored_items'] == 2
    assert C.load(output / 'label_review/author/run.json')['state'] == 'token-cap-exceeded'


def test_resume_gap_tasks_are_reused_before_new_author_calls(tmp_path, source):
    old = Q.new_output(tmp_path / 'old')
    batches = Q.batch_slots(Q.slots_for(source[1]), source[1])
    first_gap = next(n for n, b in enumerate(batches) if b[0]['class'] == 'gap_review')
    Q.prepare(*source, old, execute=True, fable_command=command(), runner_options=dict(max_calls=first_gap + 1))
    new = Q.new_output(tmp_path / 'new')
    report = Q.prepare(*source, new, execute=True, fable_command=command(), resume_from=old)
    assert report['authored_items'] == 96
    old_tasks = C.load(old / 'requirement-sets.json')
    assert old_tasks
    first_call = C.load(new / 'label_review/author/calls/0001/prompt.json')
    assert first_call['role'] == 'author' and first_call['packet']['requirement_sets'] == old_tasks


def test_checker_budget_includes_authoring_charges(tmp_path, source):
    from scripts.fp import ab_label_check as L
    old = Q.new_output(tmp_path / 'author')
    Q.prepare(*source, old, execute=True, fable_command=command())
    run_path = old / 'label_review/author/run.json'
    ledger = C.load(run_path)
    ledger['prior_tokens_charged'] = 2_000_000
    ledger['tokens_charged'] += ledger['prior_tokens_charged']
    C.write(run_path, ledger)
    spent = ledger['tokens_charged']
    checked = Q.new_output(tmp_path / 'checked')
    with patch('subprocess.run', side_effect=AssertionError('NO MODEL CALL')):
        result = L.run(old, checked, source[1], execute=True,
                       runner_options=dict(max_tokens=4_000_000, prior_tokens_charged=0))
    run = C.load(checked / 'label_review/checker/run.json')
    assert run['tokens_charged'] == run['prior_tokens_charged'] == spent
    assert run['state'] == 'budget-stop' and run['limits']['max_tokens'] == 4_000_000
    assert result['model_calls'] == 0 and result['budget']['remaining_before_run'] == 4_000_000 - spent
