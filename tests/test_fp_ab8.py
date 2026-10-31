"""AB8 contract tests: synthetic fixtures and fake transports exclusively."""
import copy
import sqlite3
import subprocess
import sys

import pytest

from scripts.fp import ab_common as C
from scripts.fp import ab_study as S
from scripts.fp import ab_answers as R
from scripts.fp import ab_score as G
from scripts.fp import ab_analysis as A
from scripts.fp import ab_freeze as F
from scripts.fp import ab_check as K
from scripts.fp import ab_audit as U
from scripts.fp import ab_reviewer as N


def config_fixture(protocol):
    protocol = copy.deepcopy(protocol)
    protocol['execution']['python_version'] = '.'.join(map(str, sys.version_info[:3]))
    protocol['answer_model'].update(id='swift-1.5-iq3_s', family='qwen')
    tools = [dict(type='function', function=dict(name=n, description='Synthetic text fixture',
             parameters=dict(type='object', properties={}, additionalProperties=False))) for n in S.ORDINARY + S.ADDED]
    return dict(protocol=protocol, memory_writes=False, image_reads=0, hyde_passage='',
                tools={a: tools[:len(S.ORDINARY)] if a == 'control' else tools for a in S.ARMS},
                answer_instructions=(S.ASSETS / 'answer.txt').read_text(),
                snapshots=dict(source_snapshot='synthetic-source', index_snapshot='synthetic-index',
                               graph_snapshot='synthetic-graph', privacy_scope='owner-private'), live_settings_conflict=False)


@pytest.fixture
def study(tmp_path):
    seed = tmp_path / 'seed'
    seed.mkdir()
    manifest = C.V.fixture(seed, C.load(C.V.SCHEMA_PATH))
    config = config_fixture(manifest['protocol'])
    for lane in config['protocol']['reviewers']['answer_reviewers']:
        lane['prompt_files'] = []
        for name in ('score.txt', 'reconcile.txt'):
            path = seed / (lane['lane'] + '-' + name)
            path.write_bytes((S.ASSETS / name).read_bytes())
            lane['prompt_files'].append(C.artifact(path, seed))
        path = seed / (lane['lane'] + '-grade.json')
        path.write_bytes((S.ASSETS / 'grade.schema.json').read_bytes())
        lane['output_schema'] = C.artifact(path, seed)
    questions, labels = C.V.rows(seed / 'questions'), C.V.rows(seed / 'labels')
    for q, label in zip(questions, labels):
        q.update(wording='Which synthetic claim has a source witness?', medium='book',
                 scope_id='synthetic-scope', required_unit_ids=['synthetic-unit'], requirement_set_id='synthetic-task')
        label.update(required_atomic_claims=[dict(claim_id='claim-1', text='Synthetic reference')])
    checked = tmp_path / 'checked'
    checked.mkdir()
    C.jsonl(checked / 'questions.jsonl', questions)
    C.jsonl(checked / 'labels.jsonl', labels)
    C.write(checked / 'label_review/decisions.json', {q['qid']: dict(status='accepted') for q in questions})
    C.write(checked / 'review-summary.json', dict(state='checked-draft', accepted=96, unresolved=0, issues=[]))
    C.write(checked / 'source-groups.json', dict(group_count=14, issues=[]))
    C.write(checked / 'originals.json', dict(originals=[dict(unit_id='synthetic-unit', content='Synthetic text only.')]))
    C.write(checked / 'scope-ledger.json', [dict(scope_id='synthetic-scope', required_unit_ids=['synthetic-unit'], complete=True)])
    C.write(checked / 'requirement-sets.json', [dict(requirement_set_id='synthetic-task', task='synthetic')])
    pins = {}
    for role in ('source_snapshot', 'baseline', 'graph_snapshot', 'gateway_contract'):
        path = seed / ('pin-' + role)
        path.mkdir()
        (path / 'payload.txt').write_text('Synthetic pinned dependency only.')
        inventory = dict(files=[C.artifact(path / 'payload.txt', path)])
        if role == 'graph_snapshot':
            inventory['acceptance'] = dict(known_present_cases=12, false_absences=0, incomplete_cases=12,
                correct_unknowns=12, invalid_locators=0, silent_truncation=False)
        C.write(path / 'inventory.json', inventory)
        pins[role] = path / 'inventory.json'
    C.write(seed / 'config.json', config)
    freeze = tmp_path / 'freezes/synthetic-ab8'
    digest = F.build(checked, seed / 'config.json', pins, freeze)
    manifest, _, config, questions = S.load_freeze(freeze / 'manifest.json', digest)
    return dict(root=tmp_path, checked=checked, pins=pins, seed=seed, freeze=freeze,
                digest=digest, manifest=manifest, config=config, questions=questions, labels=labels)


def count(text):
    # Explicit synthetic accounting unit, never claimed to be tiktoken.
    return len(text.encode())


