#!/usr/bin/env python3
"""Prepare AB2 source-only authoring packets; default is a model-free dry run.

--execute is reserved for a later authorized run. Custom fake commands receive
JSON on stdin and emit {review: output, usage: {input_tokens, output_tokens}}.
"""
import argparse
import copy
from collections import Counter
from pathlib import Path
import shutil
import sys

if __package__ in (None, ''):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from knowledge_base.evidence import EvidenceReader
from scripts.fp import ab_common as C
from scripts.fp.ab_recovery import measured_estimate, recover

# 55,352 output tokens / 6 observed questions = 9,226 per question.
# Round up and leave room for variation; includes hidden thinking output.
OUTPUT_TOKENS_PER_QUESTION = 10_000
BATCH_OUTPUT_TOKENS = 20_000
BATCH_BYTES = 60_000


def new_output(path):
    path = Path(path).resolve()
    import tempfile
    allowed = [C.ROOT, Path('/tmp').resolve(), Path(tempfile.gettempdir()).resolve()]
    C.require(any(path.is_relative_to(p) for p in allowed), 'output must be in this worktree or temporary storage')
    path.mkdir(parents=True, exist_ok=False)
    return path


def prepare_bundle(curation, reader):
    """Read the 48 selected units plus all continuations, without opening a graph."""
    C.require(len(curation['works']) == 14 and len(curation['units']) == 48, '14 works and 48 curated units required')
    works = [{k: copy.deepcopy(w[k]) for k in ('source_id', 'revision', 'source_group_id', 'medium', 'processing_state',
                                              'omitted_modalities')} for w in curation['works']]
    C.require(len({w['source_id'] for w in works}) == 14 and all(w['medium'] == 'book' for w in works),
              'approved book-only composition required')
    units = copy.deepcopy(curation['units'])
    C.require(len({u['unit_id'] for u in units}) == 48, 'duplicate curated unit')
    by_source = {w['source_id']: w for w in works}
    originals = []
    for unit in units:
        work = by_source[unit['source_id']]
        C.require(unit['revision'] == work['revision'], 'curated source revision conflict')
        parts = [dict(parent_id=unit['unit_id'], locator=unit['locator'], content_sha256=unit['content_sha256'])]
        parts += unit.get('scope_extension', [])
        for part in parts:
            ev = reader.read(source_id=unit['source_id'], locator=part['locator'], revision=unit['revision'])
            C.require(ev['evidence_id'] == part['parent_id'] and ev['source_id'] == unit['source_id']
                      and ev['source_revision'] == unit['revision'] and ev['content_sha256'] == part['content_sha256']
                      and C.sha(ev['content']) == part['content_sha256'] and ev['verification'] == 'exact'
                      and not ev['metadata']['errors'] and not ev['metadata']['legacy_character_truncation']
                      and not ev['metadata']['budget_truncation'], 'preserved original hash/locator/read failure')
            originals.append(dict(unit_id=unit['unit_id'], passage_id=part['parent_id'], source_id=unit['source_id'],
                                  revision=unit['revision'], content_sha256=ev['content_sha256'], locator=ev['locator'],
                                  content=ev['content'], context_note=unit['context_note'],
                                  scope_bound=unit.get('scope_bound', 'bounded curated parent; respect overlap exclusions in context_note')))
    C.require(len({o['passage_id'] for o in originals}) == len(originals), 'overlapping curated parents need explicit deduplication')
    scopes = []
    for work in works:
        members = [u['unit_id'] for u in units if u['source_id'] == work['source_id']]
        passages = [o for o in originals if o['source_id'] == work['source_id']]
        scopes.append(dict(scope_id='ab2-scope-' + work['source_id'].removeprefix('book:'),
                           source_ids=[work['source_id']], required_unit_ids=members,
                           passage_ids=[o['passage_id'] for o in passages], text_read_complete=True,
                           processing_basis='preserved-original-text-read',
                           processing_state=work['processing_state'], omitted_modalities=work['omitted_modalities'],
                           bound='Only the enumerated curated preserved parent text and continuations, subject to each scope_bound/context_note; never the entire book or library.',
                           receipt=[dict(passage_id=o['passage_id'], content_sha256=o['content_sha256']) for o in passages]))
    return dict(schema_version='fp-ab2-originals/v1', works=works, units=units, originals=originals, scopes=scopes)


