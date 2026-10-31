#!/usr/bin/env python3
"""Reproduce an AB8 study; validity, never benefit direction, controls exit status."""
import argparse
from pathlib import Path
import sys

if __package__ in (None, ''):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from scripts.fp import ab_analysis as A
from scripts.fp import ab_answers as R
from scripts.fp import ab_score as G
from scripts.fp import ab_study as S
from scripts.fp import ab_live as L
from scripts.fp.ab_study import C, V


def tokenizer(config):
    import importlib.metadata
    import tiktoken
    C.require(importlib.metadata.version('tiktoken') == '0.14.0', 'unpinned evidence tokenizer')
    encoding = tiktoken.get_encoding('cl100k_base')
    # Match the gateway vocabulary fingerprint exactly; do not guess a hash algorithm.
    import hashlib
    hasher = hashlib.sha256()
    for token, rank in sorted(encoding._mergeable_ranks.items()):
        hasher.update(token)
        hasher.update(rank.to_bytes(4, 'big'))
    C.require(hasher.hexdigest() == config['protocol']['budget']['vocabulary_sha256'], 'vocabulary fingerprint differs')
    return lambda text: len(encoding.encode(text, disallowed_special=()))


def after(value, registered):
    C.require(S.time_value(value) > S.time_value(registered), 'study event is not after registration')


def check_pins(manifest_path, manifest, config):
    import importlib.metadata
    import subprocess
    base = Path(manifest_path).resolve().parent
    for role in ('source_snapshot', 'baseline', 'graph_snapshot', 'gateway_contract',
                 'analysis_implementation', 'label_review', 'prompts'):
        path = S.role_file(manifest_path, manifest, role)
        inventory = C.load(path)
        S.verify_inventory(path.parent if role in ('source_snapshot', 'baseline', 'graph_snapshot', 'gateway_contract') else base,
                           inventory)
    inventory = C.load(S.role_file(manifest_path, manifest, 'analysis_implementation'))
    for item in inventory['files']:
        if item['path'].startswith('implementation/scripts/fp/'):
            current = C.ROOT / item['path'].removeprefix('implementation/')
            C.require(current.is_file() and V.digest(current) == item['sha256'], 'executed implementation differs from freeze')
    runtime = C.load(base / 'implementation/runtime.json')
    C.require(runtime['python'] == '.'.join(map(str, sys.version_info[:3])) and
              runtime['node'] == subprocess.check_output(['node', '--version'], text=True).strip() and
              all(importlib.metadata.version(name) == version for name, version in runtime['dependencies'].items()),
              'runtime/dependency lock differs')
    for a in [*config['amendments'], config['answer_prompt'], *config['scoring_assets']]:
        path = V.local_file(base, a['path'])
        C.require(C.artifact(path, base) == a, 'configured asset changed')
    C.require(config['answer_instructions'] == V.local_file(base, config['answer_prompt']['path']).read_text(),
              'answer prompt differs from frozen common instructions')
    graph = C.load(S.role_file(manifest_path, manifest, 'graph_snapshot'))
    gate = graph.get('acceptance', {})
    C.require(gate == dict(known_present_cases=12, false_absences=0, incomplete_cases=12,
                          correct_unknowns=12, invalid_locators=0, silent_truncation=False), 'graph/C078 prerequisite gate failed')