class FakeGateway:
    def __init__(self, config, budget_id, *, defect=None, counter=count):
        self.config, self.budget_id, self.defect = config, budget_id, defect
        self.counter = counter
        self.used, self.serial = 0, 0

    def call(self, name, arguments, timeout, selector=True):
        if selector not in (False, True, self.budget_id):
            raise ValueError('unbound budget')
        self.serial += 1
        metadata = dict(self.config['snapshots'], read_id=f'{self.budget_id}:{self.serial}',
                        errors=[], omitted_count=0, budget_truncation=False,
                        budget=dict(question_budget_id=self.budget_id, tokens_used=self.used, tokens_remaining=6000-self.used,
                                    counter=self.config['protocol']['budget']['counter'],
                                    serialization_revision=self.config['protocol']['budget']['renderer_revision']))
        response = dict(content=[dict(type='text', text='Synthetic evidence é.')], _meta=dict(mind=metadata))
        for _ in range(20):
            charge = self.counter(S.render(response))
            if metadata['budget']['tokens_used'] == self.used + charge:
                break
            metadata['budget'].update(tokens_used=self.used + charge, tokens_remaining=6000-self.used-charge)
        if self.used + charge > 6000:
            raise R.BudgetExhausted()
        self.used += charge
        if self.defect == 'counter':
            metadata['budget']['tokens_used'] += 1
        if self.defect == 'snapshot':
            metadata['source_snapshot'] = 'drifted'
        if self.defect == 'privacy':
            metadata['privacy_scope'] = 'public'
        return response


class FakeModel:
    def __init__(self, tools=True):
        self.calls = []
        self.tools = tools

    def __call__(self, payload, timeout):
        self.calls.append(copy.deepcopy(payload))
        call = self.tools and len(payload['messages']) == 2
        message = dict(role='assistant', content=None if call else 'Synthetic evidence [source:1].')
        if call:
            message['tool_calls'] = [dict(id='call-1', type='function',
                                         function=dict(name='search', arguments='{}'))]
        return dict(usage=dict(completion_tokens=8), choices=[dict(message=message, finish_reason='tool_calls' if call else 'stop')])


def grade(bid, round_=0, category='supported', prompt=None):
    return dict(blind_id=bid, round=round_, category=category, credit=int(category == 'supported'),
                claims=[dict(claim_id='claim-1', verdict='supported' if category == 'supported' else 'unsupported',
                             evidence_locators=['source:1'], note='Synthetic claim finding.')],
                scope_qualifications=['Synthetic bounded scope.'], arm_guess='uncertain', uncertainty='No inference.',
                gold_error=False, initial_sha256=prompt.get('initial_sha256', '') if prompt else '',
                peer_notes_sha256=prompt.get('peer_notes_sha256', '') if prompt else '')


class FakeReviewer:
    def __init__(self, disputed=False):
        self.calls = []
        self.disputed = disputed

    def __call__(self, lane, prompt, ceiling):
        self.calls.append((lane, copy.deepcopy(prompt)))
        category = 'unsupported' if self.disputed and lane == S.LANES[1] else 'supported'
        value = grade(prompt['packet']['blind_id'], int('initial' in prompt), category, prompt)
        return dict(review=value, usage=dict(total_tokens=123),
                    isolation=dict(fresh_session=True, packet_only=True, tools=[],
                                   model_id=C.V.REVIEWER_MODELS[lane][0], session_id=f'synthetic-{len(self.calls)}'))


def answers_and_mapping(study):
    output = study['root'] / 'answers'
    model = FakeModel()
    R.run(study['config'], study['questions'], study['digest'], output, model,
          lambda row: FakeGateway(study['config'], row['record_id']), count)
    answers = {p.parent.name: C.load(p) for p in output.glob('records/*/terminal.json')}
    evidence = {q['qid']: G.reference_evidence(q, C.load(study['checked'] / 'originals.json'),
                 C.load(study['checked'] / 'scope-ledger.json'),
                 C.load(study['checked'] / 'requirement-sets.json')) for q in study['questions']}
    scoring = study['root'] / 'scoring'
    mapping = G.prepare(study['questions'], study['labels'], answers, evidence, study['digest'], scoring)
    return output, answers, scoring, mapping, model


def scoring_assets():
    return [(S.ASSETS / n).read_text() for n in ('score.txt', 'reconcile.txt')], C.load(S.ASSETS / 'grade.schema.json')


def test_schedule_is_paired_deterministic_and_order_independent():
    q = [dict(qid=str(i)) for i in range(96)]
    assert S.schedule(q) == S.schedule(q[::-1])
    pairs = S.schedule(q)
    assert len(pairs) == len({r['record_id'] for r in pairs}) == 192
    assert all(a['qid'] == b['qid'] and a['arm'] != b['arm'] for a, b in zip(pairs[::2], pairs[1::2]))


def test_renderer_does_not_double_mirrored_structured_content():
    response = dict(content=[dict(type='text', text='é'), dict(type='text', text='second')],
                    _meta=dict(z=1, a=dict(b=2)), structuredContent={'ignored': 'mirror'})
    assert S.render(response) == 'é\nsecond\n{"a":{"b":2},"z":1}'
    response['content'].append(dict(type='image', data='pixels'))
    with pytest.raises(ValueError, match='nontext'):
        S.render(response)


