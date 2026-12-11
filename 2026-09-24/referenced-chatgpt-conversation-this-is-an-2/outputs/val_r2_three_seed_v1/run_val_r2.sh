#!/usr/bin/env bash
set -euo pipefail
cd /root/autodl-tmp
workspace=/root/autodl-tmp/val_r2_three_seed_workspace_v1
python_bin=/root/autodl-tmp/envs/confirmation/bin/python
test -f "$workspace/contract.json"
mkdir -p "$workspace/logs"
exec 9>"$workspace/launcher.lock"
flock -n 9 || { printf 'An r2 launcher is already running.\n' >&2; exit 3; }
trap 'task_exit=$?; printf "%s\n" "$task_exit" > "$workspace/logs/run.exitcode"' EXIT
printf 'RUNNING\n' > "$workspace/logs/run.exitcode"
export OMP_NUM_THREADS=8 MKL_NUM_THREADS=8 CUBLAS_WORKSPACE_CONFIG=:4096:8
printf 'Stage 1: GPU benchmark and replay gates for three frozen models\n'
printf 'Stage 2: complete exact r2, 4620141 new actions/model; atomic outgoing-pair row resume\n'
printf 'Stage 3: cumulative self headroom, six exact-r2 directions, same96 r1 contrasts\n'
"$python_bin" -u -m val_r2_three_seed_v1 run --workspace "$workspace"
"$python_bin" -u -m val_r2_three_seed_v1 status --workspace "$workspace"
printf 'All checks passed.\n'