def slots_for(bundle):
    result = []
    for kind in C.CLASSES:
        for index in range(24):
            scope = bundle['scopes'][index % 14]
            result.append(dict(qid=f'ab2-{kind}-{index + 1:03}', **{'class': kind}, scope_id=scope['scope_id'],
                               expected_state='no_support' if kind == 'coverage' and index >= 12 else 'answer',
                               requirement_set_id='ab2-task-' + scope['scope_id'] if kind == 'gap_review' else None))
    return result


def subset(bundle, scope_ids):
    scopes = [s for s in bundle['scopes'] if s['scope_id'] in scope_ids]
    required = {u for s in scopes for u in s['required_unit_ids']}
    return dict(originals=[o for o in bundle['originals'] if o['unit_id'] in required], scope_ledger=scopes)


def make_packet(slots, bundle, tasks=None, items=None, findings=None):
    packet = dict(slots=slots, **subset(bundle, {s['scope_id'] for s in slots}))
    if tasks is not None:
        ids = {s['requirement_set_id'] for s in slots}
        packet['requirement_sets'] = [t for t in tasks.values() if t['requirement_set_id'] in ids]
    if items is not None:
        packet['items'] = items
    if findings is not None:
        packet['findings'] = findings
    return packet


def batch_slots(slots, bundle, *, max_questions=3, max_bytes=BATCH_BYTES,
                max_output_tokens=BATCH_OUTPUT_TOKENS):
    """Split slots at caps, always retaining each slot's complete source scope."""
    C.require(all(type(n) is int and n > 0 for n in (max_questions, max_bytes, max_output_tokens)),
              'invalid authoring batch limits')
    def fits(batch):
        return (len(batch) <= max_questions and len(batch) * OUTPUT_TOKENS_PER_QUESTION <= max_output_tokens
                and len(C.encoded(make_packet(batch, bundle)).encode()) <= max_bytes)
    result = []
    for kind in C.CLASSES:
        batch = []
        for scope in bundle['scopes']:
            group = [s for s in slots if s['class'] == kind and s['scope_id'] == scope['scope_id']]
            if not group:
                continue
            for slot in group:
                if batch and not fits(batch + [slot]):
                    result.append(batch)
                    batch = []
                batch.append(slot)
                C.require(fits(batch), 'one complete work packet exceeds authoring batch cap')
        if batch:
            result.append(batch)
    return result


def validate_tasks(value, slots, bundle, *, audit=None):
    value, corrections = C.materialize_review(value, bundle)
    wanted = {s['requirement_set_id']: s['scope_id'] for s in slots}
    got = value['requirement_sets']
    C.require(len(got) == len(wanted) and {t['requirement_set_id'] for t in got} == set(wanted), 'missing/duplicate gap task')
    scopes = {s['scope_id']: s for s in bundle['scopes']}
    for task in got:
        C.require(task['scope_id'] == wanted[task['requirement_set_id']], 'task scope changed')
        ids = [r['requirement_id'] for r in task['requirements']]
        C.require(len(set(ids)) == len(ids), 'duplicate requirement ID')
        for requirement in task['requirements']:
            for ref in requirement['evidence']:
                C.check_evidence(ref, bundle, scopes[task['scope_id']]['required_unit_ids'])
                C.require(bool(ref['quote']), 'task requirements need nonempty source witnesses')
    if audit is not None:
        audit.append(dict(role='tasks', requirement_set_ids=sorted(wanted),
                          review_sha256=C.sha(C.encoded(value)), quote_corrections=corrections))
    return value


