#!/usr/bin/env bash
set -euo pipefail
cd /root/autodl-tmp
export OMP_NUM_THREADS=8 MKL_NUM_THREADS=8 CUBLAS_WORKSPACE_CONFIG=:4096:8
python_bin=/root/autodl-tmp/envs/confirmation/bin/python
workspace=/root/autodl-tmp/new_log_seed_workspace_v1
exec 9>"$workspace/pipeline.lock"
flock -n 9 || { printf 'Pipeline already running.\n' >&2; exit 2; }
trap 'status=$?; printf "%s\n" "$status" > "$workspace/run.exitcode"' EXIT
printf 'RUNNING\n' > "$workspace/run.exitcode"
printf 'Stage 1/2: exhaust unused parents, native eligibility, freeze panel\n'
"$python_bin" -u -m new_log_seed_confirmation_v1 extract
printf 'Stage 2/2: cross-server replay, three full r1 models, six directions\n'
"$python_bin" -u -m new_log_seed_confirmation_v1 run
"$python_bin" -u -m new_log_seed_confirmation_v1 status
