#!/usr/bin/env bash
set -eu
nvidia-smi
date -Is
uptime
free -b
df -B1 /home
test "$#" -eq 2
test -n "$D2_PY"
unset PYTHONPATH
export CUDA_VISIBLE_DEVICES="" OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 NUMEXPR_NUM_THREADS=4
cd -- "$(dirname -- "$0")"
exec nice -n 19 "$D2_PY" -B prepare_d2_b_host_synthetic_cl1044_r3.py --fresh "$1" --delta-lock "$2"
