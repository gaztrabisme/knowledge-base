#!/usr/bin/env python3
"""Assemble a local immutable freeze, or register its digest outside the freeze."""
import argparse
import copy
import importlib.metadata
import os
from pathlib import Path
import re
import subprocess
import sys

if __package__ in (None, ''):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from scripts.fp import ab_study as S
from scripts.fp.ab_study import C, V


def copy_file(source, target):
    source, target = Path(source), Path(target)
    C.require(source.is_file() and not source.is_symlink(), 'copy requires regular nonsymlink source')
    data = source.read_bytes()
    C.require(not re.search(rb'Bearer\s+[A-Za-z0-9._~+/=-]{12,}|sk-[A-Za-z0-9_-]{20,}', data),
              'credential-like data cannot enter freeze')
    C.require(not re.search(rb'https?://[^\s"<>]*[?](?:[^\s"<>]*&)?(?:token|signature|sig|key|access_token|api[_-]?key|x-amz-(?:signature|credential|security-token)|x-goog-signature)=', data, re.I),
              'signed URL cannot enter freeze')
    if target.exists():
        C.require(target.read_bytes() == data, 'freeze dependency changed during resume')
    else:
        target.parent.mkdir(parents=True, exist_ok=True)
        temporary = target.with_name(target.name + '.copy-tmp')
        with temporary.open('wb') as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        temporary.replace(target)


def copy_tree(source, target):
    source = Path(source)
    C.require(source.is_dir(), 'missing checked folder')
    for path in sorted(source.rglob('*')):
        C.require(not path.is_symlink(), 'symlink in checked folder')
        if path.is_file():
            copy_file(path, target / path.relative_to(source))


def copy_inventory(path, base, role):
    path = Path(path).resolve()
    inventory = C.load(path)
    S.clean_secrets(inventory)
    S.verify_inventory(path.parent, inventory)
    root = base / 'pins' / role
    for item in inventory['files']:
        copy_file(V.local_file(path.parent, item['path']), root / item['path'])
    target = root / 'inventory.json'
    S.write_once(target, inventory)
    return target


