#!/usr/bin/env bash
set -eu
# MODEL SEED DEVICE; CUDA_VISIBLE_DEVICES is assigned by the later run owner.
model=$1
seed=$2
device=${3:-cpu}
R=/home/thsxw/ndpnet_densetnt_evalprep_20261203
B=/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1
O=/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203
case "$seed" in 20261006|20261007) ;; *) echo 'Unsupported seed' >&2; exit 2;; esac
case "$model" in
 ndpnet) checkpoint=/home/thsxw/ndpnet_womd_prep_20261202/formal_06_07/$seed/epoch32.ckpt ;;
 densetnt) checkpoint=/home/thsxw/ndpnet_densetnt_dense_linux_20261202/serial_20261006_20261007/formal_$seed/last.pt ;;
 *) echo 'Unsupported model' >&2; exit 2;;
esac
export TMPDIR="$R/runtime" XDG_CACHE_HOME="$R/runtime" XDG_CONFIG_HOME="$R/runtime" MPLCONFIGDIR="$R/runtime" TORCH_HOME="$R/runtime" CUDA_CACHE_PATH="$R/runtime"
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
cd "$R"
exec /home/thsxw/cl820/cl823/venv/bin/python -B predict_ledger_r3.py --model "$model" --seed "$seed" --checkpoint "$checkpoint" --inputs "$B" --output "$O/ledger_${model}_${seed}" --device "$device"
