#!/usr/bin/env bash
set -euo pipefail
FP_GRAPH_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$FP_GRAPH_ROOT"
export PYTHONDONTWRITEBYTECODE=1
exec "${FP_GRAPH_PYTHON:-${FP_PYTHON:-python3}}" -B -m knowledge_base.graph.accept "$@"
