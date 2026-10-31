"""Offline generation builder: one run, or v3 followed by a frozen quote retry."""
from contextlib import nullcontext
import json
import os
from pathlib import Path

from knowledge_base.evidence import EvidenceReader
from .accept import audit_run
from .retry import REASON, RETRY_CAP, RETRY_COUNT
from .scope import load_scope, sha, verify_profile
from .store import GraphStore, digest, encoded
from .vendor.m3_validator import validate
from .outputs import guard_output


def quote_only(raw, text):
    try:
        errors, quotes = validate(json.loads(raw), text)
    except (ValueError, TypeError, KeyError):
        return False
    return not errors and any(not q['verified'] for q in quotes)


def build_runs(scope_paths, approvals, runs, database, *, catalog=None, reader=None, disposable_worktree=None):
    """All receipts are audited before staging; source runs/databases stay read-only."""
    database = guard_output(database, disposable_worktree=disposable_worktree)
    guard_output(database.with_name(database.name + '.building'), disposable_worktree=disposable_worktree)
    if database.exists():
        raise ValueError('new graph path required; no existing generation is overwritten')
    staging = database.with_name(database.name + '.building')
    if staging.exists():
        raise ValueError('unfinished staging database exists; inspect before removing')
    if not len(scope_paths) == len(approvals) == len(runs) or len(runs) not in (1, 2):
        raise ValueError('one or two ordered scope/approval/run triples required')
    runs = [Path(p) for p in runs]
    scopes = [load_scope(p, h) for p, h in zip(scope_paths, approvals)]
    # Verify the current builder first, then the historical code archive for v3.
    verify_profile(scopes[-1], historical=scopes[-1]['profile_file'] in ('profile-v3.json', 'profile-v4.json'))
    receipts = [audit_run(p, s, h, historical=s['profile_file'] in ('profile-v3.json', 'profile-v4.json'))
                for p, s, h in zip(runs, scopes, approvals)]
    base, latest = scopes[0], scopes[-1]
    if len(scopes) == 1 and latest.get('reextraction'):
        raise ValueError('retry graph requires both original and replacement runs')
    if len(scopes) == 2:
        retry = latest.get('reextraction', {})
        if (base['profile_file'] != 'profile-v3.json' or latest['profile_file'] not in ('profile-v4.json', 'profile-v5.json')
                or retry.get('base_scope_sha256') != approvals[0]
                or retry.get('base_run_sha256') != sha(runs[0] / 'run.json')
                or retry.get('base_tokens_charged') != receipts[0]['tokens_charged']
                or retry.get('original_token_cap') != base['token_cap']
                or base['token_cap'] - receipts[0]['tokens_charged'] != RETRY_CAP
                or latest['token_cap'] != RETRY_CAP or len(latest['units']) != RETRY_COUNT
                or retry.get('reason') != REASON or base['context'] != latest['context']):
            raise ValueError('retry provenance/context/remaining cap differs')
        original = {u['unit_id']: u for u in base['units']}
        if any(original.get(u['unit_id']) != u for u in latest['units']):
            raise ValueError('retry must contain unchanged original frozen units')
        source_ids = {u['source_id'] for u in latest['units']}
        if latest['sources'] != [s for s in base['sources'] if s['source_id'] in source_ids]:
            raise ValueError('retry source identities differ from original scope')
    raws = []
    for directory, receipt in zip(runs, receipts):
        responses = {}
        for row in receipt['units']:
            raw = (directory / row['raw_file']).read_text()
            if digest(raw) != row['raw_sha256']:
                raise ValueError('raw response changed after audit')
            responses[row['unit_id']] = raw
        raws.append(responses)
    with (nullcontext(reader) if reader is not None else EvidenceReader(catalog)) as evidence:
        texts = {}
        for unit in base['units']:
            ev = evidence.read(source_id=unit['source_id'], locator=unit['locator'], revision=unit['source_revision'])
            if ev['source_id'] != unit['source_id'] or ev['content_sha256'] != unit['content_sha256']:
                raise ValueError('scope/catalog evidence differs')
            texts[unit['unit_id']] = ev['content']
        if len(scopes) == 2:
            selected = {uid for uid, raw in raws[0].items() if quote_only(raw, texts[uid])}
            if selected != {u['unit_id'] for u in latest['units']}:
                raise ValueError('retry membership differs from quote-only quarantine')
        database.parent.mkdir(parents=True, exist_ok=True)
        with GraphStore(staging, create=True, snapshot=latest['snapshot'],
                        profile=latest['profile_sha256'], context=latest['context']) as store:
            store.profiles = list(dict.fromkeys(s['profile_sha256'] for s in scopes))
            store.db.execute('INSERT INTO graph_meta VALUES (?,?)', ['profiles', encoded(store.profiles)])
            provenance = [dict(scope_sha256=h, profile_sha256=s['profile_sha256'],
                               run_sha256=sha(p / 'run.json'), tokens_charged=r['tokens_charged'])
                          for h, s, p, r in zip(approvals, scopes, runs, receipts)]
            store.db.execute('INSERT INTO graph_meta VALUES (?,?)', ['build_runs', encoded(provenance)])
            for unit in base['units']:
                store.add_unit(unit, evidence, profile=base['profile_sha256'])
            for scope in scopes:
                if scope is base or scope['scope_id'] != base['scope_id']:
                    store.add_scope(scope['scope_id'], [u['unit_id'] for u in scope['units']])
                for named in scope.get('subscopes', []):
                    store.add_scope(named['scope_id'], named['required_units'])
                for r in scope.get('requirements', []):
                    store.db.execute('INSERT INTO requirements VALUES (?,?,?,?) ON CONFLICT DO NOTHING',
                                     [r['set_id'], r['requirement_id'], r['topic'], r['predicate']])
            for index, (scope, responses) in enumerate(zip(scopes, raws)):
                for unit in scope['units']:
                    store.ingest(unit['unit_id'], responses[unit['unit_id']], evidence,
                                 profile=scope['profile_sha256'], replace_quarantined=index > 0)
        # Exclusive publication also refuses an output created during this build.
        os.link(staging, database)
        staging.unlink()