def copy_assets(output):
    shutil.copytree(C.ASSETS / 'prompts', output / 'protocol' / 'prompts')
    shutil.copytree(C.ASSETS / 'schemas', output / 'protocol' / 'schemas')
    return [C.artifact(p, output) for p in sorted((output / 'protocol').rglob('*')) if p.is_file()]


def draft(output, curation, bundle, inventory, *, versions=None):
    draft = dict(schema_version='fp-ab2-freeze-draft/v1', status='DRAFT: Gary final freeze approval still required',
                 authoring_contract=dict(version='fp-ab5/v1',
                     authored='question.qid/wording; label state, claims, alternatives, limitations; evidence unit/passage and quote; offsets are hints',
                     harness_filled='question class/scope/full units/sources/revisions/requirement set/origin/group; label qid/group/scope/processing basis; evidence source/revision/locator/hash and quote positions',
                     quote_rule='Exact substring first; otherwise collapse whitespace runs on both sides and restore exact source text; choose the match nearest model char_start, earlier on ties; reject all other changes.',
                     validation='Materialize from assigned slot, scope ledger and preserved originals; retain exact reopening, state and full-scope gates; empty refs support only negated bounded no_support claims.',
                     audit='materialization.json; per-qid filled fields, model/harness quote corrections and rules, slot/scope/item hashes; raw model output retained separately',
                     legacy_replay='Exact pre-AB4 schema only; validate full legacy records unchanged, never normalize rejected old output.'),
                 checker_contract=dict(version='fp-ab6/v1',
                     authored='packet hash; verdicts/reasons; claim and scope checks; evidence passage_id/quote and offset hints',
                     harness_filled='evidence unit_id/source_id/revision/locator/content_sha256 and quote positions from preserved passage_id',
                     quote_rule='Same AB5 exact-first, whitespace-only, nearest-start/earlier-tie rule as authoring.',
                     audit='materialization.json reviews: raw/materialized response hashes, filled field paths/values and quote corrections; raw review.json/stdout retained',
                     codex_schema_gate='ab_codex_schema.validate at every Codex argv emission, including format repairs and rechecks'),
                 composition_decision='Gary 2026-10-20; books only (AB2 task instruction)',
                 original_target=dict(works=dict(book=2, course=2, paper=8, repository=2), units_per_medium=12),
                 selected=dict(works=dict(Counter(w['medium'] for w in bundle['works'])),
                               units=48, preserved_parents=len(bundle['originals'])),
                 composition_table=curation['composition_table'], shortfall_ledger=curation['shortfall_ledger'],
                 narrower_claim='Purposive 48-unit, 14-book AI-engineering pilot under two independent model reviewers; no cross-medium or library-wide claim.',
                 lanes=[dict(role=role, model_id=model, model_family=family, cli_version=(versions or {}).get(cli, 'unrecorded; capture before freeze'),
                             prompt_files=[p for p in inventory if p['path'].endswith('/' + name + '.txt')],
                             output_schema=next(p for p in inventory if p['path'].endswith('/' + contract + '.json')),
                             command=command, effective_settings='fresh isolated cwd; no session reuse; no graph/answer access; provider sampling/thinking defaults unless CLI arguments specify otherwise')
                        for role, model, family, cli, name, contract, command in [
                            ('question_author', 'claude-fable-5-1', 'claude', 'claude', 'author', 'author', C.FABLE),
                            ('gap_task_author', 'claude-fable-5-1', 'claude', 'claude', 'tasks', 'tasks', C.FABLE),
                            ('label_reconciler', 'claude-fable-5-1', 'claude', 'claude', 'reconcile', 'reconcile', C.FABLE),
                            ('label_checker', 'gpt-6-astra', 'gpt', 'codex', 'check', 'check', C.ASTRA)]],
                 protocol_artifacts=inventory,
                 input_bindings=[dict(path=str(path.relative_to(C.ROOT)), sha256=C.sha(path.read_bytes()), bytes=path.stat().st_size)
                                 for path in [C.HOME / 'PLAN.md', C.HOME / 'APPROVAL.md',
                                              C.HOME / 'plan-approval-2026-10-15.json', C.HOME / 'curation/source-curator.json',
                                              C.HOME / 'manifest.schema.json', C.HOME / 'validate_manifest.py']],
                 pre_results=dict(answers_generated=False, retrieval_run=False, scores_seen=False),
                 outstanding=['Generate and independently check all 96 labels in a separately authorized run.',
                              'Bind graph/extraction code freeze receipt before labels are revealed to builders; no graph output to these lanes.',
                              'Pin answer checkpoint/runtime, gateway, baseline, analysis, scoring prompts and final approval/registration.',
                              'Record explicit external development/calibration inventory and verify work/group disjointness.'])
    C.write(output / 'freeze-packet-draft.json', draft)


