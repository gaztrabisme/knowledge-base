"""Coordinator-only bounded Haiku job. Importing is inert; approval precedes execution."""
import argparse
import fcntl
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

from .scope import DEFAULT_SCOPE, PACKAGE, canonical, load_scope, sha, verify_profile
from .vendor import m6c_adapter
from .transport import DISPATCH_BASIS, DispatchRelay, input_admission, invocation_reserve
from .outputs import guard_output


def persist(path, value):
    tmp = path.with_suffix('.tmp')
    with tmp.open('w') as stream:
        json.dump(value, stream, indent=2, ensure_ascii=False, allow_nan=False)
        stream.write('\n')
        stream.flush()
        os.fsync(stream.fileno())
    tmp.replace(path)
    fd = os.open(path.parent, os.O_RDONLY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def execute(prompt, text, profile, *, record_dispatches=None):
    """Pre-check, then one loopback relay for all requests from this CLI."""
    admission = input_admission(prompt, text)
    if not admission['admitted']:
        return dict(raw_output='', tokens_in=0, tokens_out=0, model_reported=None,
                    transport_status='input_bound_rejected', dispatches_observed=0,
                    dispatch_count_basis='adapter pre-check: CLI not started',
                    provider_record=dict(model=None, usage=dict(input_tokens=0, output_tokens=0,
                        cache_creation_input_tokens=0, cache_read_input_tokens=0),
                        input_admission=admission, dispatches_observed=0, dispatches=[],
                        dispatch_count_basis='adapter pre-check: CLI not started'))
    binary = shutil.which('claude')
    if binary is None or sha(Path(binary).resolve()) != profile['cli_sha256']:
        raise ValueError('Haiku CLI executable changed; freeze and approve a new profile')
    if any(k.startswith('CLAUDE_CODE_USE_') and v not in ('', '0', 'false')
           for k, v in os.environ.items()):
        raise ValueError('alternate provider could bypass the invocation relay')
    with tempfile.TemporaryDirectory(prefix='fp-graph-') as workspace:
        argv, stdin = m6c_adapter.command('haiku', prompt, text, Path(workspace), binary=binary)
        argv[argv.index('--model') + 1] = profile['model_id']
        env = os.environ.copy()
        env.update(profile['transport_environment'])
        upstream = env.get('ANTHROPIC_BASE_URL') or 'https://api.anthropic.com'
        # Never log env, exception repr, stderr or authentication material.
        parsed, turns = {}, None
        with DispatchRelay(upstream, record=record_dispatches,
                           input_limit=admission['input_upper_bound'], timeout=profile['timeout_seconds']) as relay:
            env['ANTHROPIC_BASE_URL'] = relay.url
            try:
                proc = subprocess.run(argv, input=stdin, text=True, capture_output=True, cwd=workspace,
                                      env=env, timeout=profile['timeout_seconds'])
            except subprocess.TimeoutExpired:
                result = dict(raw_output='', tokens_in=None, tokens_out=None, model_reported=None,
                              transport_status='timeout')
            else:
                parsed = m6c_adapter.parse('haiku', proc.stdout, proc.stderr, proc.returncode)
                result = {k: parsed[k] for k in ('raw_output','tokens_in','tokens_out','model_reported','transport_status')}
                turns = parsed['num_turns']
                # Preserve all M6C errors except its obsolete >1-turn policy.
                if turns == 2 and parsed['transport_status'] == 'transport_error' and not parsed['errors'] and proc.returncode == 0 and parsed['terminal'] and not parsed['tool_activity']:
                    result['transport_status'] = None
        dispatches = relay.dispatches
        result.update(dispatches_observed=dispatches, dispatch_count_basis=DISPATCH_BASIS)
        if relay.failure:
            result['transport_status'] = relay.failure
        elif dispatches == 0 or (not result['transport_status'] and turns != dispatches):
            result['transport_status'] = 'dispatch_count_mismatch'
        # Preserve the provider's accounting fields separately from our totals.
        usage = parsed.get('usage_reported') or {}
        result['provider_record'] = dict(model=result['model_reported'], usage={
            k:usage.get(k,0) if k.startswith('cache_') else usage.get(k)
            for k in ('input_tokens','cache_creation_input_tokens','cache_read_input_tokens','output_tokens')},
            input_admission=admission, dispatches_observed=dispatches,
            dispatch_count_basis=DISPATCH_BASIS, cli_num_turns=turns,
            dispatches=relay.records)
        # An error can leave partial aggregates from an earlier successful turn,
        # even with a reported model. An interrupted dispatch has unknown usage.
        if result['transport_status']:
            result['tokens_in'] = result['tokens_out'] = None
        return result


def preflight(scope_path, approved_scope, output, reader, *, disposable_worktree=None):
    """No output or model call: validate approval, profile and every original."""
    guard_output(output, disposable_worktree=disposable_worktree)
    if not approved_scope:
        raise ValueError('--approved-scope is required')
    scope = load_scope(scope_path, approved_scope)
    profile = verify_profile(scope)
    prompt = (PACKAGE / profile['prompt_file']).read_text()
    # Reopen every original before creating a job or sending even the first unit.
    texts = {}
    for u in scope['units']:
        ev = reader.read(source_id=u['source_id'], locator=u['locator'], revision=u['source_revision'])
        if ev['source_id'] != u['source_id'] or ev['content_sha256'] != u['content_sha256']:
            raise ValueError('scope/catalog evidence differs')
        texts[u['unit_id']] = ev['content']
        if input_admission(prompt, ev['content']) != scope['input_admissions'][u['unit_id']]:
            raise ValueError('frozen per-unit input admission differs from original')
    return scope, profile, prompt, texts


def run(scope_path, approved_scope, output, reader, *, executor=None, disposable_worktree=None):
    """Durable per-unit reservations; unresolved effects never automatically retry."""
    scope, profile, prompt, texts = preflight(scope_path, approved_scope, output, reader,
                                            disposable_worktree=disposable_worktree)
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    with (output / '.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        receipt_path = output / 'run.json'
        if receipt_path.exists():
            receipt = json.loads(receipt_path.read_text())
            if receipt['approved_scope_sha256'] != approved_scope or receipt['profile_sha256'] != scope['profile_sha256']:
                raise ValueError('run belongs to another scope/profile')
            if any(r['status'] == 'reserved' or r.get('usage_unknown') for r in receipt['units']):
                raise ValueError('unresolved request reservation; coordinator reconciliation required, no automatic retry')
            from .accept import audit_run
            audit_run(output, scope, approved_scope, allow_incomplete=True)
            if receipt['state'] == 'complete':
                return receipt
            if receipt['state'] != 'running':
                raise ValueError('stopped run cannot resume; freeze a separately approved job')
        else:
            receipt = dict(schema_version='fp-graph-run/v1', state='running', approved_scope_sha256=approved_scope,
                           profile_sha256=scope['profile_sha256'], token_cap=scope['token_cap'], tokens_charged=0, units=[])
            persist(receipt_path, receipt)
        finished = {r['unit_id'] for r in receipt['units']}
        for u in scope['units']:
            if u['unit_id'] in finished:
                continue
            if sha(scope_path) != approved_scope:
                raise ValueError('scope changed during job')
            verify_profile(scope)
            admission = scope['input_admissions'][u['unit_id']]
            reserve = invocation_reserve(profile, admission)
            if receipt['tokens_charged'] + reserve > scope['token_cap']:
                receipt['state'] = 'token-cap-stop'
                break
            row = dict(unit_id=u['unit_id'], status='reserved', tokens_reserved=reserve,
                       input_admission=admission,
                       tokens_in=None, tokens_out=None, tokens_charged=reserve, usage_unknown=True,
                       dispatches_observed=None, dispatches=[])
            receipt['units'].append(row)
            receipt['tokens_charged'] += reserve
            persist(receipt_path, receipt)  # Durable before the external effect.
            def record_dispatches(records):
                row['dispatches'] = records
                persist(receipt_path, receipt)  # Durable before each upstream effect.

            result = (executor(prompt, texts[u['unit_id']], profile) if executor else
                      execute(prompt, texts[u['unit_id']], profile, record_dispatches=record_dispatches))
            raw_path = output / ('raw-' + str(len(receipt['units'])) + '.txt')
            with raw_path.open('x') as stream:
                stream.write(result['raw_output'])
                stream.flush()
                os.fsync(stream.fileno())
            known = all(type(result[k]) is int and result[k] >= 0 for k in ('tokens_in','tokens_out'))
            provider_path = output / ('usage-' + str(len(receipt['units'])) + '.json')
            persist(provider_path, result.get('provider_record', {}))
            charged = result['tokens_in'] + result['tokens_out'] if known else reserve
            receipt['tokens_charged'] += charged - reserve
            row.update(status='returned', tokens_in=result['tokens_in'], tokens_out=result['tokens_out'],
                       tokens_charged=charged, usage_unknown=not known, raw_file=raw_path.name,
                       raw_sha256=sha(raw_path), provider_file=provider_path.name, provider_sha256=sha(provider_path),
                       model_reported=result['model_reported'], transport_status=result['transport_status'],
                       dispatches_observed=result.get('dispatches_observed'),
                       dispatches=result.get('provider_record', {}).get('dispatches', []),
                       dispatch_count_basis=result.get('dispatch_count_basis'))
            count = row['dispatches_observed']
            count_ok = type(count) is int and 1 <= count <= profile['max_dispatches_per_invocation']
            envelope_ok = known and count_ok and result['tokens_in'] <= count * admission['input_upper_bound'] and result['tokens_out'] <= count * profile['per_request_output_limit']
            if not known or not count_ok or not envelope_ok or charged > reserve or receipt['tokens_charged'] > scope['token_cap'] or result['transport_status'] or result['model_reported'] != profile['model_id']:
                receipt['state'] = 'usage-or-transport-stop'
                persist(receipt_path, receipt)
                break
            persist(receipt_path, receipt)
        else:
            receipt['state'] = 'complete'
        persist(receipt_path, receipt)
        return receipt


def main():
    from knowledge_base.evidence import EvidenceReader
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--scope', type=Path, default=DEFAULT_SCOPE)
    parser.add_argument('--approved-scope', required=True)
    parser.add_argument('--output', type=Path, default=PACKAGE.parents[1] / 'data/fp/graph/P6y/run')
    parser.add_argument('--disposable-worktree', type=Path, help='explicit exact linked root; output may be lost on removal')
    parser.add_argument('--dry-run', action='store_true', help='validate every original and admission; no output or model call')
    parser.add_argument('--catalog', type=Path)
    args = parser.parse_args()
    # Approval preflight must not depend on reader availability.
    load_scope(args.scope, args.approved_scope)
    with EvidenceReader(args.catalog) as reader:
        if args.dry_run:
            scope, profile, _, _ = preflight(args.scope, args.approved_scope, args.output, reader,
                                            disposable_worktree=args.disposable_worktree)
            binary = shutil.which('claude')
            if binary is None or sha(Path(binary).resolve()) != profile['cli_sha256']:
                raise ValueError('Haiku CLI executable changed; select the exact v5-pinned binary before extraction')
            print(canonical(dict(state='dry-run', scope_sha256=args.approved_scope,
                                 output=str(args.output.resolve()), units=len(scope['units']),
                                 profile=profile['schema_version'], token_cap=scope['token_cap'],
                                 cli_sha256=profile['cli_sha256'], model_calls=0)))
            return 0
        receipt = run(args.scope, args.approved_scope, args.output, reader,
                      disposable_worktree=args.disposable_worktree)
    print(canonical({k: receipt[k] for k in ('state','tokens_charged','token_cap')}))
    return 0 if receipt['state'] == 'complete' else 2


if __name__ == '__main__':
    raise SystemExit(main())
