"""Offline graph build, explicit semantic review, and v1 JSON tool dispatch."""
import argparse
import json
from pathlib import Path

from knowledge_base.evidence import EvidenceReader
from .scope import DEFAULT_SCOPE, load_scope, verify_profile
from .store import GraphStore
from .tools import GraphTools


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--catalog', type=Path)
    sub = parser.add_subparsers(dest='command', required=True)
    build = sub.add_parser('build')
    build.add_argument('--scope', type=Path, default=DEFAULT_SCOPE)
    build.add_argument('--approved-scope', required=True)
    build.add_argument('--run', type=Path, required=True)
    build.add_argument('--database', type=Path, required=True)
    review = sub.add_parser('review')
    review.add_argument('--database', type=Path, required=True)
    review.add_argument('--reviews', type=Path, required=True, help='JSON array of explicit semantic review fields')
    call = sub.add_parser('tool')
    call.add_argument('--database', type=Path, required=True)
    call.add_argument('--request', type=Path, required=True)
    args = parser.parse_args()
    if args.command == 'build':
        from .accept import audit_run
        scope = load_scope(args.scope, args.approved_scope)
        verify_profile(scope)
        receipt = audit_run(args.run, scope, args.approved_scope)
        if args.database.exists():
            raise ValueError('new graph path required; no existing generation is overwritten')
        # Failed partial builds are never published at the requested path.
        staging = args.database.with_name(args.database.name + '.building')
        if staging.exists():
            raise ValueError('unfinished staging database exists; inspect before removing')
        with EvidenceReader(args.catalog) as reader, GraphStore(staging, create=True, snapshot=scope['snapshot'], profile=scope['profile_sha256'], context=scope['context']) as store:
            for unit in scope['units']:
                store.add_unit(unit, reader)
            store.add_scope(scope['scope_id'], [u['unit_id'] for u in scope['units']])
            for named in scope.get('subscopes', []):
                store.add_scope(named['scope_id'], named['required_units'])
            for row in receipt['units']:
                store.ingest(row['unit_id'], (args.run / row['raw_file']).read_text(), reader)
            for r in scope.get('requirements', []):
                store.db.execute('INSERT INTO requirements VALUES (?,?,?,?)', [r['set_id'],r['requirement_id'],r['topic'],r['predicate']])
        staging.replace(args.database)
        print('Graph built; semantic review remains separate. No pending assertion is trusted.')
    elif args.command == 'review':
        records = json.loads(args.reviews.read_text())
        with GraphStore.writer(args.database) as store:
            for row in records:
                store.review(**row)
        print(f'Recorded {len(records)} semantic reviews.')
    else:
        with EvidenceReader(args.catalog) as reader, GraphStore(args.database) as store:
            print(json.dumps(GraphTools(store, reader).call(json.loads(args.request.read_text())), ensure_ascii=False))


if __name__ == '__main__':
    main()