def test_renderer_matches_gateway_ecmascript_numbers_and_key_enumeration():
    result = dict(content=[], _meta={'z': 1.0, '10': 2, '2': 3, 'tiny': 1e-6})
    assert S.render(result) == '\n{"2":3,"10":2,"tiny":0.000001,"z":1}'
    assert S.render(dict(content=[])) == '\nnull'


def test_blinding_retains_nested_substantive_model_and_locator_fields():
    question = dict(qid='private-q', arm='treatment', wording='Synthetic question')
    label = dict(qid='private-q', required_atomic_claims=[dict(model='substantive model',
                 evidence=[dict(origin='original edition', locator=dict(path='source:1'))])])
    value = G.packet(question, label, dict(answer='Original wording [source:1].', arm='control'), {}, 'a' * 32)
    assert value['reference']['required_atomic_claims'] == label['required_atomic_claims']
    assert 'qid' not in value['question'] and 'arm' not in value['question']
    assert value['answer'] == 'Original wording [source:1].'


def test_completed_records_are_immutable_and_seal_detects_tampering(tmp_path):
    S.write_once(tmp_path / 'a.json', dict(done=True))
    S.write_once(tmp_path / 'a.json', dict(done=True))
    with pytest.raises(ValueError, match='overwrite'):
        S.write_once(tmp_path / 'a.json', dict(done=False))
    S.seal(tmp_path, 'd')
    S.verify_seal(tmp_path, 'd')
    C.write(tmp_path / 'a.json', dict(done=False))
    with pytest.raises(ValueError, match='changed'):
        S.verify_seal(tmp_path, 'd')


def test_freeze_builder_copies_dependencies_and_delegated_approval(study):
    base, manifest = study['freeze'], study['manifest']
    assert manifest['approval']['approved_by'] == C.V.DELEGATED
    record = C.load(S.role_file(base / 'manifest.json', manifest, 'approval_record'))
    assert record['human_reviewed_freeze'] is False
    assert all(s in record['human_confirmation'] for s in C.V.DELEGATION)
    K.check_pins(base / 'manifest.json', manifest, study['config'])
    assert F.build(study['checked'], study['seed'] / 'config.json', study['pins'], base) == study['digest']


@pytest.mark.parametrize('what', ['labels', 'groups', 'decisions'])
def test_freeze_refuses_reduced_or_unaccepted_input(study, what):
    if what == 'labels':
        C.jsonl(study['checked'] / 'labels.jsonl', study['labels'][:-1])
    elif what == 'groups':
        C.write(study['checked'] / 'source-groups.json', dict(group_count=7, issues=[]))
    else:
        values = C.load(study['checked'] / 'label_review/decisions.json')
        next(iter(values.values()))['status'] = 'unresolved'
        C.write(study['checked'] / 'label_review/decisions.json', values)
    with pytest.raises(ValueError):
        F.build(study['checked'], study['seed'] / 'config.json', study['pins'], study['root'] / 'bad-freeze')


def test_registration_is_external_and_tampered_freeze_fails(study):
    manifest = study['freeze'] / 'manifest.json'
    with pytest.raises(ValueError, match='outside'):
        F.register(manifest, study['freeze'] / 'receipt.json', study['digest'])
    receipt = study['root'] / 'receipt.json'
    F.register(manifest, receipt, study['digest'])
    first = receipt.read_bytes()
    F.register(manifest, receipt, study['digest'])
    assert receipt.read_bytes() == first
    (study['freeze'] / 'method/PLAN.md').write_text('tampered synthetic freeze copy')
    with pytest.raises(ValueError, match='changed'):
        S.load_freeze(manifest, study['digest'])


@pytest.mark.parametrize('defect', ['counter', 'snapshot', 'privacy'])
def test_gateway_drift_invalidates_delivery(study, defect):
    evidence = R.Evidence(study['config'], 'control', FakeGateway(study['config'], 'one', defect=defect), count)
    with pytest.raises(R.ProtocolViolation):
        evidence.read('search', {}, 1)


def test_budget_is_cumulative_and_exhaustion_is_not_absence(study):
    evidence = R.Evidence(study['config'], 'control', FakeGateway(study['config'], 'one'), count)
    usages = []
    with pytest.raises(R.BudgetExhausted):
        for _ in range(50):
            _, log = evidence.read('search', {}, 1)
            usages.append(log['used'])
    assert usages == sorted(set(usages)) and 0 < usages[-1] <= 6000
    assert len(usages) > 1


@pytest.mark.parametrize('tool,args', [('coverage', {}), ('file_fallback', {}),
    ('legacy_read', {'operation': 'memory_write'}), ('mind_status', {'component': 'memory'})])
def test_no_bypass_or_added_tools_in_control(study, tool, args):
    evidence = R.Evidence(study['config'], 'control', FakeGateway(study['config'], 'one'), count)
    with pytest.raises(R.ProtocolViolation):
        evidence.read(tool, args, 1)


