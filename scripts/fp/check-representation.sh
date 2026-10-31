#!/usr/bin/env bash
set -euo pipefail
FP_REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
export PYTHONDONTWRITEBYTECODE=1
export PYTHONUNBUFFERED=1
FP_MAIN_ROOT="${FP_MAIN_CHECKOUT:-/Users/GaryT/Documents/Work/tools/knowledge-base}"
FP_CHECK_PYTHON="${FP_PYTHON:-$FP_MAIN_ROOT/.venv/bin/python}"
if [[ ! -x "$FP_CHECK_PYTHON" ]]; then FP_CHECK_PYTHON="${FP_PYTHON:-python3}"; fi
exec "$FP_CHECK_PYTHON" "$FP_REPO_ROOT/scripts/fp/check_representation.py" "$@"
