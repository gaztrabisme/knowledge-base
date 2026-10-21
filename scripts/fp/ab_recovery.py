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
    # Inherited records were copied into the new run after replay. Own outputs are
    # always replayed from stdout, never trusted just because progress says valid.
    inherited = source / 'resume-items.json'
    if inherited.exists():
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
            sidecar = source / 'materialization.json'
            if sidecar.exists():
                for record in C.load(sidecar)['records']:
                    if record['qid'] in items:
                        C.require(record['item_sha256'] == C.sha(C.encoded(items[record['qid']])),
                                  'inherited materialization hash drift')
                        materialization.append(record)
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
                samples.append(dict(ordinal=ordinal, questions=len(batch),
                                    input_tokens=tokens - usage['output_tokens'], output_tokens=usage['output_tokens']))
                filled = []
                if legacy:
                    C.validate_items(value['items'], batch, bundle, tasks)
                    validated = value['items']
                else:
                    validated = C.materialize_items(value['items'], batch, bundle, tasks, audit=filled)
                fresh = [i for i in validated if i['question']['qid'] not in items]
                # Reuse whole validated batches; a repair cannot overwrite a kept batch.
                C.require(not fresh or len(fresh) == len(value['items']), 'partially overlapping resume batch')
                items.update({i['question']['qid']: i for i in fresh})
                if fresh:
                    materialization.extend(filled)
                audit['reused'] = bool(fresh)
            else:
                validate_tasks(value, batch, bundle)
                for task in value['requirement_sets']:
                    key = task['requirement_set_id']
                    C.require(key not in tasks or tasks[key] == task, 'conflicting resumed task')
                    tasks[key] = task
                audit['reused'] = True
            audit['valid'] = True
        except (ValueError, OSError, KeyError, TypeError, IndexError) as exc:
            audit['validation_error'] = str(exc)
    report = dict(source=str(source), source_run_sha256=C.sha((source / 'label_review/author/run.json').read_bytes()),
                  prior_tokens_charged=spent, calls=calls, measurements=samples,
                  reused_items=len(items), reused_tasks=len(tasks), materialization=materialization)
    return tasks, [items[s['qid']] for s in slots if s['qid'] in items], report


def measured_estimate(messages, samples):
    """Per-question scaling includes cache input and all output/thinking tokens."""
    C.require(bool(samples), 'usage measurements required')
    questions = sum(s['questions'] for s in samples)
    input_rate = sum(s['input_tokens'] for s in samples) / questions
    output_rate = sum(s['output_tokens'] for s in samples) / questions
    high_output_rate = max(s['output_tokens'] / s['questions'] for s in samples)
    roles = {}
    for message in messages:
        role = roles.setdefault(message['role'], dict(calls=0, slot_deliveries=0,
                                                     estimated_tokens=0, high_output_estimated_tokens=0))
        count = len(message['packet']['slots'])
        role['calls'] += 1
        role['slot_deliveries'] += count
        role['estimated_tokens'] += math.ceil(count * (input_rate + output_rate))
        role['high_output_estimated_tokens'] += math.ceil(count * (input_rate + high_output_rate))
    return dict(method='Observed author calls: sum(input + cache creation + cache read)/sum(actual question counts), '
                       'and mean/max output tokens per actual question, including thinking. Task/check roles use the '
                       'same author proxy, not measured task/Astra rates. AB4 retains legacy full-record rates '
                       'without claiming savings from omitted metadata or thinking. Linear scaling, no repair '
                       'allowance or upper-bound guarantee.',
                measurements=samples, input_tokens_per_question=input_rate,
                output_tokens_per_question=output_rate, high_output_tokens_per_question=high_output_rate,
                roles=roles, total_estimated_tokens=sum(r['estimated_tokens'] for r in roles.values()),
                high_output_total_estimated_tokens=sum(r['high_output_estimated_tokens'] for r in roles.values()))
