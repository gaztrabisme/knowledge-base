#!/usr/bin/env bash
# Coordinator-only live driver. The build unit never invokes this against a model.
set -euo pipefail
cd "$(dirname "$0")/../.."
packet= private= checked= freeze= run= model_url= model_key= prepare_args=
until=20:50
start_gateway=--start-gateway
while [[ $# -gt 0 ]]; do
  case "$1" in
    --packet) packet=$2; shift 2 ;;
    --private) private=$2; shift 2 ;;
    --checked) checked=$2; shift 2 ;;
    --freeze) freeze=$2; shift 2 ;;
    --run) run=$2; shift 2 ;;
    --model-url) model_url=$2; shift 2 ;;
    --model-key-file) model_key=$2; shift 2 ;;
    --prepare-args) prepare_args=$2; shift 2 ;;
    --until) until=$2; shift 2 ;;
    --connect-gateway) start_gateway=; shift ;;
    *) printf 'Unknown AB9 driver option: %s\n' "$1" >&2; exit 2 ;;
  esac
done
for required in packet private checked freeze run model_url model_key; do
  [[ -n ${!required} ]] || { printf 'Missing AB9 driver setting: %s\n' "$required" >&2; exit 2; }
done
if [[ ! -f "$packet/prepared.json" ]]; then
  [[ -n "$prepare_args" ]] || { printf 'Preparation argument JSON is required for first run.\n' >&2; exit 2; }
  python3 - "$prepare_args" <<'PY'
import json, subprocess, sys
args = json.load(open(sys.argv[1]))
assert isinstance(args, list) and all(isinstance(a, str) for a in args)
subprocess.run([sys.executable, 'scripts/fp/ab_prepare.py', *args], check=True)
PY
fi
python3 scripts/fp/ab_freeze.py build --checked "$checked" --configuration "$packet/configuration.json" \
  --source-snapshot "$packet/source_snapshot/inventory.json" --baseline "$packet/baseline/inventory.json" \
  --graph-snapshot "$packet/graph_snapshot/inventory.json" --gateway-contract "$packet/gateway_contract/inventory.json" \
  --output "$freeze"
manifest="$freeze/manifest.json"
digest=$(python3 - "$manifest" <<'PY'
import hashlib, pathlib, sys
print(hashlib.sha256(pathlib.Path(sys.argv[1]).read_bytes()).hexdigest())
PY
)
python3 scripts/fp/ab_freeze.py register --manifest "$manifest" --expected-sha256 "$digest" --receipt "$run/registration.json"
python3 research/FP/answer-benefit/validate_manifest.py "$manifest" --expected-sha256 "$digest"
if [[ ! -f "$run/answers/answers-complete.json" ]]; then
  gateway_options=()
  [[ -z "$start_gateway" ]] || gateway_options+=("$start_gateway")
  python3 scripts/fp/ab_answers.py --manifest "$manifest" --expected-sha256 "$digest" \
    --receipt "$run/registration.json" --output "$run/answers" --model-url "$model_url" \
    --model-key-file "$model_key" --gateway-bindings "$private/bindings.json" --until "$until" "${gateway_options[@]}"
fi
if [[ ! -f "$run/answers/answers-complete.json" ]]; then
  printf 'Daytime answer session paused. Run the same driver command in the next agreed window.\n'
  exit 0
fi
python3 scripts/fp/ab_audit.py --manifest "$manifest" --expected-sha256 "$digest" --answers "$run/answers" \
  --database "$private/authority/reads.sqlite" --admission "$run/answers/admission.json"
python3 scripts/fp/ab_score.py --manifest "$manifest" --expected-sha256 "$digest" --receipt "$run/registration.json" \
  --answers "$run/answers" --output "$run/scoring" --max-tokens 32000000 --call-ceiling 120000
if [[ ! -f "$run/scoring/seal.json" ]]; then
  python3 scripts/fp/ab_score.py --manifest "$manifest" --expected-sha256 "$digest" --receipt "$run/registration.json" \
    --answers "$run/answers" --output "$run/scoring" --max-tokens 32000000 --call-ceiling 120000 --execute
fi
python3 scripts/fp/ab_analysis.py --manifest "$manifest" --expected-sha256 "$digest" --receipt "$run/registration.json" \
  --answers "$run/answers" --scoring "$run/scoring" --output "$run/result.json"
bash scripts/fp/check-answer-benefit.sh --manifest "$manifest" --expected-sha256 "$digest" --receipt "$run/registration.json" \
  --answers "$run/answers" --scoring "$run/scoring" --result "$run/result.json"
