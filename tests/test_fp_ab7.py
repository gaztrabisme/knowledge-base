"""AB7 resumable independent label checks; fake commands only."""
from unittest.mock import patch

import pytest

from scripts.fp import ab_common as C
from scripts.fp import ab_label_check as L
from scripts.fp import ab_questions as Q
from test_fp_ab import Reader, command, curation_fixture


@pytest.fixture(scope='module')
def authored(tmp_path_factory):
    root = tmp_path_factory.mktemp('ab7')
    curation, evidence = curation_fixture()
    bundle = Q.prepare_bundle(curation, Reader(evidence))
    author = Q.new_output(root / 'author')
    Q.prepare(curation, bundle, author, execute=True, fable_command=command())
    previous = Q.new_output(root / 'previous')
    L.run(author, previous, bundle, execute=True, astra_command=command('unresolved'), fable_command=command())
    return author, previous, bundle


def resume(authored, output, mode='accept', **options):
    author, previous, bundle = authored
    return L.run(author, Q.new_output(output), bundle, execute=True, resume_from=previous,
                 astra_command=command(mode), fable_command=command(), runner_options=options)


def hashes(root):
    return {str(p.relative_to(root)): C.sha(p.read_bytes()) for p in root.rglob('*') if p.is_file()}


def test_resume_preserves_accepted_bytes_reviews_and_only_sends_unresolved(authored, tmp_path):
    author, previous, _ = authored
    before = hashes(previous)
    output = tmp_path / 'resume'
    report = resume(authored, output)
    assert report['accepted'] == 96 and report['unresolved'] == 0
    assert hashes(previous) == before
    for name in ('questions.jsonl', 'labels.jsonl'):
        old = (previous / name).read_bytes().splitlines(keepends=True)
        new = (output / name).read_bytes().splitlines(keepends=True)
        assert all(row in new for row in old)
    old_decisions = C.load(previous / 'label_review/decisions.json')
    decisions = C.load(output / 'label_review/decisions.json')
    assert all(decisions[qid] == d for qid, d in old_decisions.items() if d['status'] == 'accepted')
    run = C.load(output / 'label_review/checker/run.json')
    assert [c['role'] for c in run['calls']] == ['reconcile', 'check']
    assert report['planned_initial_check_calls'] == 0
    for c in run['calls']:
        m = C.load(output / 'label_review/checker' / c['directory'] / 'prompt.json')
        assert {s['qid'] for s in m['packet']['slots']} == {'ab2-lookup-001'}
        assert {i['question']['qid'] for i in m['packet']['items']} == {'ab2-lookup-001'}
        if c['role'] == 'check':
            assert set(m['packet']) == {'slots', 'originals', 'scope_ledger', 'requirement_sets', 'items'}
    assert run['prior_tokens_charged'] == C.load(previous / 'label_review/checker/run.json')['tokens_charged']
    assert run['tokens_charged'] == run['prior_tokens_charged'] + 300
    assert len(C.load(output / 'label_review/all-items.json')) == 96
    assert len(C.load(output / 'source-groups.json')['question_dependencies']) == 96
    assert len(report['qid_sources']) == 96
    for qid, origin in report['qid_sources'].items():
        ref = origin['review']
        assert C.artifact(output / ref['path'], output) == ref
        assert origin['decision_run'] == str((output if qid == 'ab2-lookup-001' else previous).resolve())
    for artifact in C.load(output / 'freeze-packet-draft.json')['checked_artifacts']:
        assert artifact == C.artifact(output / artifact['path'], output)
    assert hashes(author)  # Author remains a readable independent input.