def check_answers(questions, answers_path, config, digest, registered, counter, *, native=None):
    answers_path = Path(answers_path)
    C.require(C.load(answers_path / 'schedule.json') == S.schedule(questions), 'schedule differs')
    terminal_paths = list(answers_path.glob('records/*/terminal.json'))
    C.require(len(terminal_paths) == 192, '192 terminal records required')
    expected_ids = {r['record_id'] for r in S.schedule(questions)}
    C.require({p.parent.name for p in terminal_paths} == expected_ids, 'answer record set differs')
    answers, budgets, sessions, previous_end, all_reads = {}, set(), set(), None, []
    qmap = {q['qid']: q for q in questions}
    for row in S.schedule(questions):
        directory = answers_path / 'records' / row['record_id']
        record = C.load(directory / 'terminal.json')
        start = C.load(directory / 'start.json')
        C.require(record['manifest_sha256'] == digest and start['manifest_sha256'] == digest,
                  'answer manifest binding differs')
        C.require(all(record.get(k) == v for k, v in start.items()), 'terminal/start record differs')
        C.require(record['qid'] == row['qid'] and record['arm'] == row['arm'], 'terminal identity differs')
        C.require(record['status'] in ('complete', *S.FAILURES) and record['violation'] is False,
                  'protocol violation or unknown terminal state')
        after(record['started_at'], registered)
        after(record['ended_at'], registered)
        C.require(S.time_value(record['ended_at']) >= S.time_value(record['started_at']), 'negative attempt duration')
        if previous_end is not None:
            C.require(S.time_value(record['started_at']) >= S.time_value(previous_end), 'concurrent/cross-arm attempt')
        previous_end = record['ended_at']
        C.require(record['budget_id'] not in budgets and record['session_id'] not in sessions, 'cross-arm budget/session reuse')
        budgets.add(record['budget_id'])
        sessions.add(record['session_id'])
        gateway = type('AuditGateway', (), dict(budget_id=record['budget_id']))()
        evidence = R.Evidence(config, row['arm'], gateway, counter)
        model_requests = sorted((directory / 'model').glob('*-request.json'))
        expected_messages = R.payload(config, qmap[row['qid']], row['arm'])['messages']
        generated, count, text, status = 0, 0, '', 'blank'
        failure = C.load(directory / 'failure.json') if record['status'] != 'complete' else None
        if failure:
            after(failure['at'], registered)
            C.require(failure['status'] == record['status'], 'failure status differs')
        for index, request_path in enumerate(model_requests):
            C.require(request_path.name == f'{index:02}-request.json', 'missing/repeated model request')
            request = C.load(request_path)
            after(request['at'], registered)
            expected = R.payload(config, qmap[row['qid']], row['arm'], expected_messages)
            if not L.enabled(config):
                expected['max_tokens'] = 1024 - generated
            C.require(request['payload'] == expected, 'model prompt/settings, tool schemas or session history differ')
            response_path = request_path.with_name(f'{index:02}-response.json')
            if not response_path.exists():
                C.require(index == len(model_requests) - 1 and failure is not None and
                          failure['phase'] in ('model', 'interrupted') and
                          record['status'] in ('backend_failure', 'timeout', 'crash'), 'unexplained missing model response')
                break
            response = C.load(response_path)
            after(response['at'], registered)
            body = response['payload']
            if L.enabled(config):
                C.require(native is not None, 'native output/context tokenizer required')
                content = body['choices'][0]['message'].get('content') or ''
                C.require(body['usage']['answer_tokens'] == native(content), 'visible output counter differs')
                context = native.context(request['payload'], body['native_input']['context_limit'])
                C.require(context == body['native_input'] and context['input_tokens'] + 1032 <= context['context_limit'],
                          'native full context proof differs')
                generated += body['usage']['answer_tokens']
                if body.get('output_cap_reached'):
                    C.require(body.get('stream_closed_at_cap') is True and record['status'] == 'output_cap_reached',
                              'output cap cancellation/status differs')
            else:
                generated += body['usage']['completion_tokens']
            C.require(generated <= 1024, 'output cap exceeded')
            choice = body['choices'][0]
            assistant = choice['message']
            expected_messages.append(assistant)
            calls = assistant.get('tool_calls', [])
            if not calls:
                text = assistant.get('content') or ''
                status = 'complete' if text.strip() else 'blank'
            for call in calls:
                if count >= record['tool_attempts'] and record['status'] in ('tool_limit', 'timeout', 'crash'):
                    break
                count += 1
                C.require(count <= 32, 'tool attempt cap exceeded')
                tool_start = C.load(directory / f'tools/{count:02}-start.json')
                after(tool_start['at'], registered)
                name, args = call['function']['name'], V.decode(call['function']['arguments'])
                C.require(tool_start['name'] == name and tool_start['arguments'] == args and
                          tool_start['call_id'] == call['id'] and tool_start['budget_id'] == record['budget_id'],
                          'tool attempt binding differs')
                log_path = directory / f'tools/{count:02}-result.json'
                if not log_path.exists():
                    C.require(failure is not None and count == record['tool_attempts'] and
                              record['status'] in ('budget_exhausted', 'backend_failure', 'timeout', 'crash'),
                              'unexplained missing gateway result')
                    break
                log = C.load(log_path)
                after(log['at'], registered)
                C.require(tool_start['name'] == log['name'] == name and tool_start['arguments'] == log['arguments'] == args and
                          tool_start['call_id'] == call['id'] and tool_start['budget_id'] == record['budget_id'], 'tool request binding differs')
                # Replay the delivered gateway bytes through exactly the runner's validator.
                gateway.call = lambda *args, _result=log['response'], **kwargs: _result
                rendered, reproduced = evidence.read(name, args, 1)
                C.require(all(log[k] == reproduced[k] for k in log if k != 'at'), 'evidence log/hash/charge differs')
                all_reads.append(dict(budget_id=record['budget_id'], read_id=log['read_id'],
                                      charge=log['charge'], rendered_sha256=log['rendered_sha256']))
                expected_messages.append(dict(role='tool', tool_call_id=call['id'], content=rendered))
        C.require(generated == record['output_tokens'] and count == record['tool_attempts'] and evidence.used == record['evidence_tokens'],
                  'terminal actual-use counts differ')
        if record['status'] == 'complete':
            C.require(status == 'complete' and record['answer'] == text, 'final answer differs from model output')
        answers[row['record_id']] = record
    return answers, all_reads


