#!/usr/bin/env bash
set -Eeuo pipefail
cd /root/autodl-tmp
selector_root=/root/autodl-tmp/skill_future_selector_workspace_v1
selector_python=/root/autodl-tmp/envs/confirmation/bin/python
if [ ! -x "$selector_python" ]; then
  selector_python=/root/autodl-tmp/envs/skillformer/bin/python
fi
test -x "$selector_python"
test -f /root/autodl-tmp/skill_selector_transfer_received_v1/deployment.json
mkdir -p "$selector_root/logs"
exec 9>"$selector_root/run.lock"
flock -n 9 || { printf 'Another selector launcher holds the lock.\n'; exit 3; }
trap 'selector_exit=$?; printf "%s\n" "$selector_exit" > "$selector_root/logs/run.exitcode"' EXIT
printf 'RUNNING\n' > "$selector_root/logs/run.exitcode"
export OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 CUBLAS_WORKSPACE_CONFIG=:4096:8
export PYTHONUNBUFFERED=1
for selector_stage in smoke fit report replay; do
  printf '\nStage: %s\n' "$selector_stage"
  "$selector_python" -u -m skill_future_selector_v1 "$selector_stage"
done
printf '\nSelector GPU stages complete; inspect results and latency before interpretation.\n'
