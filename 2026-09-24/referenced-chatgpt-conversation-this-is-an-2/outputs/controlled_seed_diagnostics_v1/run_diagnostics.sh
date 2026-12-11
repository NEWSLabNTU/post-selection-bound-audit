#!/usr/bin/env bash
set -euo pipefail
cd /root/autodl-tmp
export OMP_NUM_THREADS=8
export MKL_NUM_THREADS=8
export CUBLAS_WORKSPACE_CONFIG=:4096:8
workspace=/root/autodl-tmp/controlled_seed_diagnostic_workspace_v1
exec 9>"$workspace/launcher.lock"
flock -n 9 || { printf 'Diagnostic launcher already running.\n' >&2; exit 2; }
trap 'status=$?; printf "%s\n" "$status" > "$workspace/run.exitcode"' EXIT
printf 'RUNNING\n' > "$workspace/run.exitcode"
/root/autodl-tmp/envs/confirmation/bin/python -u -m controlled_seed_diagnostics_v1 run