def build(checked, configuration, pins, output):
    checked, configuration, output = Path(checked).resolve(), Path(configuration).resolve(), Path(output).resolve()
    C.require(output.name not in {'.', '..'} and re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._-]{0,95}', output.name),
              'invalid run ID')
    C.require(not output.is_relative_to(checked), 'freeze must be outside checked folder')
    with S.locked(output):
        if (output / 'manifest.json').exists():
            V.validate(output / 'manifest.json')
            return V.digest(output / 'manifest.json')
        config = copy.deepcopy(C.load(configuration))
        S.clean_secrets(config)
        S.runtime_check(config)
        C.require(config.get('live_settings_conflict') is False,
                  'unsupported generation settings must be settled before freeze')
        summary = C.load(checked / 'review-summary.json')
        decisions = C.load(checked / 'label_review/decisions.json')
        C.require(summary['state'] == 'checked-draft' and summary['accepted'] == 96 and
                  summary['unresolved'] == 0 and not summary['issues'], '96 checked accepted labels required')
        questions, labels = V.rows(checked / 'questions.jsonl'), V.rows(checked / 'labels.jsonl')
        C.require(len(decisions) == 96 and set(decisions) == {q['qid'] for q in questions} and
                  all(d['status'] == 'accepted' for d in decisions.values()), 'unaccepted label in checked folder')
        V.check_questions(questions, labels, config['protocol'])
        grouping = C.load(checked / 'source-groups.json')
        C.require(grouping['group_count'] >= 8 and not grouping['issues'], 'fewer than 8 eligible source groups')
        state = output / 'build-state.json'
        if not state.exists():
            S.write_once(state, dict(frozen_at=S.now().split('.')[0] + 'Z'))
        frozen_at = C.load(state)['frozen_at']
        copy_tree(checked, output / 'checked')
        targets = dict(questions=output / 'checked/questions.jsonl', labels=output / 'checked/labels.jsonl')
        for role, path in pins.items():
            targets[role] = copy_inventory(path, output, role)
        for role, name in (('plan', 'PLAN.md'), ('approval_summary', 'APPROVAL.md'),
                           ('schema', 'manifest.schema.json'), ('validator', 'validate_manifest.py')):
            targets[role] = output / 'method' / name
            copy_file(C.HOME / name, targets[role])
        copy_file(C.HOME / 'amendment-AB8.md', output / 'method/amendment-AB8.md')
        config['amendments'] = [C.artifact(output / 'method/amendment-AB8.md', output)]
        from scripts.fp import ab_live as L
        if L.enabled(config):
            copy_file(C.HOME / 'amendment-AB9.md', output / 'method/amendment-AB9.md')
            config['amendments'].append(C.artifact(output / 'method/amendment-AB9.md', output))
        prompts = []
        for lane in V.reviewer_records(config['protocol']):
            for item in [*lane['prompt_files'], lane['output_schema']]:
                source = V.local_file(configuration.parent, item['path'])
                C.require(C.artifact(source, configuration.parent) == item, 'reviewer asset pin mismatch')
                copy_file(source, output / item['path'])
                prompts.append(item)
        for name in ('answer.txt', 'score.txt', 'reconcile.txt', 'grade.schema.json'):
            copy_file(S.ASSETS / name, output / 'ab8' / name)
        config['answer_prompt'] = C.artifact(output / 'ab8/answer.txt', output)
        config['scoring_assets'] = [C.artifact(output / 'ab8' / name, output)
                                    for name in ('score.txt', 'reconcile.txt', 'grade.schema.json')]
        for lane in config['protocol']['reviewers']['answer_reviewers']:
            C.require([V.local_file(output, p['path']).read_bytes() for p in lane['prompt_files']] ==
                      [(S.ASSETS / name).read_bytes() for name in ('score.txt', 'reconcile.txt')],
                      'scorer prompts must be the AB8 frozen prompts in score/reconcile order')
            C.require(V.local_file(output, lane['output_schema']['path']).read_bytes() ==
                      (S.ASSETS / 'grade.schema.json').read_bytes(), 'scorer schema differs from AB8 contract')
        targets['prompts'] = output / 'prompts.json'
        S.write_once(targets['prompts'], dict(files=prompts + [config['answer_prompt'], *config['scoring_assets']]))
        targets['configuration'] = output / 'configuration.json'
        S.write_once(targets['configuration'], config)
        targets['label_review'] = output / 'label-review.json'
        S.write_once(targets['label_review'], dict(files=[C.artifact(p, output) for p in sorted(
            (output / 'checked').rglob('*')) if p.is_file() and p not in targets.values()]))
        implementation = output / 'implementation'
        for path in sorted((C.ROOT / 'scripts/fp').glob('ab_*.py')):
            copy_file(path, implementation / 'scripts/fp' / path.name)
        for path in sorted((C.ROOT / 'scripts/fp').glob('ab_*.mjs')):
            copy_file(path, implementation / 'scripts/fp' / path.name)
        copy_file(C.ROOT / 'scripts/fp/check-answer-benefit.sh', implementation / 'scripts/fp/check-answer-benefit.sh')
        copy_file(C.ROOT / 'scripts/fp/ab_run_study.sh', implementation / 'scripts/fp/ab_run_study.sh')
        dependencies = ['jsonschema', 'attrs', 'jsonschema-specifications', 'referencing', 'rpds-py']
        if L.enabled(config):
            dependencies += ['jinja2', 'regex', 'tiktoken']
        S.write_once(implementation / 'runtime.json', dict(python=config['protocol']['execution']['python_version'],
                     node=subprocess.check_output(['node', '--version'], text=True).strip(),
                     dependencies={name: importlib.metadata.version(name) for name in dependencies}))
        targets['analysis_implementation'] = output / 'analysis-implementation.json'
        S.write_once(targets['analysis_implementation'], dict(files=[C.artifact(p, output) for p in sorted(
            implementation.rglob('*')) if p.is_file()]))
        manifest = dict(schema_version='fp-answer-benefit-manifest/v3', run_id=output.name,
                        phase='pre-results', frozen_at=frozen_at, protocol=config['protocol'],
                        pre_results=dict(answers_generated=False, retrieval_run=False, scores_seen=False))
        approval = dict(approved_by=V.DELEGATED, approved_at=frozen_at,
                        **{role + '_sha256': V.digest(targets[role]) for role in
                           ('plan', 'configuration', 'questions', 'labels')})
        manifest['approval'] = approval
        targets['approval_record'] = output / 'approval-record.json'
        S.write_once(targets['approval_record'], dict(approval=approval, pre_results=manifest['pre_results'],
                     human_confirmation='\n'.join(V.DELEGATION), human_reviewed_freeze=False,
                     decisions='Swift 1.5 Qwen; 0 lookup losses; two reviewers; books only; coordinator approves this exact packet'))
        manifest['files'] = {role: C.artifact(path, output) for role, path in targets.items()}
        # Validate before exposing the final manifest name. Failed builds remain resumable drafts.
        draft = output / 'manifest.draft.json'
        S.write_once(draft, manifest)
        V.validate(draft)
        draft.replace(output / 'manifest.json')
        return V.digest(output / 'manifest.json')


def register(manifest_path, receipt_path, expected):
    manifest, digest, _, _ = S.load_freeze(manifest_path, expected)
    C.require(not Path(receipt_path).resolve().is_relative_to(Path(manifest_path).resolve().parent),
              'registration receipt must be outside freeze')
    C.require(manifest['approval']['approved_by'] == V.DELEGATED, 'this freeze requires delegated approval')
    if Path(receipt_path).exists():
        S.receipt(receipt_path, digest, manifest)
    else:
        S.write_once(receipt_path, dict(manifest_sha256=digest, registered_at=S.now(),
                                      approved_by=V.DELEGATED, human_reviewed_freeze=False))
    return digest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='action', required=True)
    create = sub.add_parser('build')
    create.add_argument('--checked', type=Path, required=True)
    create.add_argument('--configuration', type=Path, required=True)
    create.add_argument('--output', type=Path, required=True)
    for role in ('source_snapshot', 'baseline', 'graph_snapshot', 'gateway_contract'):
        create.add_argument('--' + role.replace('_', '-'), type=Path, required=True)
    reg = sub.add_parser('register')
    reg.add_argument('--manifest', type=Path, required=True)
    reg.add_argument('--receipt', type=Path, required=True)
    reg.add_argument('--expected-sha256', required=True)
    args = parser.parse_args()
    try:
        if args.action == 'build':
            digest = build(args.checked, args.configuration,
                           {role: getattr(args, role) for role in ('source_snapshot', 'baseline', 'graph_snapshot', 'gateway_contract')},
                           args.output)
        else:
            digest = register(args.manifest, args.receipt, args.expected_sha256)
        print('Freeze approved by the coordinator on delegation (2026-10-31).')
        print('manifest_sha256=' + digest)
    except (ValueError, OSError, KeyError, TypeError, ImportError):
        parser.exit(1, 'AB8 freeze refused: invalid, changed or incomplete inputs (no contents echoed).\n')


if __name__ == '__main__':
    main()