def check_grading(scoring, config, freeze, questions, labels, answers, digest, registered):
    scoring = Path(scoring)
    mapping = C.load(scoring / 'private-mapping.json')
    C.require(mapping['manifest_sha256'] == digest, 'mapping manifest differs')
    qmap, lmap = ({r['qid']: r for r in rows} for rows in (questions, labels))
    originals = C.load(Path(freeze) / 'checked/originals.json')
    scopes = C.load(Path(freeze) / 'checked/scope-ledger.json')
    tasks = C.load(Path(freeze) / 'checked/requirement-sets.json')
    blind_ids = set()
    for lane in S.LANES:
        for entry in mapping['lanes'][lane]:
            rid, bid = entry['record_id'], entry['blind_id']
            C.require(bid not in blind_ids, 'blind ID reused across reviewers')
            blind_ids.add(bid)
            answer = answers[rid]
            question = qmap[answer['qid']]
            expected = G.packet(question, lmap[answer['qid']], answer,
                                G.reference_evidence(question, originals, scopes, tasks), bid)
            C.require(entry['packet'] == expected, 'blind packet changed substantive answer/reference or leaked metadata')
    grades = A.load_grades(scoring, config, freeze)
    initial = C.load(scoring / 'initial-lock.json')
    after(initial['at'], registered)
    C.require(initial['manifest_sha256'] == digest and initial['hashes'] == {
        lane + ':' + rid: C.sha(C.encoded(rounds[0])) for lane, records in grades.items() for rid, rounds in records.items()},
        'initial lock differs')
    sessions = set()
    starts = list(scoring.glob('reviews/*/*/*/start.json'))
    initial_disputes = sorted(rid for rid in grades[S.LANES[0]] if not A.agreement(
        grades[S.LANES[0]][rid][0], grades[S.LANES[1]][rid][0]))
    C.require(C.load(scoring / 'disputed.json') == initial_disputes and
              len(starts) == 384 + 2 * len(initial_disputes), 'review count/disputed inventory differs')
    for start in starts:
        record = C.load(start)
        after(record['at'], registered)
        if record['round'] == 1:
            C.require(S.time_value(record['at']) > S.time_value(initial['at']), 'reconciliation before both lanes lock')
        validation = C.load(start.with_name('validation.json'))
        after(validation['at'], registered)
        C.require(S.time_value(validation['at']) >= S.time_value(record['at']), 'review completed before start')
        if record['round'] == 0:
            C.require(S.time_value(validation['at']) < S.time_value(initial['at']), 'initial review not locked before reconciliation')
        sid = validation['session_id']
        C.require(sid not in sessions, 'review session reused')
        sessions.add(sid)
        raw = C.load(start.with_name('raw.json'))
        isolation = raw['isolation']
        C.require(isolation['fresh_session'] is True and isolation['packet_only'] is True and isolation['tools'] == [] and
                  isolation['session_id'] == sid and isolation['model_id'] == V.REVIEWER_MODELS[record['lane']][0],
                  'review isolation/lane proof differs')
        C.require(raw['review'] == C.load(start.with_name('review.json')) and
                  raw['usage']['total_tokens'] == validation['tokens'] <= record['reservation'], 'review raw JSON/usage differs')
    cap = C.load(scoring / 'token-cap.json')
    C.require(G.charged_tokens(scoring) <= cap['max_tokens'], 'scoring token cap exceeded')
    return grades


