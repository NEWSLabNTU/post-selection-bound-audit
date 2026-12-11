#!/bin/bash
set -euo pipefail
[ "$(hostname)" = autodl-container-cf62499659-e84c6e05 ] || exit 91
N=/root/autodl-tmp/autobot_train_v1
[ -f "$N/B_AUTHORIZATION.json" ] || { echo 'STOP: explicit stage B authorization missing'; exit 90; }
export PYTHONHASHSEED=20261013 PYTHONDONTWRITEBYTECODE=1 WANDB_MODE=disabled CUBLAS_WORKSPACE_CONFIG=:4096:8 OMP_NUM_THREADS=4
exec /root/miniconda3/envs/autobot_v1/bin/python -B "$N/code/b_driver.py"
