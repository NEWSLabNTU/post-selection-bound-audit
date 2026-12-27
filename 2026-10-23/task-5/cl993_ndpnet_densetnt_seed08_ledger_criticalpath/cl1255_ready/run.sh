set -euo pipefail
J=/mnt/p5plus/thsxw/cl1255_dense08_replay
W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
cd "$J"
trap 'echo "END rc=$? $(date -Is)"' EXIT
date -Is
mkdir tmp
export TMPDIR="$J/tmp" XDG_CACHE_HOME="$J/tmp" XDG_CONFIG_HOME="$J/tmp" MPLCONFIGDIR="$J/tmp" TORCH_HOME="$J/tmp" CUDA_CACHE_PATH="$J/tmp"
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export PYTHONPATH="$W/runtime/dense06_np1264" CUDA_VISIBLE_DEVICES=GPU-d009f623-6933-aef3-659f-46d609b322b8
cd "$W/entry_s08"
"$W/venv/bin/python" -B "$J/replay.py" CL1255A
