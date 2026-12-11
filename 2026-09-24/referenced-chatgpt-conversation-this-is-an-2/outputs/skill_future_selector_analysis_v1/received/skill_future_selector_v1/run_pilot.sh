#!/usr/bin/env bash
set -Eeuo pipefail
cd /root/autodl-tmp
pilot_python=/root/autodl-tmp/envs/confirmation/bin/python
pilot_root=/root/autodl-tmp/skill_future_selector_workspace_v1
mkdir -p "$pilot_root/logs"
exec 9>"$pilot_root/run.lock"
flock -n 9 || { echo 'Another pilot process holds the lock; no second job started.'; exit 3; }
trap 'pilot_exit=$?; printf "%s\n" "$pilot_exit" > "$pilot_root/logs/run.exitcode"' EXIT
printf 'RUNNING\n' > "$pilot_root/logs/run.exitcode"
export OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 CUBLAS_WORKSPACE_CONFIG=:4096:8
export PYTHONUNBUFFERED=1
for pilot_stage in prepare smoke fit report replay; do
  printf '\nStage: %s\n' "$pilot_stage"
  "$pilot_python" -u -m skill_future_selector_v1 "$pilot_stage"
done
printf '\nPilot finished: check summary.json and replay_latency.json. No r2 job started.\n'
