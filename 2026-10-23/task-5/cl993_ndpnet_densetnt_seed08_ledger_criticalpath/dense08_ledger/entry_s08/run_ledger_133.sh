#!/bin/bash
set -eu
W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
MODEL=$1; SEED=$2; DEVICE=${3:-cuda:0}
case "$MODEL" in densetnt) NAME=last.pt;; ndpnet) NAME=epoch32.ckpt;; *) exit 2;; esac
case "$SEED" in 20261006|20261007|20261008) ;; *) exit 2;; esac
export TMPDIR="$W/runtime" XDG_CACHE_HOME="$W/runtime" XDG_CONFIG_HOME="$W/runtime" MPLCONFIGDIR="$W/runtime" TORCH_HOME="$W/runtime" CUDA_CACHE_PATH="$W/runtime"
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
cd "$W/entry_s08"
exec "$W/venv/bin/python" -B predict_ledger_133.py --model "$MODEL" --seed "$SEED" --checkpoint "$W/checkpoints/$MODEL/$SEED/$NAME" --inputs "$W/native_v1" --output "$W/ledger_${MODEL}_${SEED}" --device "$DEVICE"
