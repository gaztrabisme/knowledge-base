"""Prepare the P6p quote-only retry from a read-only graph and audited receipts."""
import argparse
import json
from pathlib import Path

import duckdb

from .accept import audit_run
from .scope import PACKAGE, REPO, load_scope, sha, verify_profile

REASON = ['non-exact quotation']
RETRY_CAP = 2_155_532
RETRY_COUNT = 188


def recorded_path(path):
    path = Path(path).resolve()
    return str(path.relative_to(REPO)) if path.is_relative_to(REPO) else str(path)


def prepare_selection(database, base_scope, approved_scope, base_run):
    """Exact error-array equality deliberately excludes mixed endpoint failures."""
    base = load_scope(base_scope, approved_scope)
    if base['profile_file'] != 'profile-v3.json':
        raise ValueError('P6p requires the original v3 scope')
    verify_profile(base, historical=True)
    receipt = audit_run(base_run, base, approved_scope, historical=True)
    if base['token_cap'] - receipt['tokens_charged'] != RETRY_CAP:
        raise ValueError('remaining original approval must equal 2,155,532 tokens')
    with duckdb.connect(str(database), read_only=True) as db:
        meta = dict(db.execute('SELECT key,value FROM graph_meta').fetchall())
        if (meta['profile'] != base['profile_sha256'] or meta['snapshot'] != base['snapshot']
                or json.loads(meta['context']) != base['context']):
            raise ValueError('base graph generation differs from approved scope')
        stored = {u: (status, json.loads(errors), raw, profile) for u, status, errors, raw, profile
                  in db.execute('SELECT unit_id,status,errors,raw_output,profile FROM extractions').fetchall()}
        if (db.execute('SELECT count(*) FROM extractions').fetchone()[0] != len(stored)
                or set(stored) != {u['unit_id'] for u in base['units']}):
            raise ValueError('base graph must contain exactly one extraction per original unit')
        actual = db.execute('SELECT unit_id,source_id,source_revision,content_sha256 FROM units ORDER BY unit_id').fetchall()
        expected = sorted(tuple(u[k] for k in ('unit_id','source_id','source_revision','content_sha256')) for u in base['units'])
        if actual != expected:
            raise ValueError('base graph units differ from approved scope')
        for row in receipt['units']:
            raw = (Path(base_run) / row['raw_file']).read_text()
            if stored[row['unit_id']][2:] != (raw, base['profile_sha256']):
                raise ValueError('base graph extraction differs from audited receipt')
    units = [u for u in base['units'] if stored[u['unit_id']][:2] == ('quarantined', REASON)]
    if len(units) != RETRY_COUNT:
        raise ValueError('expected exactly 188 quote-only quarantined units')
    source_ids = {u['source_id'] for u in units}
    profile_hash = sha(PACKAGE / 'profile-v5.json')
    return dict(scope_id='fp-P6q/quote-strict-v5', snapshot='fp-P6q/v5', context=base['context'],
                profile_file='profile-v5.json', approved_token_cap=RETRY_CAP,
                sources=[s for s in base['sources'] if s['source_id'] in source_ids], units=units,
                subscopes=[], requirements=[],
                reextraction=dict(reason=REASON, selection_rule='status == quarantined AND errors == [non-exact quotation]',
                    base_scope=recorded_path(base_scope), base_scope_sha256=approved_scope,
                    base_run=recorded_path(base_run), base_run_sha256=sha(Path(base_run) / 'run.json'),
                    base_database=recorded_path(database), base_database_sha256=sha(database),
                    base_tokens_charged=receipt['tokens_charged'], original_token_cap=base['token_cap']),
                transport_bound_review=dict(reviewer="coordinator on Gary's delegation",
                    evidence_record=base['transport_bound_review']['evidence_record'],
                    profile_sha256=profile_hash, invocation_bound_verified=True,
                    max_dispatches_per_invocation=2, single_request_bound_verified=False,
                    per_unit_input_bound_verified=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--database', type=Path, required=True)
    parser.add_argument('--scope', type=Path, required=True)
    parser.add_argument('--approved-scope', required=True)
    parser.add_argument('--run', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    selection = prepare_selection(args.database, args.scope, args.approved_scope, args.run)
    # Exclusive creation: a new selection must never silently replace frozen input.
    with args.output.open('x') as stream:
        stream.write(json.dumps(selection, indent=2, ensure_ascii=False) + '\n')
    print(f"Selected {len(selection['units'])} units; cap {RETRY_CAP}; SHA-256 {sha(args.output)}")


if __name__ == '__main__':
    main()