def test_answer_resume_and_no_context_carryover_between_arms(study):
    output, answers, _, _, model = answers_and_mapping(study)
    calls = len(model.calls)
    R.run(study['config'], study['questions'], study['digest'], output, model,
          lambda row: FakeGateway(study['config'], row['record_id']), count)
    assert len(model.calls) == calls == 384
    assert len(answers) == 192 and all(r['tool_attempts'] == 1 for r in answers.values())
    firsts = [p for p in model.calls if len(p['messages']) == 2]
    assert len(firsts) == 192
    assert all([m['role'] for m in p['messages']] == ['system', 'user'] for p in firsts)
    assert all(p['max_tokens'] == 1016 for p in model.calls if len(p['messages']) > 2)


def test_interrupted_attempt_never_repeats_model_call(study):
    directory = study['root'] / 'interrupted'
    C.write(directory / 'start.json', dict(manifest_sha256=study['digest'], qid='q', arm='control', budget_id='q-c',
                                         started_at=S.now(), session_id='s'))
    model = FakeModel()
    result = R.attempt(study['config'], dict(qid='q'), 'control', model,
                       FakeGateway(study['config'], 'q-c'), count, directory, study['digest'])
    assert result['status'] == 'crash' and model.calls == []


def test_preflight_has_no_study_question_and_checks_native_context(study):
    seen = []
    def native(request):
        seen.append(request)
        return dict(input_sha256=C.sha(C.encoded(request)), clipped=False,
                    input_tokens=10000, context_limit=32768)
    value = R.synthetic_preflight(study['config'], {arm: FakeGateway(study['config'], 'probe-' + arm) for arm in S.ARMS}, count, native)
    assert len(value['probes']) == 2 and len(seen) == 2
    assert all('Synthetic capacity' in r['messages'][1]['content'] for r in seen)
    with pytest.raises(ValueError, match='context'):
        R.synthetic_preflight(study['config'], {arm: FakeGateway(study['config'], 'probe-' + arm) for arm in S.ARMS}, count,
            lambda r: dict(input_sha256=C.sha(C.encoded(r)), clipped=True, input_tokens=10000, context_limit=32768))


def test_blind_packets_have_no_arm_or_transport_and_lane_ids_differ(study):
    _, _, scoring, mapping, _ = answers_and_mapping(study)
    ids = [{e['blind_id'] for e in mapping['lanes'][lane]} for lane in S.LANES]
    assert not ids[0] & ids[1]
    prompts, schema = scoring_assets()
    for entries in mapping['lanes'].values():
        for entry in entries:
            text = C.encoded(G.message(entry, prompts[0], schema))
            assert 'control' not in text and 'treatment' not in text
            assert 'budget_id' not in text and 'record_id' not in text and 'model_id' not in text
            assert entry['packet']['answer'] == 'Synthetic evidence [source:1].'


def test_scores_resume_and_exactly_one_reconciliation_round(study):
    _, _, scoring, mapping, _ = answers_and_mapping(study)
    prompts, schema = scoring_assets()
    reviewer = FakeReviewer(disputed=True)
    G.run(mapping, scoring, prompts, schema, reviewer, max_tokens=1000000, call_ceiling=2048)
    assert len(reviewer.calls) == 768
    for _, message in reviewer.calls[384:]:
        assert set(message['peer_notes']) == {'claims', 'scope_qualifications'}
        assert message['initial']['round'] == 0
    G.run(mapping, scoring, prompts, schema, reviewer, max_tokens=1000000, call_ceiling=2048)
    assert len(reviewer.calls) == 768
    grades = A.load_grades(scoring, study['config'], study['freeze'])
    assert all(set(rounds) == {0, 1} for records in grades.values() for rounds in records.values())


def test_scorer_refuses_invalid_schema_and_never_retries(study):
    _, _, scoring, mapping, _ = answers_and_mapping(study)
    prompts, schema = scoring_assets()
    calls = []
    def bad(*args):
        result = FakeReviewer()(*args)
        result['review']['credit'] = 2
        calls.append(True)
        return result
    with pytest.raises(ValueError):
        G.run(mapping, scoring, prompts, schema, bad, max_tokens=10000, call_ceiling=2048)
    with pytest.raises(ValueError, match='reservation'):
        G.run(mapping, scoring, prompts, schema, bad, max_tokens=10000, call_ceiling=2048)
    assert calls == [True]


def test_scoring_stops_before_call_at_token_cap(study):
    _, _, scoring, mapping, _ = answers_and_mapping(study)
    prompts, schema = scoring_assets()
    reviewer = FakeReviewer()
    with pytest.raises(ValueError, match='cap'):
        G.run(mapping, scoring, prompts, schema, reviewer, max_tokens=1024, call_ceiling=2048)
    assert reviewer.calls == []


def hand_fixture(study, *, benefit=True):
    questions, answers, grades = study['questions'], {}, {lane: {} for lane in S.LANES}
    for q in questions:
        for arm in S.ARMS:
            rid = S.key(q['qid'], arm)
            answers[rid] = dict(qid=q['qid'], arm=arm, status='complete')
            supported = arm == 'treatment' or q['class'] == 'lookup' or not benefit
            for lane in S.LANES:
                grades[lane][rid] = {0: grade('a' * 32, category='supported' if supported else 'unsupported')}
    return questions, answers, grades


