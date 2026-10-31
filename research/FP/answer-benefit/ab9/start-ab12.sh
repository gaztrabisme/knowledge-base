#!/usr/bin/env bash
set -euo pipefail
source "$(dirname "$0")/common.sh"
compose() { docker compose -f "$ROOT/compose.yaml" -f "$ROOT/compose.ab12.yaml" "$@"; }
case ${1:-} in
  --no-gpu) override=compose.cpu.yaml ;;
  --gpu-window)
    nvidia-smi --query-gpu=memory.used,gpu_name --format=csv,noheader
    [[ -z $(nvidia-smi --query-compute-apps=pid --format=csv,noheader) ]] || die 'GPU has compute tenants; wait for the agreed window'
    used=$(nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits)
    [[ "$used" =~ ^[0-9]+$ && "$used" -lt 512 ]] || die 'GPU is not free'
    [[ -f "$PACK_DIR/ready.json" ]] || die 'CPU preparation is incomplete'
    override=compose.gpu.yaml
    ;;
  *) die 'Usage: start.sh --no-gpu (probe) | --gpu-window (agreed GPU window only)' ;;
esac
# Recreating namespaces is deliberate: stale policies and old readiness markers are never reused.
if docker inspect pi-mind-s1-engine >/dev/null 2>&1; then
  die 'S1 containers already exist; use status.sh and stop.sh first'
fi
mkdir -p state "$PACK_DIR" "$MTP_DIR" "$MODEL_DIR"
chmod 700 state
[[ -s "$HOME/.config/strata/api_key" ]] || die 'Existing API key is missing'
install -m 444 "$HOME/.config/strata/api_key" "$KEY_FILE"
# Freeze actual image IDs after a completed build; tags are not runtime update channels.
ENGINE_IMAGE=$(docker image inspect pi-mind-strata:runtime-s1 --format '{{.Id}}')
RELAY_IMAGE=$(docker image inspect pi-mind-relay:s1 --format '{{.Id}}')
export ENGINE_IMAGE RELAY_IMAGE
printf 'export ENGINE_IMAGE=%q\nexport RELAY_IMAGE=%q\n' "$ENGINE_IMAGE" "$RELAY_IMAGE" >state/images.env
[[ "$override" != compose.gpu.yaml ]] || python3 verify-ready.py
compose --profile policy down --volumes --remove-orphans
failed=1
cleanup() {
  [[ "$failed" == 0 ]] && return
  # A failed policy installation may leave an attached container PAUSED.
  # Graceful stop would resume a SIGTERM handler without a complete policy.
  # Kill only these project-owned tasks with SIGKILL before any normal teardown.
  for role in engine relay; do
    if [[ $(docker inspect "pi-mind-s1-$role" --format '{{.State.Running}}' 2>/dev/null) == true ]]; then
      docker kill --signal KILL "pi-mind-s1-$role" || return 1
    fi
  done
  compose --profile policy down --volumes --remove-orphans
}
trap cleanup EXIT
compose -f "$override" create engine relay
# Docker 29.4.1 permits endpoint removal while CREATED and endpoint attachment
# while PAUSED. Every instruction before policy installation executes disconnected.
docker network disconnect pi-mind-s1-isolated pi-mind-s1-engine
docker network disconnect pi-mind-s1-isolated pi-mind-s1-relay
docker network disconnect pi-mind-s1-ingress pi-mind-s1-relay
for role in engine relay; do
  [[ $(docker inspect "pi-mind-s1-$role" --format '{{len .NetworkSettings.Networks}}') == 0 ]] || die 'First start must be disconnected'
  docker start "pi-mind-s1-$role"
  docker pause "pi-mind-s1-$role"
done
docker network connect --ip 172.30.90.2 pi-mind-s1-isolated pi-mind-s1-engine
docker network connect --ip 172.30.90.3 pi-mind-s1-isolated pi-mind-s1-relay
docker network connect --ip 172.30.91.2 pi-mind-s1-ingress pi-mind-s1-relay
compose --profile policy run --rm --no-deps engine-policy
compose --profile policy run --rm --no-deps relay-policy
docker unpause pi-mind-s1-engine
docker unpause pi-mind-s1-relay
printf '%s\n' "$override" >state/mode
failed=0
printf 'S1 stack started on LAN/Tailscale :8090 (%s). Daily :8080/:8081 untouched.\n' "$override"
