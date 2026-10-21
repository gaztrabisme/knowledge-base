"""Offline replay of saved author calls. The source run is always read-only."""
import math
from pathlib import Path

from scripts.fp import ab_common as C


def recover(source, bundle, slots):
    # Import here: author preparation also uses this replay function.
    from scripts.fp.ab_questions import make_packet, validate_tasks

    source = Path(source).resolve()
    C.require(C.load(source / 'originals.json') == bundle, 'resume originals differ from preserved catalog')
    C.require(C.load(source / 'slots.json') == slots, 'resume slots differ')
    run = C.load(source / 'label_review/author/run.json')
    spent = run['tokens_charged']
    C.require(type(spent) is int and spent >= 0 and
              spent == run.get('prior_tokens_charged', 0) + sum(c['tokens_charged'] for c in run['calls']),
              'resume token ledger inconsistent')
    by_id = {s['qid']: s for s in slots}
    tasks, items, calls, samples, materialization = {}, {}, [], [], []
    selected, item_records = {}, {}
    review_materialization = []
    inherited_measurements = []
    # Inherited records were copied into the new run after replay. Own outputs are
    # always replayed from stdout, never trusted just because progress says valid.
    inherited = source / 'resume-items.json'
    if inherited.exists():
        inherited_report = source / 'resume.json'
        if inherited_report.exists():
            inherited_measurements = C.load(inherited_report).get('measurements', [])
        value = C.load(inherited)
        for task in value['tasks']:
            batch = [s for s in slots if s['requirement_set_id'] == task['requirement_set_id']]
            C.check_schema(dict(requirement_sets=[task]), 'tasks')
            validate_tasks(dict(requirement_sets=[task]), batch, bundle)
            tasks[task['requirement_set_id']] = task
        if value['items']:
            batch = [by_id[i['question']['qid']] for i in value['items']]
            C.validate_items(value['items'], batch, bundle, tasks)
            items.update({i['question']['qid']: i for i in value['items']})
            selected.update({qid: None for qid in items})
            sidecar = source / 'materialization.json'
            if sidecar.exists():
                for record in C.load(sidecar)['records']:
                    if record['qid'] in items:
                        C.require(record['item_sha256'] == C.sha(C.encoded(items[record['qid']])),
                                  'inherited materialization hash drift')
                        materialization.append(record)
                        item_records[record['qid']] = record
        sidecar = source / 'materialization.json'
        if sidecar.exists():
            review_materialization.extend(C.load(sidecar).get('reviews', []))
    for call in run['calls']:
        ordinal = call['ordinal']
        base = source / 'label_review/author/calls' / f'{ordinal:04}'
        audit = dict(ordinal=ordinal, role=call['role'], repair_of=call.get('repair_of'),
                     original_status=call['status'], tokens_charged=call['tokens_charged'],
                     schema_valid=False, valid=False, reused=False)
        calls.append(audit)
        try:
            message = C.load(base / 'prompt.json')
            packet = message['packet']
            batch = packet['slots']
            audit['qids'] = [s['qid'] for s in batch]
            C.require(batch and all(by_id[s['qid']] == s for s in batch), 'resume slot changed')
            C.require(message['packet_sha256'] == C.sha(C.encoded(packet)) == call['packet_sha256'],
                      'resume packet hash drift')
            bound = make_packet(batch, bundle)
            C.require(all(packet[k] == bound[k] for k in bound), 'resume source packet drift')
            contract = call['role']
            saved_schema = C.load(base / 'schema.json')
            legacy = contract == 'author' and saved_schema == C.legacy_author_schema()
            C.require(contract in ('tasks', 'author') and (saved_schema == C.schema(contract) or legacy),
                      'resume schema changed')
            audit['contract'] = 'pre-AB4' if legacy else 'current'
            raw = (base / 'stdout.txt').read_bytes()
            if 'stdout_sha256' in call:
                C.require(C.sha(raw) == call['stdout_sha256'], 'resume stdout hash drift')
            value, usage = C.decode_output(raw.decode('utf-8'), call['protocol'])
            tokens = C.token_usage(usage, call['protocol'])
            C.require(tokens <= call['tokens_charged'], 'resume usage exceeds charged ledger')
            C.V.check(value, saved_schema, saved_schema, contract)
            audit['schema_valid'] = True
            if contract == 'author':
                samples.append(dict(ordinal=ordinal, role='author', questions=len(batch),
                                    input_tokens=tokens - usage['output_tokens'], output_tokens=usage['output_tokens']))
                qids = [i['question']['qid'] for i in value['items']]
                C.require(len(qids) == len(batch) and set(qids) == {s['qid'] for s in batch},
                          'missing/duplicate/unexpected resume qid')
                audit.update(valid_qids=[], invalid_items=[], materialization=[])
                # Validate siblings separately: one fabricated quote must not cost
                # another question. All batch identity/schema gates still apply.
                for item in value['items']:
                    qid, filled = item['question']['qid'], []
                    try:
                        if legacy:
                            C.validate_items([item], [by_id[qid]], bundle, tasks)
                            validated = item
                        else:
                            validated, = C.materialize_items([item], [by_id[qid]], bundle, tasks, audit=filled)
                    except (ValueError, KeyError, TypeError, IndexError) as exc:
                        audit['invalid_items'].append(dict(qid=qid, validation_error=str(exc)))
                        continue
                    audit['valid_qids'].append(qid)
                    audit['materialization'].extend(filled)
                    # Previously accepted versions outrank a newly repaired span
                    # from an invalid call. Never trust status without revalidation.
                    previous = selected.get(qid)
                    replace = (qid not in items or (previous is not None and
                               previous['original_status'] == 'invalid-output' and
                               call['status'] in ('returned', 'reservation-exceeded')))
                    if replace:
                        items[qid], selected[qid] = validated, audit
                        if filled:
                            item_records[qid] = filled[0]
                if audit['invalid_items']:
                    audit['validation_error'] = '; '.join(e['validation_error'] for e in audit['invalid_items'])
                    continue
            else:
                task_records = []
                value = validate_tasks(value, batch, bundle, audit=task_records)
                samples.append(dict(ordinal=ordinal, role='tasks', questions=len(batch),
                                    requirement_sets=len(value['requirement_sets']),
                                    input_tokens=tokens - usage['output_tokens'], output_tokens=usage['output_tokens']))
                audit['materialization'] = task_records
                review_materialization.extend(task_records)
                for task in value['requirement_sets']:
                    key = task['requirement_set_id']
                    C.require(key not in tasks or tasks[key] == task, 'conflicting resumed task')
                    tasks[key] = task
                audit['reused'] = True
            audit['valid'] = True
        except (ValueError, OSError, KeyError, TypeError, IndexError) as exc:
            audit['validation_error'] = str(exc)
    for call in calls:
        if call['role'] == 'author':
            call['reused_qids'] = [s['qid'] for s in slots if selected.get(s['qid']) is call]
            call['reused'] = bool(call['reused_qids'])
    materialization = [item_records[s['qid']] for s in slots if s['qid'] in item_records]
    # A run may stop after only a task, or before any call. Keep the previous
    # role's measured rate instead of losing it at the next resume boundary.
    for role in ('author', 'tasks'):
        if not any(s.get('role', 'author') == role for s in samples):
            samples.extend(s for s in inherited_measurements if s.get('role', 'author') == role)
    report = dict(source=str(source), source_run_sha256=C.sha((source / 'label_review/author/run.json').read_bytes()),
                  prior_tokens_charged=spent, calls=calls, measurements=samples,
                  reused_items=len(items), reused_tasks=len(tasks), materialization=materialization,
                  review_materialization=review_materialization)
    return tasks, [items[s['qid']] for s in slots if s['qid'] in items], report


