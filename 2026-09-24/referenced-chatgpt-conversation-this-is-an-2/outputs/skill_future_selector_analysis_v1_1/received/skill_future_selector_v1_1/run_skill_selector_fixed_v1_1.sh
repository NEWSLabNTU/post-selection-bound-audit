#!/usr/bin/env bash
set -Eeuo pipefail
cd /root/autodl-tmp
fixed_root=/root/autodl-tmp/skill_future_selector_workspace_v1_1
fixed_python=/root/autodl-tmp/envs/confirmation/bin/python
if [ ! -x "$fixed_python" ]; then
  fixed_python=/root/autodl-tmp/envs/skillformer/bin/python
fi
test -x "$fixed_python"
test -f /root/autodl-tmp/skill_selector_ego_velocity_patch_v1_1.json
mkdir -p "$fixed_root/logs"
exec 9>"$fixed_root/logs/run.lock"
flock -n 9 || { printf 'Fixed selector launcher already running.\n'; exit 3; }
trap 'fixed_exit=$?; printf "%s\n" "$fixed_exit" > "$fixed_root/logs/run.exitcode"' EXIT
printf 'RUNNING\n' > "$fixed_root/logs/run.exitcode"
export OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 CUBLAS_WORKSPACE_CONFIG=:4096:8
export PYTHONUNBUFFERED=1
for fixed_stage in repair smoke fit report replay; do
  printf '\nFixed v1_1 stage: %s\n' "$fixed_stage"
  "$fixed_python" -u -m skill_future_selector_v1_1 "$fixed_stage"
done
printf '\nFixed full pilot complete; old v1 remains available for comparison.\n'