@pytest.mark.parametrize('damage', ['accepted_row', 'working_item', 'decision', 'stdout', 'packet', 'schema', 'ledger', 'review', 'resolution'])
def test_resume_refuses_carried_drift_before_any_command(authored, tmp_path, damage):
    import shutil
    author, previous, bundle = authored
    damaged = tmp_path / 'damaged'
    shutil.copytree(previous, damaged)
    if damage == 'accepted_row':
        with (damaged / 'questions.jsonl').open('a') as f:
            f.write('\n')
    elif damage == 'working_item':
        v = C.load(damaged / 'label_review/all-items.json')
        v[0]['question']['wording'] += ' Drift.'
        C.write(damaged / 'label_review/all-items.json', v)
    elif damage == 'decision':
        v = C.load(damaged / 'label_review/decisions.json')
        v['ab2-lookup-001'] = dict(status='accepted', round=1)
        C.write(damaged / 'label_review/decisions.json', v)
    elif damage in ('stdout', 'packet', 'schema'):
        name = {'stdout': 'stdout.txt', 'packet': 'prompt.json', 'schema': 'schema.json'}[damage]
        p = damaged / 'label_review/checker/calls/0001' / name
        p.write_text(p.read_text() + ' ')
    elif damage == 'review':
        p = damaged / 'label_review/checker/calls/0001/review.json'
        p.write_text(p.read_text() + ' ')
    elif damage == 'resolution':
        p = damaged / 'label_review/resolutions.json'
        v = C.load(p)
        v[0]['reason'] += ' Drift.'
        C.write(p, v)
    else:
        p = damaged / 'label_review/checker/run.json'
        v = C.load(p)
        v['tokens_charged'] += 1
        C.write(p, v)
    with patch('subprocess.run', side_effect=AssertionError('NO MODEL CALL')):
        with pytest.raises(ValueError, match='(drift|inconsistent|mismatch|decision)'):
            L.run(author, Q.new_output(tmp_path / 'refused'), bundle, execute=True, resume_from=damaged,
                  astra_command=command(), fable_command=command())


def test_second_dispute_stays_unresolved_and_no_third_round_on_resume(authored, tmp_path):
    author, _, bundle = authored
    second = tmp_path / 'second'
    report = resume(authored, second, 'unresolved')
    assert report['accepted'] == 95 and report['unresolved'] == 1
    decision = C.load(second / 'label_review/decisions.json')['ab2-lookup-001']
    assert decision['status'] == 'unresolved' and decision['round'] == 2
    resolutions = C.load(second / 'label_review/resolutions.json')
    assert resolutions[-1]['round'] == 2 and resolutions[-1]['reconciliation_reason']
    with patch('subprocess.run', side_effect=AssertionError('NO THIRD ROUND')):
        third = Q.new_output(tmp_path / 'third')
        report = L.run(author, third, bundle, execute=True, resume_from=second,
                       astra_command=command(), fable_command=command())
    assert report['model_calls'] == 0 and report['accepted'] == 95 and report['unresolved'] == 1
    assert C.load(third / 'label_review/decisions.json')['ab2-lookup-001'] == decision


def test_cumulative_token_cap_is_hard_stop_on_resume(authored, tmp_path):
    prior = C.load(authored[1] / 'label_review/checker/run.json')['tokens_charged']
    with patch('subprocess.run', side_effect=AssertionError('NO BUDGET')):
        report = resume(authored, tmp_path / 'budget', max_tokens=prior)
    ledger = C.load(tmp_path / 'budget/label_review/checker/run.json')
    assert report['budget']['prior_tokens_charged'] == prior
    assert ledger['tokens_charged'] == prior and ledger['state'] == 'budget-stop'
    assert report['model_calls'] == 0 and report['accepted'] == 95


def test_oversized_batch_unresolved_and_later_batch_runs(authored, tmp_path):
    import shutil
    author, _, bundle = authored
    changed = tmp_path / 'large-author'
    shutil.copytree(author, changed)
    questions = C.V.rows(changed / 'questions.jsonl')
    questions[0]['wording'] += 'x' * 100_000
    C.jsonl(changed / 'questions.jsonl', questions)
    out = Q.new_output(tmp_path / 'size')
    report = L.run(changed, out, bundle, execute=True, astra_command=command(),
                   fable_command=command(), runner_options=dict(max_prompt_bytes=60_000))
    ledger = C.load(out / 'label_review/checker/run.json')
    assert report['accepted'] == 94 and report['unresolved'] == 2
    assert ledger['state'] == 'complete'
    assert len(ledger['skipped_prompts']) == 1
    assert len(ledger['calls']) == 47
    assert C.load(out / 'unresolved.json')[0]['reason'].startswith('prompt exceeds')