def test_hand_computed_all_gain_primary_and_zero_lookup_harm(study):
    q, answers, grades = hand_fixture(study)
    result = A.analyze(q, answers, grades, study['digest'])
    assert result['decision'] == 'benefit_under_two_independent_model_reviewers'
    assert result['intervals']['credit']['primary_d'] == dict(point=1, lower=1, upper=1, n=48,
        units='percentage points', reported_point=100, reported_lower=100, reported_upper=100)
    assert result['main']['lookup']['losses'] == 0
    assert result['agreement']['before_count'] == result['agreement']['after_count'] == 192


def test_disagreement_zero_applies_last_to_control_failure(study):
    q, answers, grades = hand_fixture(study)
    rid = S.key(next(q['qid'] for q in q if q['class'] == 'lookup'), 'control')
    answers[rid]['status'] = 'timeout'
    grades[S.LANES[1]][rid][0] = grade('a' * 32, category='unsupported')
    for lane in S.LANES:
        grades[lane][rid][1] = copy.deepcopy(grades[lane][rid][0])
    observations, agreement = A.resolve(q, answers, grades)
    row = next(r for r in observations if S.key(r['qid'], 'control') == rid)
    assert row['control']['credit'] == row['control']['conservative'] == 0
    assert agreement['before_count'] == agreement['after_count'] == 191
    assert agreement['remaining_disagreement_ids'] == [rid]


def test_gains_do_not_cancel_lookup_loss(study):
    q, answers, grades = hand_fixture(study, benefit=False)
    lookups = [r for r in q if r['class'] == 'lookup']
    for lane in S.LANES:
        grades[lane][S.key(lookups[0]['qid'], 'control')][0] = grade('a' * 32, category='unsupported')
        grades[lane][S.key(lookups[1]['qid'], 'treatment')][0] = grade('a' * 32, category='unsupported')
    result = A.analyze(q, answers, grades, study['digest'])
    assert result['main']['lookup']['signed_d'] == 0
    assert result['main']['lookup']['losses'] == 1
    assert result['decision'] == 'lookup_harm_exceeds_allowance'


def test_missing_or_second_reconciliation_invalidates_grading(study):
    q, answers, grades = hand_fixture(study)
    rid = next(iter(answers))
    grades[S.LANES[0]][rid][2] = grade('a' * 32)
    with pytest.raises(ValueError, match='reconciliation'):
        A.resolve(q, answers, grades)


def test_no_benefit_is_valid_analysis_and_result_changes_are_detectable(study):
    q, answers, grades = hand_fixture(study, benefit=False)
    result = A.analyze(q, answers, grades, study['digest'])
    assert result['decision'] == 'inconclusive_no_benefit_claim'
    assert result['gates']['validity'] is True
    altered = copy.deepcopy(result)
    altered['decision'] = 'benefit_under_two_independent_model_reviewers'
    assert altered != A.analyze(q, answers, grades, study['digest'])


def test_heterogeneous_source_clusters_match_hand_derived_interval(study):
    q, answers, grades = hand_fixture(study)
    q = copy.deepcopy(q)
    for kind in C.CLASSES:
        selected = [r for r in q if r['class'] == kind]
        for index, row in enumerate(selected):
            row['source_group_id'] = f'g-{index // 3}'
            if kind != 'lookup' and index < 3:
                for lane in S.LANES:
                    grades[lane][S.key(row['qid'], 'control')][0] = grade('a' * 32)
                    grades[lane][S.key(row['qid'], 'treatment')][0] = grade('a' * 32, category='unsupported')
    result = A.analyze(q, answers, grades, study['digest'])
    ci = result['intervals']['credit']['primary_d']
    # 7 all-gain clusters and 1 all-loss cluster: point 6/8.
    # Bootstrap d=1-N_bad/4, N_bad~Binomial(8,1/8); percentile endpoints .25,1.
    assert (ci['point'], ci['lower'], ci['upper']) == (.75, .25, 1)


def synthetic_authority(study, output):
    database = study['root'] / 'fake-authority.sqlite'
    with sqlite3.connect(database) as db:
        db.execute('CREATE TABLE budgets(id, client, cap, used, counter, serialization)')
        db.execute('CREATE TABLE deliveries(read_id, budget_id, tokens, rendered_sha256)')
        for terminal in output.glob('records/*/terminal.json'):
            record = C.load(terminal)
            logs = [C.load(p) for p in sorted((terminal.parent / 'tools').glob('*-result.json'))]
            db.execute('INSERT INTO budgets VALUES(?,?,?,?,?,?)', (record['budget_id'], 'client-' + record['budget_id'],
                       6000, record['evidence_tokens'], study['config']['protocol']['budget']['counter'],
                       study['config']['protocol']['budget']['renderer_revision']))
            for log in logs:
                db.execute('INSERT INTO deliveries VALUES(?,?,?,?)',
                           (log['read_id'], record['budget_id'], log['charge'], log['rendered_sha256']))
    return database


