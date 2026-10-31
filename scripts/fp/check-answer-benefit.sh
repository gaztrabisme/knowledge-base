#!/usr/bin/env bash
set -euo pipefail
FP_AB8_ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../.." && pwd)"
exec python3 "$FP_AB8_ROOT/scripts/fp/ab_check.py" "$@"