def audit_answer_inputs(manifest_path, expected, receipt_path, answers_path, *, counter=None, allow_synthetic=False):
    manifest, digest, config, questions = S.load_freeze(manifest_path, expected)
    registration = S.receipt(receipt_path, digest, manifest)
    S.runtime_check(config)
    C.require(manifest['approval']['approved_by'] == V.DELEGATED, 'freeze not approved by coordinator on delegation')
    check_pins(manifest_path, manifest, config)
    S.verify_seal(answers_path, digest)
    admission = C.load(Path(answers_path) / 'admission.json')
    C.require(admission['manifest_sha256'] == digest and admission['approved_by'] == V.DELEGATED,
              'admission/approval provenance differs')
    after(admission['at'], registration['registered_at'])
    C.require(allow_synthetic or admission.get('synthetic') is False, 'synthetic proof cannot certify a live study')
    C.require(admission['effective_generation'] == dict(temperature=0, maximum_answer_tokens=1024,
              model_seed=manifest['protocol']['execution']['model_seed']), 'effective generation settings differ')
    C.require(all(admission.get(k) is True for k in ('renderer_parity', 'cumulative_accounting', 'unique_binding',
                  'no_bypass', 'native_context_both_arms', 'source_model_adapter_pins', 'sandbox_isolation',
                  'reviewer_isolation')), 'preflight/isolation/pin requirement unproved')
    native = None
    if L.enabled(config):
        C.require(admission['generation_policy'] == config['generation_policy'] and
                  admission.get('engine_sampling_verified') is True and admission.get('visible_output_cap_verified') is True,
                  'AB9 sampling/stream-cap proof missing')
        context_limit = L.validate_status(admission['engine_status'], config)
        messages = [r['choices'][0]['message'] for r in admission['repeat_outputs']]
        C.require(len(messages) == 2 and messages[0] == messages[1] and
                  admission['repeat_outputs'][0].get('reasoning_content', '') ==
                  admission['repeat_outputs'][1].get('reasoning_content', '') and messages[0].get('content') and
                  not messages[0].get('tool_calls') and admission['repeat_outputs_match'] is True,
                  'preflight output mismatch')
        C.require(admission['repeat_request'] == R.payload(config,
            dict(wording='Synthetic pre-flight. Return exactly AB9-PROBE. Do not call tools.'), 'treatment') and
            not any(r.get('output_cap_reached') for r in admission['repeat_outputs']), 'preflight request/cap differs')
        preflight_start = C.load(Path(answers_path) / 'preflight-start.json')
        after(preflight_start['at'], registration['registered_at'])
        C.require(preflight_start['manifest_sha256'] == digest and
                  S.time_value(preflight_start['at']) < S.time_value(admission['at']), 'preflight chronology differs')
        for arm in S.ARMS:
            C.require(admission['tool_lists'][arm] == config['tools'][arm], 'preflight tool schemas differ')
        C.require({d['name'] for d in admission['control_graph_denials']} == set(S.ADDED) and all(
            any(e['code'] == 'permission' for e in d['response']['_meta']['mind']['errors'])
            for d in admission['control_graph_denials']), 'control graph denial proof differs')
        native = L.freeze_native(Path(manifest_path).resolve().parent, config)
        prepared_contexts = config['native_context_preparation']
        C.require({p['arm'] for p in prepared_contexts} == set(S.ARMS) and len(prepared_contexts) == 2,
                  'pre-freeze context proof missing')
        for proof in prepared_contexts:
            actual = native.context(R.capacity_request(config, proof['arm']), proof['context_limit'])
            C.require({k: v for k, v in proof.items() if k != 'arm'} == actual and
                      actual['input_tokens'] + 1032 <= actual['context_limit'], 'pre-freeze native context differs')
        for session in Path(answers_path).glob('sessions/*/start.json'):
            row = C.load(session)
            after(row['at'], registration['registered_at'])
            C.require(L.validate_status(row['engine_status'], config) == context_limit, 'session engine context drift')
    else:
        C.require(admission.get('relay_preserves_generation') is True, 'legacy generation proof missing')
    if not allow_synthetic:
        C.require(config.get('live_settings_conflict') is False, 'unresolved relay settings conflict')
        S.verify_inventory(Path(answers_path), admission['proof_inventory'])
    counter = counter or tokenizer(config)
    answers, reads = check_answers(questions, answers_path, config, digest, registration['registered_at'], counter, native=native)
    authority = C.load(Path(answers_path) / 'authority-deliveries.json')
    C.require(authority['manifest_sha256'] == digest and authority['deliveries'] == reads and
              authority['unaccounted_deliveries'] == 0, 'authority delivery audit differs or reads are missing')
    return manifest, digest, config, questions, answers, registration