def measured_estimate(messages, samples):
    """Role-specific observed rates; no discount for cache or thinking."""
    C.require(bool(samples), 'usage measurements required')
    astra = C.load(C.ASSETS / 'astra-usage-observations.json')
    roles = {}
    for message in messages:
        name = message['role']
        measured_role = 'author' if name == 'reconcile' else name
        selected = astra['samples'] if name == 'check' else [s for s in samples if s.get('role', 'author') == measured_role]
        proxy = not selected
        if proxy:
            selected = [s for s in samples if s.get('role', 'author') == 'author']
        unit = 'calls' if name == 'check' else 'requirement_sets' if name == 'tasks' and not proxy else 'questions'
        def deliveries(sample):
            return 1 if unit == 'calls' else sample[unit]
        units = sum(deliveries(s) for s in selected)
        mean = sum(s['input_tokens'] + s['output_tokens'] for s in selected) / units
        high = max((s['input_tokens'] + s['output_tokens']) / deliveries(s) for s in selected)
        role = roles.setdefault(name, dict(calls=0, slot_deliveries=0, estimated_tokens=0,
                                          high_output_estimated_tokens=0, measurement_unit=unit,
                                          mean_tokens_per_unit=mean, max_tokens_per_unit=high,
                                          proxy=proxy or name == 'check', measurements=selected))
        slots = message['packet']['slots']
        count = (1 if unit == 'calls' else len({s['requirement_set_id'] for s in slots})
                 if unit == 'requirement_sets' else len(slots))
        role['calls'] += 1
        role['slot_deliveries'] += len(slots)
        role['estimated_tokens'] += math.ceil(count * mean)
        role['high_output_estimated_tokens'] += math.ceil(count * high)
    return dict(method='Mean/max observed TOTAL tokens per authored question and per task requirement set, '
                       'including invalid/repair calls, cached input and thinking; linear scaling. '
                       'A role with no Fable samples uses the author proxy. Astra uses mean/max total per '
                       'tool-using AB1/P5F review CALL as a conservative proxy, not a measured tool-free '
                       'label-check rate. No repair/dispute allowance or upper-bound guarantee.',
                measurements=samples, astra_observations=astra,
                roles=roles, total_estimated_tokens=sum(r['estimated_tokens'] for r in roles.values()),
                high_output_total_estimated_tokens=sum(r['high_output_estimated_tokens'] for r in roles.values()))