def test_full_synthetic_check_passes_no_benefit_and_rejects_tampered_result(study):
    manifest = study['freeze'] / 'manifest.json'
    receipt = study['root'] / 'receipt.json'
    F.register(manifest, receipt, study['digest'])
    output, answers, scoring, mapping, _ = answers_and_mapping(study)
    database = synthetic_authority(study, output)
    authority = U.export(database, output, study['digest'], study['config'])
    C.write(output / 'authority-deliveries.json', authority)
    admission = dict(manifest_sha256=study['digest'], approved_by=C.V.DELEGATED, at=S.now(), synthetic=True,
        effective_generation=dict(temperature=0, maximum_answer_tokens=1024, model_seed=None),
        **dict.fromkeys(('renderer_parity', 'cumulative_accounting', 'unique_binding', 'no_bypass',
              'native_context_both_arms', 'source_model_adapter_pins', 'sandbox_isolation',
              'reviewer_isolation', 'relay_preserves_generation'), True))
    C.write(output / 'admission.json', admission)
    S.seal(output, study['digest'])
    prompts, schema = scoring_assets()
    G.run(mapping, scoring, prompts, schema, FakeReviewer(), max_tokens=1000000, call_ceiling=2048)
    grades = A.load_grades(scoring, study['config'], study['freeze'])
    result = A.analyze(study['questions'], answers, grades, study['digest'])
    result_path = study['root'] / 'result.json'
    C.write(result_path, result)
    verified = K.check(manifest, study['digest'], receipt, output, scoring, result_path,
                       counter=count, allow_synthetic=True)
    assert verified['decision'] == 'inconclusive_no_benefit_claim'
    with pytest.raises(ValueError, match='synthetic'):
        K.check(manifest, study['digest'], receipt, output, scoring, result_path, counter=count)
    altered = dict(result, decision='fabricated benefit')
    C.write(result_path, altered)
    with pytest.raises(ValueError, match='not reproduced'):
        K.check(manifest, study['digest'], receipt, output, scoring, result_path,
                counter=count, allow_synthetic=True)
    # CLI has no synthetic override and cannot certify this fictional run.
    command = ['bash', str(C.ROOT / 'scripts/fp/check-answer-benefit.sh'), '--manifest', str(manifest),
               '--expected-sha256', study['digest'], '--receipt', str(receipt), '--answers', str(output),
               '--scoring', str(scoring), '--result', str(result_path)]
    checked = subprocess.run(command, capture_output=True, text=True)
    assert checked.returncode == 1 and 'coordinator on delegation' in checked.stderr


def test_authority_detects_unlogged_delivery(study):
    output, _, _, _, _ = answers_and_mapping(study)
    database = synthetic_authority(study, output)
    with sqlite3.connect(database) as db:
        bid = db.execute('SELECT id FROM budgets LIMIT 1').fetchone()[0]
        db.execute('INSERT INTO deliveries VALUES(?,?,?,?)', ('unlogged', bid, 3, 'f' * 64))
    with pytest.raises(ValueError, match='unaccounted'):
        U.export(database, output, study['digest'], study['config'])


def test_live_cli_stops_before_any_network_call(study, monkeypatch):
    receipt = study['root'] / 'receipt.json'
    manifest = study['freeze'] / 'manifest.json'
    F.register(manifest, receipt, study['digest'])
    monkeypatch.setattr(R, 'post', lambda *a, **k: pytest.fail('network call prohibited'))
    monkeypatch.setattr(sys, 'argv', ['ab_answers', '--manifest', str(manifest), '--receipt', str(receipt),
        '--expected-sha256', study['digest'], '--output', str(study['root'] / 'live'),
        '--model-url', 'http://synthetic.invalid/v1/chat/completions', '--model-key-file', '/never/read/key',
        '--gateway-bindings', '/never/read/routes'])
    with pytest.raises(SystemExit) as stopped:
        R.main()
    assert stopped.value.code == 1


@pytest.mark.parametrize('violation', ['model', 'tools', 'memory', 'images', 'python'])
def test_runtime_refuses_configuration_drift(study, violation):
    config = copy.deepcopy(study['config'])
    if violation == 'model':
        config['protocol']['answer_model']['family'] = 'gpt'
    elif violation == 'tools':
        config['tools']['control'].append(config['tools']['treatment'][-1])
    elif violation == 'memory':
        config['memory_writes'] = True
    elif violation == 'images':
        config['image_reads'] = 1
    else:
        config['protocol']['execution']['python_version'] = '3.0.0'
    with pytest.raises(ValueError):
        S.runtime_check(config)


def test_tool_attempt_limit_is_32_and_no_automatic_retry(study):
    calls = []
    def model(payload, timeout):
        calls.append(payload)
        message = dict(role='assistant', content=None, tool_calls=[dict(id=f'c-{i}', type='function',
                       function=dict(name='search', arguments='{}')) for i in range(33)])
        return dict(usage=dict(completion_tokens=100), choices=[dict(message=message, finish_reason='tool_calls')])
    q = study['questions'][0]
    gateway = FakeGateway(study['config'], 'limit', counter=lambda s: 1)
    result = R.attempt(study['config'], q, 'control', model, gateway, lambda s: 1,
                       study['root'] / 'tool-limit', study['digest'])
    assert result['status'] == 'tool_limit' and result['tool_attempts'] == gateway.serial == 32
    assert len(calls) == 1


