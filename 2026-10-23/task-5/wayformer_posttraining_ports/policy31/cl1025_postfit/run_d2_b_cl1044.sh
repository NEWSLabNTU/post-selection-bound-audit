#!/usr/bin/env bash
set -eu
cd -- "$(dirname -- "$0")"
unset PYTHONPATH
export CUDA_VISIBLE_DEVICES="" OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 NUMEXPR_NUM_THREADS=4
test -n "$D2_PY"
if [ "$1" = f1-only ]; then
    shift
    exec nice -n 19 "$D2_PY" -B d2_f1.py "$@"
fi
exec nice -n 19 "$D2_PY" -B run_d2_b_chain_cl1044.py "$@"
