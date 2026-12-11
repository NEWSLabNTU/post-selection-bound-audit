#!/usr/bin/env bash
set -euo pipefail
export OMP_NUM_THREADS=8
export MKL_NUM_THREADS=8
export CUBLAS_WORKSPACE_CONFIG=:4096:8
cd /root/autodl-tmp
python_bin=/root/autodl-tmp/envs/confirmation/bin/python
workspace=/root/autodl-tmp/controlled_seed_workspace_v1_1
mkdir -p "$workspace/logs"
exec 9>"$workspace/logs/two_seeds.lock"
flock -n 9 || { printf 'Another two-seed launcher is already running.\n' >&2; exit 2; }
trap 'status=$?; printf "%s\n" "$status" > "$workspace/logs/run.exitcode"' EXIT
printf 'RUNNING\n' > "$workspace/logs/run.exitcode"
"$python_bin" -u -m controlled_seed_training_v1_1 train --seed 20261003
"$python_bin" -u -m controlled_seed_training_v1_1 train --seed 20261004
"$python_bin" -u -m controlled_seed_training_v1_1 status
