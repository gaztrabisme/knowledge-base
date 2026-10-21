#!/usr/bin/env python3
"""Independent Astra label checks, one Fable reconciliation, one Astra recheck.

Default --dry-run can consume an authoring dry run with no question/label rows:
it writes dependency templates and counts, never fabricated study records.
"""
import argparse
import copy
from pathlib import Path
import shutil
import sys

if __package__ in (None, ''):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from knowledge_base.evidence import EvidenceReader
from scripts.fp import ab_common as C
from scripts.fp.ab_questions import (estimate, make_packet, new_output, prepare_bundle,
                                     validate_tasks)


def validate_check(value, packet, bundle, *, audit=None):
    filled = {}
    raw_hash = C.sha(C.encoded(value))
    value, corrections = C.materialize_review(value, bundle, fill_evidence=True, filled_fields=filled)
    C.require(value['packet_sha256'] == C.sha(C.encoded(packet)), 'checker packet hash mismatch')
    items = {i['question']['qid']: i for i in packet['items']}
    scopes = {s['scope_id']: s for s in packet['scope_ledger']}
    findings = value['findings']
    C.require(len(findings) == len(items) and {f['qid'] for f in findings} == set(items), 'checker must check every label exactly once')
    for finding in findings:
        item = items[finding['qid']]
        q, label = item['question'], item['label']
        scope = scopes[q['scope_id']]
        sc = finding['scope_check']
        C.require(sc['scope_id'] == q['scope_id'] and len(sc['checked_passage_ids']) == len(scope['passage_ids'])
                  and set(sc['checked_passage_ids']) == set(scope['passage_ids']), 'checker omitted required originals')
        claims = {c['claim_id'] for c in label['required_atomic_claims']}
        checks = finding['claim_checks']
        C.require(len(checks) == len(claims) and {c['claim_id'] for c in checks} == claims, 'checker omitted atomic claims')
        refs = finding['evidence'] + [r for c in checks for r in c['evidence']]
        for ref in refs:
            C.check_evidence(ref, bundle, q['required_unit_ids'])
        if finding['verdict'] == 'accept':
            C.require(sc['complete'] and all(c['verdict'] == 'supported' for c in checks), 'accept contradicts claim/scope checks')
            claims_by_id = {c['claim_id']: c for c in label['required_atomic_claims']}
            for check in checks:
                C.require(bool(check['evidence']) and (any(r['quote'] for r in check['evidence']) or
                          C.absence_claim(label, claims_by_id[check['claim_id']])),
                          'supported checker claim needs a nonempty witness')
            if label['expected_state'] == 'no_support':
                C.require(set(r['passage_id'] for r in refs) == set(scope['passage_ids']), 'checker absence review omits a passage')
            if label['expected_state'] == 'answer':
                C.require(any(r['quote'] for r in refs), 'positive check requires exact source witness')
    if audit is not None:
        audit.append(dict(role='check', qids=sorted(items), review_sha256=C.sha(C.encoded(value)),
                          raw_review_sha256=raw_hash, filled_fields=filled, quote_corrections=corrections))
    return value


def validate_reconcile(value, slots, bundle, tasks):
    C.materialize_items(value['items'], slots, bundle, tasks)
    C.require(len(value['resolutions']) == len(slots) and
              {r['qid'] for r in value['resolutions']} == {s['qid'] for s in slots}, 'one resolution reason per disputed qid required')


