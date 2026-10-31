"""Offline graph build, explicit semantic review, and v1 JSON tool dispatch."""
import argparse
import json
from pathlib import Path

from knowledge_base.evidence import EvidenceReader
from .scope import DEFAULT_SCOPE, REPO
from .store import GraphStore
from .tools import GraphTools


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--catalog', type=Path)
    sub = parser.add_subparsers(dest='command', required=True)
    build = sub.add_parser('build')
    build.add_argument('--scope', type=Path, action='append', help='ordered original, then retry scope')
    build.add_argument('--approved-scope', required=True, action='append')
    build.add_argument('--run', type=Path, action='append')
    build.add_argument('--database', type=Path, default=REPO / 'data/fp/graph/P6y/graph.duckdb')
    build.add_argument('--disposable-worktree', type=Path, help='explicit exact linked root; output may be lost on removal')
    review = sub.add_parser('review')
    review.add_argument('--database', type=Path, required=True)
    review.add_argument('--reviews', type=Path, required=True, help='JSON array of explicit semantic review fields')
    call = sub.add_parser('tool')
    call.add_argument('--database', type=Path, required=True)
    call.add_argument('--request', type=Path, required=True)
    args = parser.parse_args()
    if args.command == 'build':
        from .build import build_runs
        build_runs(args.scope or [DEFAULT_SCOPE], args.approved_scope,
                   args.run or [REPO / 'data/fp/graph/P6y/run'], args.database, catalog=args.catalog,
                   disposable_worktree=args.disposable_worktree)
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
