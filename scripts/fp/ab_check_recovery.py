"""Read-only replay and hash verification of a finalized independent label run."""
import copy
from pathlib import Path

from scripts.fp import ab_common as C
from scripts.fp.ab_questions import make_packet


def inventory(root):
    return [C.artifact(p, root) for p in sorted(Path(root).rglob('*')) if p.is_file()]


def recover(source, bundle, slots, tasks, authored):
    # Imported lazily because the checker calls this recovery entry point.
    from scripts.fp.ab_label_check import validate_check, validate_reconcile

    source = Path(source).resolve()
    by_id = {s['qid']: s for s in slots}
    C.require(C.load(source / 'originals.json') == bundle, 'resume originals drift')
    C.require(C.load(source / 'slots.json') == slots, 'resume slots drift')
    C.require(C.load(source / 'scope-ledger.json') == bundle['scopes'], 'resume scope drift')
    C.require(C.load(source / 'requirement-sets.json') == list(tasks.values()), 'resume tasks drift')
    C.require(C.load(source / 'label_review/original-items.json') == authored, 'resume author items drift')
    for path in sorted((source / 'protocol').rglob('*')):
        if path.is_file():
            C.require(path.read_bytes() == (C.ASSETS / path.relative_to(source / 'protocol')).read_bytes(),
                      'resume prompt/schema drift')
    freeze = C.load(source / 'freeze-packet-draft.json')
    for ref in freeze['checked_artifacts'] + freeze['authoring_artifacts'] + freeze['protocol_artifacts']:
        path = source / ref['path']
        C.require(path.resolve().is_relative_to(source) and C.artifact(path, source) == ref,
                  'resume artifact hash drift: ' + ref['path'])
    run = C.load(source / 'label_review/checker/run.json')
    C.require(type(run['tokens_charged']) is int and type(run['prior_tokens_charged']) is int and
              run['prior_tokens_charged'] >= 0 and all(type(c['tokens_charged']) is int and
              c['tokens_charged'] >= 0 for c in run['calls']) and
              run['tokens_charged'] == run['prior_tokens_charged'] + sum(c['tokens_charged'] for c in run['calls']),
              'resume token ledger inconsistent')
    prior_manifest = source / 'resume.json'
    if prior_manifest.exists():
        manifest = C.load(prior_manifest)
        previous = source / 'label_review/previous-run'
        C.require(inventory(previous) == manifest['artifacts'], 'resume historical snapshot hash drift')
        state = recover(previous, bundle, slots, tasks, authored)
        C.require(run['prior_tokens_charged'] == state['tokens_charged'], 'resume prior token ledger inconsistent')
        for origin in state['qid_sources'].values():
            if origin['review']:
                origin['review']['path'] = 'label_review/previous-run/' + origin['review']['path']
    else:
        author_ledger = C.load(source / 'label_review/authoring/author/run.json')
        C.require(run['prior_tokens_charged'] == author_ledger['tokens_charged'],
                  'resume author token ledger inconsistent')
        working = {i['question']['qid']: copy.deepcopy(i) for i in authored}
        state = dict(working=working, decisions={}, rounds={}, findings={}, resolutions=[],
                     qid_sources={qid: dict(item_run=str(source), decision_run=None, review=None) for qid in working})
    working, findings, rounds = state['working'], state['findings'], state['rounds']
    saved_resolutions = C.load(source / 'label_review/resolutions.json')
    verified_resolutions = copy.deepcopy(state['resolutions'])
    C.require(saved_resolutions[:len(verified_resolutions)] == verified_resolutions, 'resume carried resolution drift')
    for name in ('label_review/all-items.json', 'label_review/decisions.json', 'label_review/resolutions.json'):
        C.require((source / name).read_text() == C.encoded(C.load(source / name)), 'resume record byte drift: ' + name)
    for number, call in enumerate(run['calls'], 1):
        C.require(call['ordinal'] == number and call['directory'] == f'calls/{number:04}', 'resume call order drift')
        base = source / 'label_review/checker' / call['directory']
        message = C.load(base / 'prompt.json')
        packet, role = message['packet'], call['role']
        batch = packet['slots']
        qids = [s['qid'] for s in batch]
        C.require(role in ('check', 'reconcile') and batch and len(set(qids)) == len(qids) and
                  all(by_id[s['qid']] == s for s in batch), 'resume call slot drift')
        C.require(message['packet_sha256'] == C.sha(C.encoded(packet)) == call['packet_sha256'] and
                  len((base / 'prompt.json').read_bytes()) == call['prompt_bytes'], 'resume packet hash drift')
        C.require((base / 'prompt.json').read_text() == C.encoded(message), 'resume prompt byte drift')
        C.require({k: v for k, v in message.items() if k != 'validation_error'} == C.prompt(role, packet),
                  'resume prompt drift')
        C.require((base / 'schema.json').read_text() == C.encoded(C.schema(role)),
                  'resume schema drift')
        item_order = [i['question']['qid'] for i in packet['items']]
        finding_order = [f['qid'] for f in packet['findings']] if role == 'reconcile' else []
        C.require(len(item_order) == len(qids) and set(item_order) == set(qids) and
                  (role != 'reconcile' or len(finding_order) == len(qids) and set(finding_order) == set(qids)),
                  'resume packet item/finding identity drift')
        expected = make_packet(batch, bundle, tasks, items=[working[qid] for qid in item_order],
                               findings=[findings[qid] for qid in finding_order] if role == 'reconcile' else None)
        C.require(packet == expected, 'resume working packet drift')
        for name in ('stdout', 'stderr'):
            if name + '_sha256' in call:
                C.require(C.sha((base / (name + '.txt')).read_bytes()) == call[name + '_sha256'],
                          'resume ' + name + ' hash drift')
        if role == 'reconcile' and call.get('repair_of') is None:
            for qid in qids:
                rounds[qid] = rounds.get(qid, 0) + 1
                C.require(rounds[qid] <= 2, 'resume reconciliation round limit drift')
        if call['status'] not in ('returned', 'invalid-output'):
            continue  # Unknown usage keeps its reservation; never reuse its output.
        value, usage = C.decode_output((base / 'stdout.txt').read_text(), call['protocol'])
        C.require(usage == call['usage'] and C.token_usage(usage, call['protocol']) == call['tokens_charged'],
                  'resume call usage drift')
        if call['status'] != 'returned':
            continue  # Rejected outputs cannot become accepted on replay.
        C.require((base / 'review.json').read_text() == C.encoded(value), 'resume review hash drift from stdout')
        C.check_schema(value, role)
        if role == 'check':
            checked = validate_check(value, packet, bundle)
            for finding in checked['findings']:
                qid = finding['qid']
                findings[qid] = finding
                state['qid_sources'][qid].update(decision_run=str(source),
                    review=C.artifact(base / 'review.json', source))
        else:
            validate_reconcile(value, batch, bundle, tasks)
            corrected = C.materialize_items(value['items'], batch, bundle, tasks)
            for resolution in value['resolutions']:
                index = len(verified_resolutions)
                C.require(index < len(saved_resolutions) and
                          {k: saved_resolutions[index][k] for k in ('qid', 'reason')} == resolution,
                          'resume resolution drift from hashed review')
                stored = saved_resolutions[index]
                if 'round' in stored:
                    C.require(stored['round'] == rounds[resolution['qid']], 'resume resolution round drift')
                verified_resolutions.append(stored)
            for item in corrected:
                qid = item['question']['qid']
                working[qid] = item
                findings.pop(qid, None)  # A finding about the old label cannot certify a rewrite.
                state['qid_sources'][qid]['item_run'] = str(source)
    C.require(verified_resolutions == saved_resolutions, 'resume extra resolution drift')
    # The group assignment is a deterministic final projection, not model content.
    ordered = [working[s['qid']] for s in slots]
    C.assign_groups(ordered, bundle)
    C.require(ordered == C.load(source / 'label_review/all-items.json'), 'resume working item drift')
    materialization = C.load(source / 'materialization.json')
    latest = {r['qid']: r for r in materialization['records']}
    works = {w['source_id']: w for w in bundle['works']}
    for qid, item in working.items():
        natural = copy.deepcopy(item)
        group = works[natural['question']['source_ids'][0]]['source_group_id']
        natural['question']['source_group_id'] = natural['label']['source_group_id'] = group
        C.require(latest[qid]['item_sha256'] == C.sha(C.encoded(natural)), 'resume materialized item hash drift: ' + qid)
    decisions = C.load(source / 'label_review/decisions.json')
    C.require(set(decisions) <= set(by_id), 'resume decision qid drift')
    for qid in working:
        decision = decisions.get(qid, {})
        finding = findings.get(qid)
        accepted = bool(finding and finding['verdict'] == 'accept')
        C.require((decision.get('status') == 'accepted') == accepted, 'resume accepted decision mismatch: ' + qid)
        if accepted:
            expected = dict(status='accepted', round=rounds.get(qid, 0))
            if rounds.get(qid, 0):
                expected['reason'] = finding['reason']
            C.require(decision == expected, 'resume accepted decision drift: ' + qid)
        if accepted or 'round' in decision:
            C.require(decision['round'] == rounds.get(qid, 0), 'resume decision round drift: ' + qid)
    accepted = [i for i in ordered if decisions.get(i['question']['qid'], {}).get('status') == 'accepted']
    C.require(C.V.rows(source / 'questions.jsonl') == [i['question'] for i in accepted] and
              C.V.rows(source / 'labels.jsonl') == [i['label'] for i in accepted], 'resume accepted row drift')
    unresolved = [dict(qid=s['qid'], **decisions.get(s['qid'], dict(status='unresolved', reason='not checked before run stopped')))
                  for s in slots if decisions.get(s['qid'], {}).get('status') != 'accepted']
    C.require(C.load(source / 'unresolved.json') == unresolved, 'resume unresolved decision drift')
    summary = C.load(source / 'review-summary.json')
    C.require(freeze['label_status'] == summary, 'resume summary hash binding drift')
    C.require(summary['accepted'] == len(accepted) and summary['unresolved'] == len(unresolved) and
              summary['budget']['prior_tokens_charged'] == run['prior_tokens_charged'], 'resume summary drift')
    state.update(decisions=decisions, resolutions=verified_resolutions,
                 tokens_charged=run['tokens_charged'], materialization=materialization)
    if (source / 'label_review/reconciliation-rounds.json').exists():
        C.require(C.load(source / 'label_review/reconciliation-rounds.json') == rounds, 'resume round ledger drift')
    # Preserve original run names through copied snapshots, without depending on
    # the continued existence of any external run directory.
    if 'qid_sources' in summary:
        for qid, origin in summary['qid_sources'].items():
            C.require(origin['review'] == state['qid_sources'][qid]['review'], 'resume review provenance drift')
        state['qid_sources'] = copy.deepcopy(summary['qid_sources'])
    return state