def run(authoring, output, bundle, *, execute=False, astra_command=C.ASTRA, fable_command=C.FABLE,
        development=None, runner_options=None):
    authoring = Path(authoring)
    slots = C.load(authoring / 'slots.json')
    batches = C.load(authoring / 'batches.json')
    questions, labels = C.V.rows(authoring / 'questions.jsonl'), C.V.rows(authoring / 'labels.jsonl')
    C.require(len({q['qid'] for q in questions}) == len(questions) and
              len({label['qid'] for label in labels}) == len(labels), 'duplicate input qid')
    labels_by_id = {label['qid']: label for label in labels}
    C.require({q['qid'] for q in questions} == set(labels_by_id), 'unpaired input question/label')
    items = [dict(question=q, label=labels_by_id[q['qid']]) for q in questions]
    complete = len(items) == 96
    tasks_list = C.load(authoring / 'requirement-sets.json')
    tasks = {t['requirement_set_id']: t for t in tasks_list}
    C.require(len(tasks) == len(tasks_list), 'duplicate requirement-set ID')
    for path in C.ASSETS.rglob('*'):
        if path.is_file() and path.parent.name in ('prompts', 'schemas'):
            C.require(path.read_bytes() == (authoring / 'protocol' / path.relative_to(C.ASSETS)).read_bytes(),
                      'prompt/schema changed since author preparation; start a new run')
    if items:
        C.require(not execute or complete, 'all 96 authored pairs required before review/closure')
        assigned = [s for s in slots if s['qid'] in labels_by_id]
        C.validate_items(items, assigned, bundle, tasks)
        if tasks_list or complete:
            C.check_schema(dict(requirement_sets=tasks_list), 'tasks')
            validate_tasks(dict(requirement_sets=tasks_list), [s for s in slots if s['class'] == 'gap_review'
                           and (complete or s['requirement_set_id'] in tasks)], bundle)
    C.require(not execute or complete, 'cannot execute checker templates; author all 96 items first')
    shutil.copytree(authoring / 'protocol', output / 'protocol')
    # Retain author outputs/repairs/reasons, but NEVER put them in an Astra prompt.
    shutil.copytree(authoring / 'label_review', output / 'label_review' / 'authoring')
    shutil.copy2(authoring / 'materialization.json', output / 'label_review/authoring/materialization.json')
    shutil.copy2(authoring / 'freeze-packet-draft.json', output / 'freeze-packet-draft.json')
    shutil.copy2(authoring / 'materialization.json', output / 'materialization.json')
    materialization = C.load(output / 'materialization.json')
    for name in ('originals.json', 'scope-ledger.json', 'requirement-sets.json', 'slots.json', 'batches.json'):
        shutil.copy2(authoring / name, output / name)
    C.write(output / 'label_review' / 'original-items.json', items)
    working = {i['question']['qid']: copy.deepcopy(i) for i in items}
    decisions, messages, resolutions = {}, [], []
    author_run = authoring / 'label_review/author/run.json'
    prior = C.load(author_run)['tokens_charged'] if author_run.exists() else C.load(authoring / 'preparation.json').get('budget', {}).get('prior_tokens_charged', 0)
    options = dict(runner_options or {}, prior_tokens_charged=prior)
    runner = C.Runner(output / 'label_review' / 'checker', **options) if execute else None
    astra_protocol = C.protocol(astra_command, C.ASTRA, 'codex')
    fable_protocol = C.protocol(fable_command, C.FABLE, 'claude')
    commands = []
    for index, batch in enumerate(batches):
        current = [working[s['qid']] for s in batch if s['qid'] in working]
        packet = make_packet(batch, bundle, tasks, items=current)
        if not complete:
            packet['requires_authored_items'] = [s['qid'] for s in batch if s['qid'] not in working]
            packet['requires_requirement_sets'] = sorted({s['requirement_set_id'] for s in batch
                                                         if s['requirement_set_id'] and s['requirement_set_id'] not in tasks})
            packet['template_only'] = True
        message = C.prompt('check', packet)
        messages.append(message)
        C.write(output / 'packets' / f'{index:02}-check.json', message)
        commands.append(dict(role='check', stdin=f'packets/{index:02}-check.json',
                             argv=C.argv(astra_command, astra_protocol, output / 'protocol/schemas/check.json')))
        if not execute:
            continue
        checked = runner.call(message, astra_command, astra_protocol, 'check', lambda v: validate_check(v, packet, bundle))
        if checked is None:
            for slot in batch:
                decisions[slot['qid']] = dict(status='unresolved', reason='invalid initial check after repair or run stopped')
            if runner.report['state'] != 'running':
                break
            continue  # Invalid output is terminal for this batch, not a semantic dispute.
        checked = validate_check(checked, packet, bundle, audit=materialization.setdefault('reviews', []))
        C.write(output / 'materialization.json', materialization)
        disputed = []
        for finding in checked['findings']:
            if finding['verdict'] == 'accept':
                decisions[finding['qid']] = dict(status='accepted', round=0)
            else:
                disputed.append(finding)
        if not disputed:
            continue
        qids = {f['qid'] for f in disputed}
        dispute_slots = [s for s in batch if s['qid'] in qids]
        initial = [working[s['qid']] for s in dispute_slots]
        reconciliation = make_packet(dispute_slots, bundle, tasks, items=initial, findings=disputed)
        corrected = runner.call(C.prompt('reconcile', reconciliation), fable_command, fable_protocol, 'reconcile',
                                lambda v: validate_reconcile(v, dispute_slots, bundle, tasks))
        if corrected is None:
            for qid in qids:
                decisions[qid] = dict(status='unresolved', reason='invalid Fable reconciliation after repair or run stopped')
            if runner.report['state'] != 'running':
                break
            continue
        resolutions.extend(corrected['resolutions'])
        corrected['items'] = C.materialize_items(corrected['items'], dispute_slots, bundle, tasks,
                                                 audit=materialization['records'])
        C.write(output / 'materialization.json', materialization)
        working.update({i['question']['qid']: i for i in corrected['items']})
        # No original findings, peer reasons, or transcript reaches the fresh Astra recheck.
        recheck_packet = make_packet(dispute_slots, bundle, tasks, items=corrected['items'])
        rechecked = runner.call(C.prompt('check', recheck_packet), astra_command, astra_protocol, 'check',
                                lambda v: validate_check(v, recheck_packet, bundle))
        if rechecked is not None:
            rechecked = validate_check(rechecked, recheck_packet, bundle, audit=materialization.setdefault('reviews', []))
            C.write(output / 'materialization.json', materialization)
        for qid in qids:
            finding = next((f for f in rechecked['findings'] if f['qid'] == qid), None) if rechecked else None
            decisions[qid] = dict(status='accepted' if finding and finding['verdict'] == 'accept' else 'unresolved',
                                  round=1, reason=finding['reason'] if finding else 'invalid recheck after repair or run stopped')
        C.write(output / 'label_review' / 'resolutions.json', resolutions)
        if runner.report['state'] != 'running':
            break
    C.write(output / 'commands.json', commands)
    C.write(output / 'label_review' / 'resolutions.json', resolutions)
    all_items = [working[s['qid']] for s in slots] if complete else []
    # Closure is over ALL 96, including labels that will be kept out. Never infer
    # independence from accepted-only rows or from any answer scores.
    grouping = C.assign_groups(all_items, bundle, development) if all_items else dict(
        state='pending all 96 authored dependencies', natural_work_groups=len({w['source_group_id'] for w in bundle['works']}),
        assignment='all 14 works and neighboring sections held-out test; external calibration only')
    C.write(output / 'source-groups.json', grouping)
    accepted = [i for i in all_items if decisions.get(i['question']['qid'], {}).get('status') == 'accepted']
    unresolved = [dict(qid=s['qid'], **decisions.get(s['qid'], dict(status='unresolved', reason='not checked before run stopped')))
                  for s in slots if decisions.get(s['qid'], {}).get('status') != 'accepted']
    C.write(output / 'label_review' / 'all-items.json', all_items)
    C.write(output / 'label_review' / 'decisions.json', decisions)
    C.write(output / 'unresolved.json', unresolved)
    C.jsonl(output / 'questions.jsonl', [i['question'] for i in accepted])
    C.jsonl(output / 'labels.jsonl', [i['label'] for i in accepted])
    issues = list(grouping.get('issues', []))
    if execute and len(accepted) != 96:
        issues.append(f'{96 - len(accepted)} unresolved labels excluded; cannot freeze reduced study')
    if execute and not issues:
        # Uses the real manifest validator on the actual checked fake/real records.
        C.V.check_questions([i['question'] for i in accepted], [i['label'] for i in accepted],
                            dict(question_counts={k: 24 for k in C.CLASSES}, minimum_source_groups=8,
                                 source_diversity=dict(book=14, course=0, paper=0, repository=0)))
    report = dict(state='dry-run' if not execute else 'checked-draft' if not issues else 'blocked',
                  model_calls=len(runner.report['calls']) if runner else 0, accepted=len(accepted), authored_input_items=len(items),
                  unresolved=len(unresolved), issues=issues, planned_initial_check_calls=len(batches),
                  maximum_semantic_calls=dict(initial_astra=len(batches), fable_reconciliation=len(batches), astra_rechecks=len(batches)),
                  maximum_calls_including_one_repair=6 * len(batches),
                  budget=dict(cap=options.get('max_tokens', 4_000_000), prior_tokens_charged=prior,
                              remaining_before_run=max(0, options.get('max_tokens', 4_000_000) - prior)),
                  estimates=estimate(messages, C.load(authoring / 'preparation.json').get('measurements')),
                  dry_template_caveat='Missing question/label/task outputs remain dependency markers; no fake records or partial dependency closure. Prior charges exclude still-pending author calls.' if not complete else None)
    if runner:
        if runner.report['state'] == 'running':
            runner.report['state'] = 'complete'
        runner.save()
    C.write(output / 'review-summary.json', report)
    freeze = C.load(output / 'freeze-packet-draft.json')
    for artifact in freeze.get('authoring_artifacts', []):
        if artifact['path'] == 'materialization.json':
            artifact['path'] = 'label_review/authoring/materialization.json'
    freeze.update(label_status=report, grouping=grouping,
                  checked_artifacts=[C.artifact(output / n, output) for n in
                                     ('questions.jsonl', 'labels.jsonl', 'requirement-sets.json', 'source-groups.json', 'scope-ledger.json', 'materialization.json')])
    C.write(output / 'freeze-packet-draft.json', freeze)
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--authoring', required=True, type=Path)
    parser.add_argument('--output', required=True, type=Path)
    parser.add_argument('--database', type=Path)
    parser.add_argument('--records', type=Path, default=C.ROOT / 'data/catalog-fp')
    parser.add_argument('--curation', type=Path, default=C.HOME / 'curation/source-curator.json')
    parser.add_argument('--development', type=Path, help='JSON with source_ids and source_group_ids already used for calibration')
    C.add_runner_args(parser)
    args = parser.parse_args()
    try:
        # Reopen originals independently; never accept the author packet as source authority.
        with EvidenceReader(args.database, args.records) as reader:
            bundle = prepare_bundle(C.load(args.curation), reader)
        bundle['curation_sha256'] = C.sha(args.curation.read_bytes())
        C.require(bundle == C.load(args.authoring / 'originals.json'), 'author originals drift from preserved catalog')
        result = run(args.authoring, new_output(args.output), bundle, execute=args.execute,
                     astra_command=args.astra_command, fable_command=args.fable_command,
                     development=C.load(args.development) if args.development else None,
                     runner_options=C.runner_options(args))
        print(C.encoded(result), end='')
        return 0 if result['state'] in ('dry-run', 'checked-draft') else 1
    except (ValueError, OSError, KeyError) as exc:
        parser.exit(1, f'AB2 label review failed: {exc}\n')


if __name__ == '__main__':
    sys.exit(main())