def test_zero_claim_and_missing_claim_diagnostics_are_exact(authored, tmp_path):
    author, _, bundle = authored
    items = C.load(author / 'label_review/original-items.json')
    slots = C.load(author / 'slots.json')
    for state, mode in [('no_support', 'invent-claims'), ('answer', 'omit-claims')]:
        item = next(i for i in items if i['label']['expected_state'] == state)
        slot = next(s for s in slots if s['qid'] == item['question']['qid'])
        packet = Q.make_packet([slot], bundle, {}, items=[item])
        runner = C.Runner(tmp_path / state)
        result = runner.call(C.prompt('check', packet), command(mode), 'custom', 'check',
                             lambda v: L.validate_check(v, packet, bundle))
        assert result is not None  # Fake obeys the explicit format-repair instruction.
        first, repair = runner.report['calls']
        assert first['status'] == 'invalid-output' and repair['status'] == 'returned'
        error = C.load(tmp_path / state / repair['directory'] / 'prompt.json')['validation_error']
        assert slot['qid'] in error
        if state == 'no_support':
            assert 'claim_checks: []' in error and 'invented' in error and 'missing=[]' in error
        else:
            assert 'c1' in error and 'missing=' in error


def test_oversized_reconciliation_is_local_and_resume_can_finish_it(authored, tmp_path):
    author, _, bundle = authored
    previous = Q.new_output(tmp_path / 'large-reconciliation')
    report = L.run(author, previous, bundle, execute=True, astra_command=command('large-dispute'),
                   fable_command=command(), runner_options=dict(max_prompt_bytes=60_000))
    ledger = C.load(previous / 'label_review/checker/run.json')
    assert report['accepted'] == 94 and report['unresolved'] == 2
    assert ledger['state'] == 'complete' and len(ledger['calls']) == 48
    assert ledger['skipped_prompts'][0]['role'] == 'reconcile'
    assert all(c['role'] == 'check' for c in ledger['calls'])
    resumed = tmp_path / 'fixed-reconciliation'
    report = resume((author, previous, bundle), resumed, max_prompt_bytes=300_000)
    assert report['accepted'] == 96 and report['unresolved'] == 0
    calls = C.load(resumed / 'label_review/checker/run.json')['calls']
    assert [c['role'] for c in calls] == ['reconcile', 'check']


def test_cli_refuses_nested_output_before_creating_it(authored, tmp_path):
    import sys
    previous = authored[1]
    nested = previous / 'nested'
    with patch.object(sys, 'argv', ['ab_label_check.py', '--authoring', str(authored[0]),
                                   '--resume-from', str(previous), '--output', str(nested)]):
        with pytest.raises(SystemExit):
            L.main()
    assert not nested.exists()


def test_resume_replays_schema_valid_reordered_items_and_findings(authored, tmp_path):
    author, _, bundle = authored
    previous = Q.new_output(tmp_path / 'reordered')
    report = L.run(author, previous, bundle, execute=True, astra_command=command('two-disputes'),
                   fable_command=command('reverse'))
    assert report['accepted'] == 96
    with patch('subprocess.run', side_effect=AssertionError('ALL ACCEPTED')):
        out = tmp_path / 'carried'
        report = resume((author, previous, bundle), out)
    assert report['accepted'] == 96 and report['model_calls'] == 0
    for name in ('questions.jsonl', 'labels.jsonl'):
        assert (out / name).read_bytes() == (previous / name).read_bytes()
