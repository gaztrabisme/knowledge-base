#!/usr/bin/env bash
set -euo pipefail
FP_GRAPH_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$FP_GRAPH_ROOT"
export PYTHONDONTWRITEBYTECODE=1
# Defaults: P6y scope + recorded approval, data/fp/graph/P6y/{run,graph.duckdb,c078-live/fixtures.json}.
# Historical repeated --scope/--approved-scope/--run triples remain paired by position.
exec "${FP_GRAPH_PYTHON:-${FP_PYTHON:-python3}}" -B -m knowledge_base.graph.accept "$@"
