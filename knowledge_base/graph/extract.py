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


def execute(prompt, text, profile):
    """M6C command/parser, pinned executable/model and bounded single-turn envelope."""
    binary = shutil.which('claude')
    if binary is None or sha(Path(binary).resolve()) != profile['cli_sha256']:
        raise ValueError('Haiku CLI executable changed; freeze and approve a new profile')
    with tempfile.TemporaryDirectory(prefix='fp-graph-') as workspace:
        argv, stdin = m6c_adapter.command('haiku', prompt, text, Path(workspace), binary=binary)
        argv[argv.index('--model') + 1] = profile['model_id']
        env = os.environ.copy()
        env.update(profile['transport_environment'])
        # Never log env, exception repr, stderr or authentication material.
        try:
            proc = subprocess.run(argv, input=stdin, text=True, capture_output=True, cwd=workspace,
                                  env=env, timeout=profile['timeout_seconds'])
        except subprocess.TimeoutExpired:
            return dict(raw_output='', tokens_in=None, tokens_out=None, model_reported=None, transport_status='timeout')
        parsed = m6c_adapter.parse('haiku', proc.stdout, proc.stderr, proc.returncode)
        result = {k: parsed[k] for k in ('raw_output','tokens_in','tokens_out','model_reported','transport_status')}
        # Preserve the provider's accounting fields separately from our totals.
        usage = parsed['usage_reported'] or {}
        result['provider_record'] = dict(model=parsed['model_reported'], usage={
            k:usage.get(k,0) if k.startswith('cache_') else usage.get(k)
            for k in ('input_tokens','cache_creation_input_tokens','cache_read_input_tokens','output_tokens')})
        return result


def run(scope_path, approved_scope, output, reader, *, executor=execute):
    """One durable admission reservation at a time; no hidden restart/retry requests.

    A crash after reservation leaves that unit unresolved and halts resume. Missing
    usage conservatively consumes the full reserve and stops. Exceeding the
    declared envelope is an acceptance failure, never a silent cap increase.
    """
    if not approved_scope:
        raise ValueError('--approved-scope is required')
    scope = load_scope(scope_path, approved_scope)
    profile = verify_profile(scope)
    # Reopen every original before creating a job or sending even the first unit.
    texts = {}
    for u in scope['units']:
        ev = reader.read(source_id=u['source_id'], locator=u['locator'], revision=u['source_revision'])
        if ev['source_id'] != u['source_id'] or ev['content_sha256'] != u['content_sha256']:
            raise ValueError('scope/catalog evidence differs')
        texts[u['unit_id']] = ev['content']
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
        prompt = (PACKAGE / 'vendor/prompt.txt').read_text()
        reserve = profile['per_request_reserve']
        for u in scope['units']:
            if u['unit_id'] in finished:
                continue
            if sha(scope_path) != approved_scope:
                raise ValueError('scope changed during job')
            verify_profile(scope)
            if receipt['tokens_charged'] + reserve > scope['token_cap']:
                receipt['state'] = 'token-cap-stop'
                break
            row = dict(unit_id=u['unit_id'], status='reserved', tokens_reserved=reserve,
                       tokens_in=None, tokens_out=None, tokens_charged=reserve, usage_unknown=True)
            receipt['units'].append(row)
            receipt['tokens_charged'] += reserve
            persist(receipt_path, receipt)  # Durable before the external effect.
            result = executor(prompt, texts[u['unit_id']], profile)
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
                       model_reported=result['model_reported'], transport_status=result['transport_status'])
            if not known or charged > reserve or receipt['tokens_charged'] > scope['token_cap'] or result['transport_status'] or result['model_reported'] != profile['model_id']:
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
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--catalog', type=Path)
    args = parser.parse_args()
    # Approval preflight must not depend on reader availability.
    load_scope(args.scope, args.approved_scope)
    with EvidenceReader(args.catalog) as reader:
        receipt = run(args.scope, args.approved_scope, args.output, reader)
    print(canonical({k: receipt[k] for k in ('state','tokens_charged','token_cap')}))
    return 0 if receipt['state'] == 'complete' else 2


if __name__ == '__main__':
    raise SystemExit(main())
