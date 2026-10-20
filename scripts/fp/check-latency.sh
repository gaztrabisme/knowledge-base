#!/usr/bin/env bash
set -euo pipefail
FP_REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
FP_COMMON_DIR="$(git -C "$FP_REPO_ROOT" rev-parse --path-format=absolute --git-common-dir)"
if [[ -n "${FP_LATENCY_PYTHON:-}" ]]; then
  FP_LATENCY_RUNTIME="$FP_LATENCY_PYTHON"
elif [[ -x "$FP_REPO_ROOT/.venv/bin/python" ]]; then
  FP_LATENCY_RUNTIME="$FP_REPO_ROOT/.venv/bin/python"
elif [[ -x "$(dirname "$FP_COMMON_DIR")/.venv/bin/python" ]]; then
  FP_LATENCY_RUNTIME="$(dirname "$FP_COMMON_DIR")/.venv/bin/python"
else
  FP_LATENCY_RUNTIME=python3
fi
export PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH="$FP_REPO_ROOT${PYTHONPATH:+:$PYTHONPATH}"
exec "$FP_LATENCY_RUNTIME" "$FP_REPO_ROOT/scripts/fp/check_latency.py" "$@"
