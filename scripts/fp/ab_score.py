#!/usr/bin/env python3
"""Prepare isolated blind packets and lock two independent review lanes.

Live transport is an operator-supplied, frozen sandbox wrapper around the
prescribed cloud CLI. It receives only stdin packet JSON and a token ceiling;
it must not mount the study or mapping. No shell command string is evaluated.
"""
import argparse
import copy
import math
import os
from pathlib import Path
import random
import secrets
import signal
import subprocess
import sys

if __package__ in (None, ''):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from scripts.fp import ab_study as S
from scripts.fp.ab_study import C, V


def deidentify(value):
    if isinstance(value, dict):
        # Strip packet-level identity/transport fields only. Nested model names,
        # conditions and locators may be substantive reference evidence.
        return {k: copy.deepcopy(v) for k, v in value.items()
                if k not in {'qid', 'source_group_id', 'arm', 'model', 'model_id', 'tool_calls',
                             'transport', 'session_id', 'budget_id', 'trace', 'origin'}}
    if isinstance(value, list):
        return copy.deepcopy(value)
    return copy.deepcopy(value)


def packet(question, label, answer, evidence, blind_id):
    return dict(blind_id=blind_id, question=deidentify(question), reference=deidentify(label),
                answer=answer['answer'], evidence=deidentify(evidence))


def reference_evidence(question, originals, scopes, tasks):
    selected = [scope for scope in scopes if scope['scope_id'] == question['scope_id']]
    C.require(len(selected) == 1, 'question scope not found in frozen ledger')
    units = set(selected[0]['required_unit_ids'])
    C.require(units == set(question['required_unit_ids']), 'question/ledger required units differ')
    return dict(originals=[p for p in originals['originals'] if p['unit_id'] in units],
                scope_ledger=selected,
                requirement_sets=[t for t in tasks if t['requirement_set_id'] == question.get('requirement_set_id')])


def prepare(questions, labels, answers, evidence, digest, output):
    output = Path(output)
    path = output / 'private-mapping.json'
    expected = {S.key(q['qid'], arm) for q in questions for arm in S.ARMS}
    C.require(set(answers) == expected and len(answers) == 192, 'all 192 terminal answers required before blinding')
    if path.exists():
        existing = C.load(path)
        C.require(existing['manifest_sha256'] == digest, 'mapping resume manifest mismatch')
        return existing
    # Independent random identifiers and presentation orders. Mapping never goes to transport.
    mapping = dict(manifest_sha256=digest, lanes={})
    qmap = {q['qid']: q for q in questions}
    lmap = {r['qid']: r for r in labels}
    for lane in S.LANES:
        entries = []
        for record_id in sorted(answers):
            answer = answers[record_id]
            blind_id = secrets.token_hex(16)
            qid = answer['qid']
            entries.append(dict(record_id=record_id, blind_id=blind_id,
                                packet=packet(qmap[qid], lmap[qid], answer, evidence[qid], blind_id)))
        random.Random(secrets.randbits(256)).shuffle(entries)
        mapping['lanes'][lane] = entries
    S.write_once(path, mapping)
    path.chmod(0o600)
    return mapping


def peer_notes(grade):
    # Strip the peer's ID, category, credit and guess. Only initial claim notes travel.
    return dict(claims=grade['claims'], scope_qualifications=grade['scope_qualifications'])


def message(entry, prompt, schema, initial=None, peer=None):
    value = dict(instructions=prompt, packet=entry['packet'], output_schema=schema)
    if initial is not None:
        value.update(initial=initial, initial_sha256=C.sha(C.encoded(initial)),
                     peer_notes=peer, peer_notes_sha256=C.sha(C.encoded(peer)))
    return value


def validate(value, entry, round_, schema, prompt):
    S.validate_grade(value, entry['blind_id'], round_, schema)
    required = {r['claim_id'] for r in entry['packet']['reference'].get('required_atomic_claims', [])}
    actual = [r['claim_id'] for r in value['claims']]
    C.require(len(actual) == len(set(actual)) and required <= set(actual), 'review omitted/duplicated required claims')
    if value['category'] == 'supported':
        C.require(all(c['verdict'] == 'supported' and c['evidence_locators'] for c in value['claims']),
                  'supported category contradicts claim findings')
    if not entry['packet']['answer'].strip():
        C.require(value['category'] == 'abstained', 'missing answer must be abstained')
    for field in ('initial_sha256', 'peer_notes_sha256'):
        C.require(value[field] == (prompt[field] if round_ else ''), 'reconciliation binding mismatch')


