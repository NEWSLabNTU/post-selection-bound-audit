#!/bin/bash
set -eu
W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
N=/var/tmp/thsxw_dense08_root_20261211
MODEL=$1; SEED=$2; DEVICE=${3:-cuda:0}
case "$MODEL" in densetnt) NAME=last.pt;; ndpnet) NAME=epoch32.ckpt;; *) exit 2;; esac
case "$SEED" in 20261006|20261007|20261008) ;; *) exit 2;; esac
export TMPDIR="$N/runtime" XDG_CACHE_HOME="$N/runtime" XDG_CONFIG_HOME="$N/runtime" MPLCONFIGDIR="$N/runtime" TORCH_HOME="$N/runtime" CUDA_CACHE_PATH="$N/runtime"
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
cd "$W/entry_s08"
exec "$W/venv/bin/python" -B predict_ledger_133.py --model "$MODEL" --seed "$SEED" --checkpoint "$N/checkpoints/$MODEL/$SEED/$NAME" --inputs "$W/native_v1" --output "$N/ledger_${MODEL}_${SEED}" --device "$DEVICE"
