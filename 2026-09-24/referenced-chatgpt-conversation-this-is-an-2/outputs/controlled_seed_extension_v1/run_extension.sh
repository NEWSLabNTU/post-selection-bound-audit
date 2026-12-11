#!/usr/bin/env bash
set -euo pipefail
cd /root/autodl-tmp
export OMP_NUM_THREADS=8
export MKL_NUM_THREADS=8
export CUBLAS_WORKSPACE_CONFIG=:4096:8
python_bin=/root/autodl-tmp/envs/confirmation/bin/python
workspace=/root/autodl-tmp/controlled_seed_extension_workspace_v1
exec 9>"$workspace/launcher.lock"
flock -n 9 || { printf 'Third-seed launcher already running.\n' >&2; exit 2; }
trap 'status=$?; printf "%s\n" "$status" > "$workspace/run.exitcode"' EXIT
printf 'RUNNING\n' > "$workspace/run.exitcode"
printf 'Stage 1/4: third-seed GPU smoke and original-seed initialization compatibility\n'
"$python_bin" -u -m controlled_seed_extension_v1 smoke
printf 'Stage 2/4: train only seed20261005\n'
if [[ -f "$workspace/training/runs/seed_20261005/last.ckpt" ]]; then
  "$python_bin" -u -m controlled_seed_extension_v1 train --resume
else
  "$python_bin" -u -m controlled_seed_extension_v1 train
fi
printf 'Stage 3/4: fresh third-seed exact r1; retain old matrices\n'
"$python_bin" -u -m controlled_seed_extension_v1 infer
printf 'Stage 4/4: all six directions on the same 100 scenes\n'
if [[ ! -d "$workspace/tables" ]]; then
  "$python_bin" -u -m controlled_seed_extension_v1 summarize
fi
"$python_bin" -u -m controlled_seed_extension_v1 status