def one_review(directory, entry, round_, prompt, lane, schema, transport, budget, ceiling, digest):
    directory = Path(directory)
    review = directory / 'review.json'
    if review.exists():
        value = C.load(review)
        validate(value, entry, round_, schema, prompt)
        C.require(C.load(directory / 'prompt.json') == prompt, 'locked review prompt changed')
        return value
    if (directory / 'start.json').exists():
        raise ValueError('incomplete review reservation; no repeat or automatic repair permitted')
    C.require(budget['charged'] + ceiling <= budget['max_tokens'], 'scoring max-tokens cap reached before call')
    S.write_once(directory / 'prompt.json', prompt)
    S.write_once(directory / 'start.json', dict(at=S.now(), manifest_sha256=digest, reservation=ceiling,
                                             lane=lane, round=round_))
    budget['charged'] += ceiling  # Crash leaves reservation charged; never repeat.
    response = transport(lane, copy.deepcopy(prompt), ceiling)
    S.write_once(directory / 'raw.json', response)
    usage = response.get('usage', {})
    total = usage.get('total_tokens')
    C.require(type(total) is int and 0 <= total <= ceiling, 'review usage missing or token ceiling violated')
    isolation = response.get('isolation', {})
    C.require(isolation.get('fresh_session') is True and isolation.get('packet_only') is True and
              isolation.get('tools') == [] and isolation.get('model_id') == V.REVIEWER_MODELS[lane][0] and
              isinstance(isolation.get('session_id'), str) and isolation['session_id'], 'review lane isolation proof missing')
    value = response['review']
    try:
        validate(value, entry, round_, schema, prompt)
    except (ValueError, KeyError, TypeError):
        S.write_once(directory / 'validation.json', dict(valid=False, at=S.now()))
        raise
    S.write_once(directory / 'validation.json', dict(valid=True, at=S.now(), tokens=total,
                                                  session_id=isolation['session_id']))
    S.write_once(review, value)
    budget['charged'] -= ceiling - total
    return value


def charged_tokens(output):
    total = 0
    for start in Path(output).glob('reviews/*/*/*/start.json'):
        validation = start.with_name('validation.json')
        total += C.load(validation)['tokens'] if validation.exists() and C.load(validation).get('valid') else C.load(start)['reservation']
    return total


def estimate(mapping, prompts, schema, output_reserve=2048):
    inputs = sum(len(C.encoded(message(entry, prompts[0], schema)).encode()) for entries in mapping['lanes'].values() for entry in entries)
    initial = math.ceil(inputs / 3.5) + 384 * output_reserve
    # Worst case: all answers disputed, two more fresh reviews carrying own grade and peer notes.
    return dict(method='UTF-8 input bytes / 3.5, plus 2048 output tokens per review; reconciliation worst case',
                initial_tokens=initial, worst_case_tokens=2 * initial + 384 * 2 * output_reserve,
                initial_calls=384, maximum_reconciliation_calls=384)


def run(mapping, output, prompts, schema, transport, *, max_tokens, call_ceiling):
    output = Path(output)
    digest = mapping['manifest_sha256']
    with S.locked(output):
        S.write_once(output / 'token-cap.json', dict(max_tokens=max_tokens, call_ceiling=call_ceiling))
        budget = dict(max_tokens=max_tokens, charged=charged_tokens(output))
        print(C.encoded(estimate(mapping, prompts, schema)), flush=True)
        grades = {}
        for lane in S.LANES:
            for entry in mapping['lanes'][lane]:
                msg = message(entry, prompts[0], schema)
                value = one_review(output / 'reviews' / lane / entry['blind_id'] / '0', entry, 0, msg,
                                   lane, schema, transport, budget, call_ceiling, digest)
                grades[lane, entry['record_id']] = value
        initial_lock = dict(manifest_sha256=digest,
            hashes={lane + ':' + rid: C.sha(C.encoded(g)) for (lane, rid), g in grades.items()})
        lock_path = output / 'initial-lock.json'
        if lock_path.exists():
            existing = C.load(lock_path)
            C.require(all(existing[k] == v for k, v in initial_lock.items()), 'initial grades changed after lock')
        else:
            S.write_once(lock_path, dict(at=S.now(), **initial_lock))
        disputed = sorted(rid for lane, rid in grades if lane == S.LANES[0] and
                          (grades[lane, rid]['category'], grades[lane, rid]['credit']) !=
                          (grades[S.LANES[1], rid]['category'], grades[S.LANES[1], rid]['credit']))
        S.write_once(output / 'disputed.json', disputed)
        # Both lanes always receive the other's INITIAL notes, never a revised grade.
        for lane in S.LANES:
            peer_lane = S.LANES[1 - S.LANES.index(lane)]
            for entry in mapping['lanes'][lane]:
                if entry['record_id'] in disputed:
                    initial = grades[lane, entry['record_id']]
                    peer = peer_notes(grades[peer_lane, entry['record_id']])
                    msg = message(entry, prompts[0] + '\n' + prompts[1], schema, initial, peer)
                    one_review(output / 'reviews' / lane / entry['blind_id'] / '1', entry, 1, msg,
                               lane, schema, transport, budget, call_ceiling, digest)
        S.seal(output, digest)


