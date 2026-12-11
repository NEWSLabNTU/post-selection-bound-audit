#!/usr/bin/env bash
set -Eeuo pipefail
cd /root/autodl-tmp
context_root=/root/autodl-tmp/skill_context_selector_workspace_v2
context_python=/root/autodl-tmp/envs/confirmation/bin/python
if [ ! -x "$context_python" ]; then
  context_python=/root/autodl-tmp/envs/skillformer/bin/python
fi
test -x "$context_python"
test -f /root/autodl-tmp/skill_future_selector_workspace_v1_1/tables/replay_latency.json
mkdir -p "$context_root/logs"
exec 9>"$context_root/logs/run.lock"
flock -n 9 || { printf 'Context selector launcher is already running.\n'; exit 3; }
trap 'context_exit=$?; printf "%s\n" "$context_exit" > "$context_root/logs/run.exitcode"' EXIT
printf 'RUNNING\n' > "$context_root/logs/run.exitcode"
export OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONUNBUFFERED=1
for context_stage in prepare smoke fit report replay check; do
  printf '\nContext selector stage: %s\n' "$context_stage"
  "$context_python" -u -m skill_context_selector_v2 "$context_stage"
done
printf '\nEnhanced selector complete. Inspect actual gains and measured complete-pipeline latency.\n'