def estimate(messages, measurements=None):
    """Affine prompt-size adjustment of Gary's observed project call cost."""
    if measurements:
        return measured_estimate(messages, measurements)
    anchor = C.HOME / 'curation/source-curator-prompt.txt'
    anchor_bytes = anchor.stat().st_size
    fable = [m for m in messages if m['role'] != 'check']
    astra = [m for m in messages if m['role'] == 'check']
    def cost(message):
        return max(33_000, 33_000 + (len(C.encoded(message).encode()) - anchor_bytes + 3) // 4)
    return dict(method='Gary-reported project observation: Fable ~33000 total tokens/call including CLI context and thinking. Anchor to measured AB1 source-curator-prompt.txt UTF-8 bytes. Estimate = 33000 + max(0, ceil((new prompt bytes - anchor bytes)/4)). Astra uses the SAME proxy (not a measured Astra rate). Not an upper bound; output length/reasoning/provider context drift.',
                anchor_prompt_bytes=anchor_bytes, anchor_prompt_sha256=C.sha(anchor.read_bytes()),
                fable_calls=len(fable), astra_calls=len(astra),
                fable_estimated_tokens=sum(cost(m) for m in fable), astra_proxy_tokens=sum(cost(m) for m in astra),
                total_estimated_tokens=sum(cost(m) for m in messages),
                prompt_bytes=sum(len(C.encoded(m).encode()) for m in messages))


def prepare(curation, bundle, output, *, execute=False, fable_command=C.FABLE, batch_questions=3,
            batch_bytes=BATCH_BYTES, batch_output_tokens=BATCH_OUTPUT_TOKENS,
            versions=None, runner_options=None, resume_from=None):
    slots = slots_for(bundle)
    tasks, items, resume = recover(resume_from, bundle, slots) if resume_from else ({}, [], {})
    materialization = list(resume.get('materialization', []))
    review_materialization = list(resume.get('review_materialization', []))
    C.require(not resume_from or Path(output).resolve() != Path(resume_from).resolve(), 'resume output must be new')
    prior = resume.get('prior_tokens_charged', 0)
    options = dict(runner_options or {})
    options['prior_tokens_charged'] = prior
    budget = options.get('max_tokens', 4_000_000)
    inventory = copy_assets(output)
    C.write(output / 'originals.json', bundle)
    C.write(output / 'scope-ledger.json', bundle['scopes'])
    C.write(output / 'slots.json', slots)
    batches = batch_slots(slots, bundle, max_questions=batch_questions, max_bytes=batch_bytes,
                          max_output_tokens=batch_output_tokens)
    C.write(output / 'batches.json', batches)
    kept = {i['question']['qid'] for i in items}
    pending = batch_slots([s for s in slots if s['qid'] not in kept], bundle,
                         max_questions=batch_questions, max_bytes=batch_bytes, max_output_tokens=batch_output_tokens)
    C.write(output / 'pending-batches.json', pending)
    if resume_from:
        C.write(output / 'resume.json', resume)
        C.write(output / 'resume-items.json', dict(tasks=list(tasks.values()), items=items))
    scopes = {s['scope_id']: s for s in bundle['scopes']}
    C.write(output / 'held-out-draft.json', dict(
        status='provisional slot dependencies only; final closure requires all 96 authored question/reference pairs',
        held_out_sources=[w['source_id'] for w in bundle['works']],
        held_out_work_groups=sorted({w['source_group_id'] for w in bundle['works']}),
        includes='all neighboring sections, editions and translations of each selected work',
        slot_sources={s['qid']: scopes[s['scope_id']]['source_ids'] for s in slots},
        calibration='separate works/groups only; explicit inventory required before freeze'))
    draft(output, curation, bundle, inventory, versions=versions)
    unresolved, messages, commands, task_files = [], [], [], {}

    def checkpoint():
        # This atomic snapshot is authoritative; JSONL files are durable projections.
        C.write(output / 'progress.json', dict(items=items, tasks=list(tasks.values())))
        C.write(output / 'materialization.json', dict(schema_version='fp-ab5-materialization/v1',
                                                    records=materialization, reviews=review_materialization))
        C.write(output / 'requirement-sets.json', list(tasks.values()))
        C.write(output / 'label_review/original-items.json', items)
        C.jsonl(output / 'questions.jsonl', [i['question'] for i in items])
        C.jsonl(output / 'labels.jsonl', [i['label'] for i in items])

    checkpoint()
    runner = C.Runner(output / 'label_review' / 'author', **options) if execute else None
    native = C.protocol(fable_command, C.FABLE, 'claude')
    for index, batch in enumerate(pending):
        if batch[0]['class'] == 'gap_review':
            missing = [s for s in batch if s['requirement_set_id'] not in tasks
                       and (execute or s['requirement_set_id'] not in task_files)]
            if missing:
                message = C.prompt('tasks', make_packet(missing, bundle))
                messages.append(message)
                filename = f'packets/{index:02}-tasks.json'
                C.write(output / filename, message)
                task_files.update({s['requirement_set_id']: filename for s in missing})
                commands.append(dict(role='tasks', stdin=filename,
                                     argv=C.argv(fable_command, native, output / 'protocol/schemas/tasks.json')))
                if execute:
                    value = runner.call(message, fable_command, native, 'tasks', lambda v: validate_tasks(v, missing, bundle))
                    if value is None:
                        unresolved.extend(dict(qid=s['qid'], reason='task unresolved or budget/usage stop') for s in batch)
                        if runner.report['state'] != 'running':
                            break
                        continue
                    value = validate_tasks(value, missing, bundle, audit=review_materialization)
                    tasks.update({t['requirement_set_id']: t for t in value['requirement_sets']})
                    checkpoint()  # Durable tasks before the associated author call.
                    if runner.report['state'] != 'running':
                        break
        packet = make_packet(batch, bundle, tasks)
        if not execute and batch[0]['class'] == 'gap_review':
            packet['requires_prior_task_output'] = sorted({task_files[s['requirement_set_id']] for s in batch
                                                         if s['requirement_set_id'] not in tasks})
        message = C.prompt('author', packet)
        messages.append(message)
        C.write(output / 'packets' / f'{index:02}-author.json', message)
        commands.append(dict(role='author', stdin=f'packets/{index:02}-author.json',
                             argv=C.argv(fable_command, native, output / 'protocol/schemas/author.json')))
        if execute:
            value = runner.call(message, fable_command, native, 'author',
                                lambda v: C.materialize_items(v['items'], batch, bundle, tasks))
            if value is None:
                unresolved.extend(dict(qid=s['qid'], reason='author output unresolved or budget/usage stop') for s in batch)
            else:
                items.extend(C.materialize_items(value['items'], batch, bundle, tasks, audit=materialization))
                checkpoint()  # Before the next subprocess, repair, timeout, or budget stop.
            if runner.report['state'] != 'running':
                break
    C.write(output / 'commands.json', commands)
    checkpoint()
    unfinished = {s['qid'] for s in slots} - {i['question']['qid'] for i in items} - {r['qid'] for r in unresolved}
    unresolved.extend(dict(qid=qid, reason='not authored before run stopped') for qid in sorted(unfinished))
    C.write(output / 'unresolved.json', unresolved)
    C.write(output / 'call-plan.json', [dict(role=m['role'], qids=[s['qid'] for s in m['packet']['slots']],
                                           source_packet_bytes=len(C.encoded(make_packet(m['packet']['slots'], bundle)).encode()),
                                           prompt_bytes=len(C.encoded(m).encode()),
                                           expected_output_tokens=len(m['packet']['slots']) * OUTPUT_TOKENS_PER_QUESTION)
                                      for m in messages])
    report = dict(state='authored-unchecked' if execute and len(items) == 96 else 'incomplete' if execute else 'dry-run',
                  model_calls=len(runner.report['calls']) if runner else 0, planned_authoring_calls=len(messages),
                  question_batches=len(pending), task_batches=sum(m['role'] == 'tasks' for m in messages),
                  authored_items=len(items), reused_items=len(kept),
                  budget=dict(cap=budget, prior_tokens_charged=prior, remaining_before_run=max(0, budget - prior)),
                  batch_caps=dict(questions=batch_questions, source_packet_bytes=batch_bytes,
                                  expected_output_tokens=batch_output_tokens,
                                  output_tokens_per_question=OUTPUT_TOKENS_PER_QUESTION),
                  measurements=resume.get('measurements', []), estimates=estimate(messages, resume.get('measurements')),
                  dry_gap_prompt_caveat='Actual gap-question prompts also contain task/requirement outputs; dry prompts carry a dependency marker. No labels or tasks invented.',
                  source_counts=dict(works=14, units=48, preserved_parents=len(bundle['originals'])))
    if runner:
        if runner.report['state'] == 'running':
            runner.report['state'] = 'complete' if report['state'] == 'authored-unchecked' else 'incomplete'
        runner.save()
    C.write(output / 'preparation.json', report)
    freeze = C.load(output / 'freeze-packet-draft.json')
    freeze.update(authoring_status=report,
                  authoring_artifacts=[C.artifact(output / name, output) for name in
                                       ('slots.json', 'scope-ledger.json', 'materialization.json')])
    C.write(output / 'freeze-packet-draft.json', freeze)
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--curation', type=Path, default=C.HOME / 'curation/source-curator.json')
    parser.add_argument('--database', type=Path, help='read-only preserved catalog.sqlite; never a graph database')
    parser.add_argument('--records', type=Path, default=C.ROOT / 'data/catalog-fp')
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--batch-questions', type=int, default=3)
    parser.add_argument('--batch-bytes', type=int, default=BATCH_BYTES, help='UTF-8 source packet cap; scopes are never truncated')
    parser.add_argument('--batch-output-tokens', type=int, default=BATCH_OUTPUT_TOKENS)
    parser.add_argument('--resume-from', type=Path, help='read-only prior run; replay and validate saved calls, carry all charges')
    parser.add_argument('--cli-versions', type=Path, help='offline JSON {claude: version, codex: version}')
    C.add_runner_args(parser)
    args = parser.parse_args()
    try:
        curation = C.load(args.curation)
        with EvidenceReader(args.database, args.records) as reader:
            bundle = prepare_bundle(curation, reader)
        bundle['curation_sha256'] = C.sha(args.curation.read_bytes())
        result = prepare(curation, bundle, new_output(args.output), execute=args.execute,
                         fable_command=args.fable_command, batch_questions=args.batch_questions,
                         batch_bytes=args.batch_bytes, versions=C.load(args.cli_versions) if args.cli_versions else None,
                         batch_output_tokens=args.batch_output_tokens, resume_from=args.resume_from,
                         runner_options=C.runner_options(args))
        print(C.encoded(result), end='')
        return 0 if result['state'] in ('dry-run', 'authored-unchecked') else 1
    except (ValueError, OSError, KeyError) as exc:
        parser.exit(1, f'AB2 preparation failed: {exc}\n')


if __name__ == '__main__':
    sys.exit(main())