@pytest.mark.parametrize('tokens,status,violation', [(1024, 'output_limit', False), (1025, 'protocol_violation', True)])
def test_native_output_cap_and_limit_failure(study, tokens, status, violation):
    def model(payload, timeout):
        return dict(usage=dict(completion_tokens=tokens), choices=[dict(
            message=dict(role='assistant', content='Partial synthetic answer.'), finish_reason='length')])
    result = R.attempt(study['config'], study['questions'][0], 'control', model,
                       FakeGateway(study['config'], 'output'), count,
                       study['root'] / 'output-limit', study['digest'])
    assert result['status'] == status and result['violation'] is violation


def test_600_second_deadline_stops_further_tool_reads(study):
    elapsed = [0]
    def model(payload, timeout):
        assert timeout == 600
        elapsed[0] = 601
        return FakeModel()(payload, timeout)
    gateway = FakeGateway(study['config'], 'deadline')
    result = R.attempt(study['config'], study['questions'][0], 'control', model, gateway, count,
                       study['root'] / 'deadline', study['digest'], clock=lambda: elapsed[0])
    assert result['status'] == 'timeout' and gateway.serial == 0 and result['output_tokens'] == 8


def test_backend_failure_is_terminal_with_retained_failure_log(study):
    calls = []
    def model(payload, timeout):
        calls.append(True)
        raise OSError('synthetic transport failure')
    directory = study['root'] / 'backend-failure'
    for _ in range(2):
        result = R.attempt(study['config'], study['questions'][0], 'control', model,
                           FakeGateway(study['config'], 'failed'), count, directory, study['digest'])
    assert calls == [True] and result['status'] == 'backend_failure'
    assert C.load(directory / 'failure.json')['phase'] == 'model'


def test_evidence_counter_fingerprint_matches_gateway_algorithm(monkeypatch):
    import hashlib
    import importlib.metadata
    from types import SimpleNamespace
    ranks = {b'b': 0, b'a': 1}
    fingerprint = hashlib.sha256(b'a' + (1).to_bytes(4, 'big') + b'b' + (0).to_bytes(4, 'big')).hexdigest()
    monkeypatch.setattr(importlib.metadata, 'version', lambda name: '0.14.0')
    monkeypatch.setitem(sys.modules, 'tiktoken', SimpleNamespace(get_encoding=lambda name: SimpleNamespace(
        _mergeable_ranks=ranks, encode=lambda text, **kwargs: list(text))))
    token_count = K.tokenizer(dict(protocol=dict(budget=dict(vocabulary_sha256=fingerprint))))
    assert token_count('abc') == 3


def test_scoring_usage_over_ceiling_is_not_a_grade(study):
    _, _, scoring, mapping, _ = answers_and_mapping(study)
    prompts, schema = scoring_assets()
    def excessive(*args):
        value = FakeReviewer()(*args)
        value['usage']['total_tokens'] = 2049
        return value
    with pytest.raises(ValueError, match='ceiling'):
        G.run(mapping, scoring, prompts, schema, excessive, max_tokens=10000, call_ceiling=2048)
    assert list(scoring.glob('reviews/*/*/*/raw.json'))
    assert not list(scoring.glob('reviews/*/*/*/review.json'))


@pytest.mark.parametrize('decision', ['inconclusive_no_benefit_claim', 'lookup_harm_exceeds_allowance',
                                    'evidence_of_loss_in_this_pilot', 'benefit_under_two_independent_model_reviewers'])
def test_check_exit_zero_tracks_validity_not_result_direction(monkeypatch, capsys, decision):
    monkeypatch.setattr(K, 'check', lambda *args, **kwargs: dict(decision=decision))
    monkeypatch.setattr(sys, 'argv', ['ab_check', '--manifest', 'synthetic-manifest', '--receipt', 'synthetic-receipt',
        '--answers', 'synthetic-answers', '--scoring', 'synthetic-scoring', '--result', 'synthetic-result',
        '--expected-sha256', 'a' * 64])
    assert K.main() == 0
    output = capsys.readouterr().out
    assert decision in output and 'coordinator on delegation' in output


def test_disputed_grade_requires_both_one_round_regrades(study):
    q, answers, grades = hand_fixture(study)
    rid = next(iter(answers))
    grades[S.LANES[1]][rid][0] = grade('a' * 32, category='unsupported')
    grades[S.LANES[0]][rid][1] = grade('a' * 32, 1)
    with pytest.raises(ValueError, match='reconciliation'):
        A.resolve(q, answers, grades)


def test_gold_error_invalidates_grading_without_relabeling():
    schema = C.load(S.ASSETS / 'grade.schema.json')
    value = grade('a' * 32)
    value['gold_error'] = True
    with pytest.raises(ValueError, match='gold error'):
        S.validate_grade(value, 'a' * 32, 0, schema)


