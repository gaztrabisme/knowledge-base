#!/usr/bin/env python3
"""Independent Astra label checks with explicit, bounded, read-only resume.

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
from scripts.fp.ab_check_recovery import inventory, recover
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
    claim_errors = []
    for finding in findings:
        label = items[finding['qid']]['label']
        claims = {c['claim_id'] for c in label['required_atomic_claims']}
        ids = [c['claim_id'] for c in finding['claim_checks']]
        if len(ids) != len(claims) or set(ids) != claims:
            claim_errors.append(
                f"checker atomic claim IDs mismatch for {finding['qid']}: expected={sorted(claims)}; "
                f"missing={sorted(claims - set(ids))}; unexpected={sorted(set(ids) - claims)}; "
                f"duplicates={sorted({cid for cid in ids if ids.count(cid) > 1})}. "
                + ('No required atomic claims: return claim_checks: []; retain the full scope/absence check.'
                   if not claims else 'Return exactly one check for every expected claim ID.'))
    C.require(not claim_errors, '\n'.join(claim_errors))
    for finding in findings:
        item = items[finding['qid']]
        q, label = item['question'], item['label']
        scope = scopes[q['scope_id']]
        sc = finding['scope_check']
        C.require(sc['scope_id'] == q['scope_id'] and len(sc['checked_passage_ids']) == len(scope['passage_ids'])
                  and set(sc['checked_passage_ids']) == set(scope['passage_ids']), 'checker omitted required originals')
        checks = finding['claim_checks']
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
        development=None, runner_options=None, resume_from=None):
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
    output = Path(output).resolve()
    C.require(not resume_from or (not output.is_relative_to(Path(resume_from).resolve()) and
              not Path(resume_from).resolve().is_relative_to(output)), 'resume output must be separate from previous run')
    C.require(output.is_dir() and not any(output.iterdir()), 'output must be a new empty folder')
    saved = inventory(Path(resume_from)) if resume_from else None
    resumed = recover(resume_from, bundle, slots, tasks, items) if resume_from else None
    if resumed:
        C.require(C.load(Path(resume_from) / 'batches.json') == batches, 'resume batches drift')
        # Verify first, snapshot second, then pin every copied byte. No source writes.
        shutil.copytree(resume_from, output / 'label_review/previous-run')
        C.require(inventory(output / 'label_review/previous-run') == saved, 'resume source changed during copy')
        C.write(output / 'resume.json', dict(source=str(Path(resume_from).resolve()),
                snapshot='label_review/previous-run', artifacts=saved))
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
    working = resumed['working'] if resumed else {i['question']['qid']: copy.deepcopy(i) for i in items}
    decisions = resumed['decisions'] if resumed else {}
    resolutions = resumed['resolutions'] if resumed else []
    rounds = resumed['rounds'] if resumed else {}
    findings = resumed['findings'] if resumed else {}
    origins = resumed['qid_sources'] if resumed else {
        qid: dict(item_run=str(output), decision_run=None, review=None) for qid in working}
    if resumed:
        materialization = resumed['materialization']
        for origin in origins.values():
            if origin['review']:
                origin['review']['path'] = 'label_review/previous-run/' + origin['review']['path']
    C.write(output / 'materialization.json', materialization)
    author_run = authoring / 'label_review/author/run.json'
    prior = (resumed['tokens_charged'] if resumed else C.load(author_run)['tokens_charged'] if author_run.exists()
             else C.load(authoring / 'preparation.json').get('budget', {}).get('prior_tokens_charged', 0))
    options = dict(runner_options or {}, prior_tokens_charged=prior)
    runner = C.Runner(output / 'label_review' / 'checker', **options) if execute else None
    astra_protocol = C.protocol(astra_command, C.ASTRA, 'codex')
    fable_protocol = C.protocol(fable_command, C.FABLE, 'claude')
    messages, commands = [], []
    pending = [[s for s in batch if decisions.get(s['qid'], {}).get('status') != 'accepted'
                and rounds.get(s['qid'], 0) < (2 if resumed else 1)] for batch in batches]
    initial_count = sum(bool([s for s in batch if s['qid'] not in findings]) for batch in pending)
    reconciliation_count = sum(len({rounds.get(s['qid'], 0) for s in batch}) for batch in pending)
    C.write(output / 'pending-batches.json', [dict(batch=index, qids=[s['qid'] for s in batch],
            initial_check_qids=[s['qid'] for s in batch if s['qid'] not in findings])
            for index, batch in enumerate(pending) if batch])

    def call(message, command, protocol, validate, batch_index):
        value = runner.call(message, command, protocol, message['role'], validate)
        if runner.report['state'] == 'prompt-size-stop':
            # This failure belongs to this batch only. Reservations, usage errors
            # and the cumulative token cap still stop the entire run.
            skipped = runner.report.pop('blocked_prompt')
            skipped.update(batch=batch_index, qids=[s['qid'] for s in message['packet']['slots']])
            runner.report.setdefault('skipped_prompts', []).append(skipped)
            runner.report['state'] = 'running'
            runner.save()
        return value

    def failure_reason(fallback):
        if runner.report.get('skipped_prompts') and runner.report['skipped_prompts'][-1]['packet_sha256'] == active_hash:
            return 'prompt exceeds max_prompt_bytes; batch remains unresolved'
        return fallback

    def apply_check(value, packet):
        checked = validate_check(value, packet, bundle, audit=materialization.setdefault('reviews', []))
        C.write(output / 'materialization.json', materialization)
        record = C.artifact(output / 'label_review/checker' / runner.report['calls'][-1]['directory'] / 'review.json', output)
        for finding in checked['findings']:
            qid = finding['qid']
            findings[qid] = finding
            decisions[qid] = dict(status='accepted' if finding['verdict'] == 'accept' else 'unresolved',
                                  round=rounds.get(qid, 0))
            if finding['verdict'] != 'accept' or rounds.get(qid, 0):
                decisions[qid]['reason'] = finding['reason']
            origins[qid].update(decision_run=str(output), review=copy.deepcopy(record))

    for index, batch in enumerate(pending):
        # Exhausted second-round disputes remain unresolved on every later resume.
        if not batch:
            continue
        # A verified prior dispute goes straight to Fable. Never send an accepted
        # sibling or repeat an initial check just to recover its existing finding.
        initial_slots = [s for s in batch if s['qid'] not in findings]
        if initial_slots or not complete:
            current = [working[s['qid']] for s in initial_slots if s['qid'] in working]
            packet = make_packet(initial_slots, bundle, tasks, items=current)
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
            active_hash = message['packet_sha256']
            checked = call(message, astra_command, astra_protocol, lambda v: validate_check(v, packet, bundle), index)
            if checked is None:
                for slot in initial_slots:
                    decisions[slot['qid']] = dict(status='unresolved',
                        reason=failure_reason('invalid initial check after repair or run stopped'))
                if runner.report['state'] != 'running':
                    break
            else:
                apply_check(checked, packet)
        # Partition prior rounds: each qid gets at most one rewrite in this run.
        # Ordinary runs allow round 1; explicit resumes also allow round 2.
        disputed = [s for s in batch if findings.get(s['qid'], {}).get('verdict') == 'revise']
        for previous_round in sorted({rounds.get(s['qid'], 0) for s in disputed}):
            dispute_slots = [s for s in disputed if rounds.get(s['qid'], 0) == previous_round]
            round_number = previous_round + 1
            reason = ('Further source-text rewrite/replacement after a disputed first reconciliation (PLAN section 2; AB7 amendment).'
                      if round_number == 2 else 'Source-text rewrite/replacement after independent Astra dispute (PLAN section 2).')
            reconciliation = make_packet(dispute_slots, bundle, tasks,
                items=[working[s['qid']] for s in dispute_slots], findings=[findings[s['qid']] for s in dispute_slots])
            message = C.prompt('reconcile', reconciliation)
            if not execute:
                messages.append(message)
                C.write(output / 'packets' / f'{index:02}-reconcile-{round_number}.json', message)
                commands.append(dict(role='reconcile', stdin=f'packets/{index:02}-reconcile-{round_number}.json',
                    argv=C.argv(fable_command, fable_protocol, output / 'protocol/schemas/reconcile.json')))
                continue
            active_hash = message['packet_sha256']
            before_calls = len(runner.report['calls'])
            corrected = call(message, fable_command, fable_protocol,
                             lambda v: validate_reconcile(v, dispute_slots, bundle, tasks), index)
            if len(runner.report['calls']) > before_calls:
                for slot in dispute_slots:
                    rounds[slot['qid']] = round_number
                C.write(output / 'label_review/reconciliation-rounds.json', rounds)
            if corrected is None:
                for slot in dispute_slots:
                    decisions[slot['qid']] = dict(status='unresolved', round=rounds.get(slot['qid'], 0),
                        reason=failure_reason('invalid Fable reconciliation after repair or run stopped'))
                if runner.report['state'] != 'running':
                    break
                continue
            resolutions.extend(dict(r, round=round_number, reconciliation_reason=reason) for r in corrected['resolutions'])
            corrected['items'] = C.materialize_items(corrected['items'], dispute_slots, bundle, tasks,
                                                     audit=materialization['records'])
            C.write(output / 'materialization.json', materialization)
            for item in corrected['items']:
                qid = item['question']['qid']
                working[qid] = item
                findings.pop(qid, None)
                origins[qid]['item_run'] = str(output)
            # Peer reasons, findings and transcripts never reach the fresh recheck.
            packet = make_packet(dispute_slots, bundle, tasks, items=corrected['items'])
            message = C.prompt('check', packet)
            active_hash = message['packet_sha256']
            rechecked = call(message, astra_command, astra_protocol, lambda v: validate_check(v, packet, bundle), index)
            if rechecked is not None:
                apply_check(rechecked, packet)
            else:
                for slot in dispute_slots:
                    decisions[slot['qid']] = dict(status='unresolved', round=round_number,
                        reason=failure_reason('invalid recheck after repair or run stopped'))
            C.write(output / 'label_review/resolutions.json', resolutions)
            if runner.report['state'] != 'running':
                break
        if execute and runner.report['state'] != 'running':
            break
    C.write(output / 'label_review/reconciliation-rounds.json', rounds)
    C.write(output / 'commands.json', commands)
    C.write(output / 'label_review' / 'resolutions.json', resolutions)
    all_items = [working[s['qid']] for s in slots] if complete else []
    # Closure is over ALL 96, including labels that will be kept out. Never infer
    # independence from accepted-only rows or from any answer scores.
    grouping = C.assign_groups(all_items, bundle, development) if all_items else dict(
        state='pending all 96 authored dependencies', natural_work_groups=len({w['source_group_id'] for w in bundle['works']}),
        assignment='all 14 works and neighboring sections held-out test; external calibration only')
    C.write(output / 'source-groups.json', grouping)
    for item in all_items:
        origins[item['question']['qid']]['item_sha256'] = C.sha(C.encoded(item))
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
                  unresolved=len(unresolved), issues=issues, planned_initial_check_calls=initial_count,
                  qid_sources=origins,
                  maximum_semantic_calls=dict(initial_astra=initial_count, fable_reconciliation=reconciliation_count,
                                              astra_rechecks=reconciliation_count),
                  maximum_calls_including_one_repair=2 * (initial_count + 2 * reconciliation_count),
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
                                     ('questions.jsonl', 'labels.jsonl', 'requirement-sets.json', 'source-groups.json', 'scope-ledger.json',
                                      'materialization.json', 'label_review/all-items.json', 'label_review/decisions.json',
                                      'label_review/resolutions.json', 'label_review/reconciliation-rounds.json',
                                      'review-summary.json', 'pending-batches.json', 'resume.json', 'label_review/checker/run.json')
                                     if (output / n).exists()])
    C.write(output / 'freeze-packet-draft.json', freeze)
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--authoring', required=True, type=Path)
    parser.add_argument('--output', required=True, type=Path)
    parser.add_argument('--resume-from', type=Path, help='verified prior label-check output; read-only, new --output required')
    parser.add_argument('--database', type=Path)
    parser.add_argument('--records', type=Path, default=C.ROOT / 'data/catalog-fp')
    parser.add_argument('--curation', type=Path, default=C.HOME / 'curation/source-curator.json')
    parser.add_argument('--development', type=Path, help='JSON with source_ids and source_group_ids already used for calibration')
    C.add_runner_args(parser)
    args = parser.parse_args()
    try:
        if args.resume_from:
            source, target = args.resume_from.resolve(), args.output.resolve()
            C.require(not target.is_relative_to(source) and not source.is_relative_to(target),
                      'resume output must be separate from previous run')
        # Reopen originals independently; never accept the author packet as source authority.
        with EvidenceReader(args.database, args.records) as reader:
            bundle = prepare_bundle(C.load(args.curation), reader)
        bundle['curation_sha256'] = C.sha(args.curation.read_bytes())
        C.require(bundle == C.load(args.authoring / 'originals.json'), 'author originals drift from preserved catalog')
        result = run(args.authoring, new_output(args.output), bundle, execute=args.execute,
                     astra_command=args.astra_command, fable_command=args.fable_command,
                     development=C.load(args.development) if args.development else None,
                     runner_options=C.runner_options(args), resume_from=args.resume_from)
        print(C.encoded(result), end='')
        return 0 if result['state'] in ('dry-run', 'checked-draft') else 1
    except (ValueError, OSError, KeyError) as exc:
        parser.exit(1, f'AB2 label review failed: {exc}\n')


if __name__ == '__main__':
    sys.exit(main())