class IsolatedCLI:
    """Wrapper command and isolation policy must be frozen and independently accepted.

    Wrapper stdout is {review, usage, isolation}; stderr is never echoed. The
    wrapper launches the prescribed fresh CLI with tools disabled in a sandbox
    that cannot access the freeze, output tree, mapping or the other lane.
    """
    def __init__(self, config):
        self.config = config

    def __call__(self, lane, prompt, ceiling):
        spec = self.config['reviewer_transports'][lane]
        frozen_lane = next(record for record in self.config['protocol']['reviewers']['answer_reviewers'] if record['lane'] == lane)
        C.require(spec['isolation_accepted'] is True and spec['model_id'] == V.REVIEWER_MODELS[lane][0],
                  'reviewer wrapper lacks frozen isolation acceptance')
        C.require(spec['cli_version'] == frozen_lane['cli_version'], 'reviewer transport version differs from frozen lane')
        process = subprocess.Popen(spec['argv'], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                   stderr=subprocess.DEVNULL, text=True, start_new_session=True)
        try:
            raw, _ = process.communicate(C.encoded(dict(prompt=prompt, max_total_tokens=ceiling)),
                                         timeout=spec['timeout_seconds'])
        except subprocess.TimeoutExpired:
            try:
                os.killpg(process.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
            raw, _ = process.communicate()
            return dict(review=None, usage={}, raw_transport_stdout=raw, transport_error='TimeoutExpired')
        if process.returncode:
            return dict(review=None, usage={}, raw_transport_stdout=raw, transport_error='nonzero_exit')
        try:
            return V.decode(raw)
        except ValueError:
            return dict(review=None, usage={}, raw_transport_stdout=raw, transport_error='invalid_json')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--manifest', type=Path, required=True)
    parser.add_argument('--expected-sha256', required=True)
    parser.add_argument('--answers', type=Path, required=True)
    parser.add_argument('--receipt', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--max-tokens', type=int, required=True)
    parser.add_argument('--call-ceiling', type=int, default=32000)
    parser.add_argument('--execute', action='store_true')
    args = parser.parse_args()
    try:
        manifest, digest, config, questions = S.load_freeze(args.manifest, args.expected_sha256)
        S.receipt(args.receipt, digest, manifest)
        S.verify_seal(args.answers, digest)
        answers = {p.parent.name: C.load(p) for p in args.answers.glob('records/*/terminal.json')}
        labels = V.rows(S.role_file(args.manifest, manifest, 'labels'))
        # Evidence is preserved original text and scope ledger; never author/review transcripts.
        originals = C.load(args.manifest.parent / 'checked/originals.json')
        scopes = C.load(args.manifest.parent / 'checked/scope-ledger.json')
        tasks = C.load(args.manifest.parent / 'checked/requirement-sets.json')
        evidence = {q['qid']: reference_evidence(q, originals, scopes, tasks) for q in questions}
        mapping = prepare(questions, labels, answers, evidence, digest, args.output)
        assets = config['scoring_assets']
        prompts = [V.local_file(args.manifest.parent.resolve(), a['path']).read_text() for a in assets[:2]]
        schema = C.load(V.local_file(args.manifest.parent.resolve(), assets[2]['path']))
        if args.execute:
            from scripts.fp.ab_check import audit_answer_inputs
            audit_answer_inputs(args.manifest, args.expected_sha256, args.receipt, args.answers)
            run(mapping, args.output, prompts, schema, IsolatedCLI(config),
                max_tokens=args.max_tokens, call_ceiling=args.call_ceiling)
        else:
            print(C.encoded(estimate(mapping, prompts, schema)))
    except (ValueError, OSError, KeyError, TypeError, subprocess.SubprocessError):
        parser.exit(1, 'AB8 scoring stopped: incomplete/invalid records, isolation or token cap (no contents echoed).\n')


if __name__ == '__main__':
    main()