def audit_inputs(manifest_path, expected, receipt_path, answers_path, scoring_path, *, counter=None, allow_synthetic=False):
    manifest, digest, config, questions, answers, registration = audit_answer_inputs(
        manifest_path, expected, receipt_path, answers_path, counter=counter, allow_synthetic=allow_synthetic)
    S.verify_seal(scoring_path, digest)
    labels = V.rows(S.role_file(manifest_path, manifest, 'labels'))
    grades = check_grading(scoring_path, config, Path(manifest_path).resolve().parent,
                           questions, labels, answers, digest, registration['registered_at'])
    if not allow_synthetic:
        for raw_path in Path(scoring_path).glob('reviews/*/*/*/raw.json'):
            raw = C.load(raw_path)
            lane = raw_path.parents[2].name
            lane_record = next(r for r in config['protocol']['reviewers']['answer_reviewers'] if r['lane'] == lane)
            invocation = raw['invocation']
            C.require(invocation['cli_version'] == lane_record['cli_version'], 'executed reviewer CLI differs from freeze')
            native = 'claude' if lane == 'fable-5.1' else 'codex'
            actual = list(invocation['argv'])
            expected_argv = C.argv(C.FABLE if native == 'claude' else C.ASTRA, native,
                                  V.local_file(Path(manifest_path).resolve().parent, lane_record['output_schema']['path']))
            if native == 'codex':
                actual[actual.index('--output-schema') + 1] = expected_argv[expected_argv.index('--output-schema') + 1]
            C.require(actual == expected_argv, 'reviewer command/settings/tool permissions differ from freeze')
            parsed, usage = C.decode_output(raw['raw_cli_stdout'], native)
            C.require(parsed == raw['review'] and C.token_usage(usage, native) == raw['usage']['total_tokens'],
                      'native reviewer JSON/usage not reproduced')
    return manifest, digest, questions, answers, grades


def check(manifest_path, expected, receipt_path, answers_path, scoring_path, result_path, *, counter=None, allow_synthetic=False):
    manifest, digest, questions, answers, grades = audit_inputs(
        manifest_path, expected, receipt_path, answers_path, scoring_path,
        counter=counter, allow_synthetic=allow_synthetic)
    reproduced = A.analyze(questions, answers, grades, digest,
                           maximum_losses=manifest['protocol']['maximum_lookup_losses'])
    C.require(C.load(result_path) == reproduced, 'analysis result not reproduced')
    S.load_freeze(manifest_path, expected)  # Revalidate after execution/audit.
    return reproduced


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ('manifest', 'receipt', 'answers', 'scoring', 'result'):
        parser.add_argument('--' + arg, type=Path, required=True)
    parser.add_argument('--expected-sha256', required=True)
    args = parser.parse_args()
    try:
        result = check(args.manifest, args.expected_sha256, args.receipt, args.answers, args.scoring, args.result)
        print('PASS: complete and reproduced; freeze approved by the coordinator on delegation (2026-10-31).')
        print('Decision: ' + result['decision'])
        return 0
    except (ValueError, OSError, KeyError, TypeError, ImportError):
        print('FAIL: missing, changed or invalid study records; no benefit claim. '
              'Required freeze approval: coordinator on delegation (2026-10-31).', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