@pytest.mark.parametrize('lane', S.LANES)
def test_native_reviewer_uses_fresh_tool_disabled_prescribed_cli_with_fakes(lane):
    from types import SimpleNamespace
    seen = []
    value = grade('a' * 32)
    def fake_runner(argv, **kwargs):
        seen.append((argv, kwargs))
        if argv[1:] == ['--version']:
            return SimpleNamespace(stdout='synthetic-cli/1\n')
        if lane == S.LANES[0]:
            data = C.encoded(dict(structured_output=value, usage=dict(input_tokens=10, output_tokens=5,
                                     cache_read_input_tokens=2, cache_creation_input_tokens=3)))
        else:
            data = C.encoded(dict(type='item.completed', item=dict(type='agent_message', text=C.encoded(value)))).replace('\n', '') + '\n'
            data += C.encoded(dict(type='turn.completed', usage=dict(input_tokens=10, output_tokens=5, cached_input_tokens=2))).replace('\n', '') + '\n'
        return SimpleNamespace(stdout=data)
    schema = C.load(S.ASSETS / 'grade.schema.json')
    request = dict(prompt=dict(output_schema=schema, packet=dict(blind_id='a' * 32)), max_total_tokens=100)
    first = N.review(lane, 'synthetic-cli/1', request, runner=fake_runner)
    second = N.review(lane, 'synthetic-cli/1', request, runner=fake_runner)
    assert first['isolation']['session_id'] != second['isolation']['session_id']
    assert first['review'] == value
    assert first['usage']['total_tokens'] == (20 if lane == S.LANES[0] else 15)
    invocations = [item for item in seen if item[0][1:] != ['--version']]
    assert invocations[0][1]['cwd'] != invocations[1][1]['cwd']
    argv = invocations[0][0]
    assert C.V.REVIEWER_MODELS[lane][0] in argv
    if lane == S.LANES[0]:
        assert argv[argv.index('--tools') + 1] == '' and '--no-session-persistence' in argv
        assert '--strict-mcp-config' in argv
    else:
        assert '--ephemeral' in argv and '--ignore-user-config' in argv
        assert 'features.shell_tool=false' in argv and 'features.unified_exec=false' in argv


def test_native_reviewer_cli_version_drift_stops_before_model_invocation():
    from types import SimpleNamespace
    calls = []
    def fake_runner(argv, **kwargs):
        calls.append(argv)
        return SimpleNamespace(stdout='drifted-cli/2')
    with pytest.raises(ValueError, match='version'):
        N.review(S.LANES[0], 'frozen-cli/1', dict(prompt={}, max_total_tokens=100), runner=fake_runner)
    assert calls == [['claude', '--version']]


@pytest.mark.parametrize('timeout', [False, True])
def test_parent_reviewer_wrapper_has_separate_process_group_and_kills_it_on_timeout(monkeypatch, timeout):
    calls, killed = [], []
    response = dict(review={'synthetic': True}, usage=dict(total_tokens=1))
    class Process:
        pid = 987654
        returncode = 0
        def __init__(self, argv, **kwargs):
            assert argv == ['synthetic-wrapper'] and kwargs['start_new_session'] is True
        def communicate(self, input=None, timeout=None):
            calls.append((input, timeout))
            if globals_timeout and input is not None:
                raise subprocess.TimeoutExpired('synthetic-wrapper', timeout)
            return C.encoded(response), None
    globals_timeout = timeout
    monkeypatch.setattr(G.subprocess, 'Popen', Process)
    monkeypatch.setattr(G.os, 'killpg', lambda pid, sig: killed.append((pid, sig)))
    transport = G.IsolatedCLI(dict(protocol=dict(reviewers=dict(answer_reviewers=[dict(lane=S.LANES[0], cli_version='synthetic/1')])),
        reviewer_transports={S.LANES[0]: dict(argv=['synthetic-wrapper'], cli_version='synthetic/1',
        isolation_accepted=True, model_id='claude-fable-5-1', timeout_seconds=10)}))
    if timeout:
        assert transport(S.LANES[0], dict(synthetic=True), 100)['transport_error'] == 'TimeoutExpired'
        assert killed[0][0] == 987654 and len(calls) == 2
    else:
        assert transport(S.LANES[0], dict(synthetic=True), 100) == response
        assert killed == [] and len(calls) == 1


def test_native_reviewer_retains_invalid_raw_output_without_repair():
    from types import SimpleNamespace
    calls = []
    def fake_runner(argv, **kwargs):
        calls.append(argv)
        return SimpleNamespace(stdout='synthetic-cli/1' if argv[1:] == ['--version'] else 'invalid synthetic JSON')
    value = N.review(S.LANES[0], 'synthetic-cli/1', dict(prompt=dict(output_schema=scoring_assets()[1]),
                     max_total_tokens=100), runner=fake_runner)
    assert value['raw_cli_stdout'] == 'invalid synthetic JSON' and value['usage'] == {}
    assert len(calls) == 2  # Version check and exactly one model invocation (both faked).


@pytest.mark.parametrize('value', [{'api_key': 'synthetic-only'},
    {'url': 'https://synthetic.invalid/object?X-Amz-Signature=fake'},
    {'url': 'https://synthetic.invalid/object?a=b&sig=fake'}])
def test_freeze_privacy_scan_refuses_secret_fields_and_signed_urls(value):
    with pytest.raises(ValueError):
        S.clean_secrets(value)
