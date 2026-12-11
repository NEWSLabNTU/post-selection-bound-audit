nvidia-smi
set -eu
L=/mnt/evo/thsxw/womd_train/cl211_logs
export CL211_RUN=full CL208_SHARD=00008 PYTHONHASHSEED=0 CUDA_VISIBLE_DEVICES='' OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
export MPLCONFIGDIR="$L/final_runtime/mpl" XDG_CACHE_HOME="$L/final_runtime/cache" TMPDIR="$L/final_runtime/tmp" TORCH_HOME="$L/final_runtime/torch"
mkdir -p "$MPLCONFIGDIR" "$XDG_CACHE_HOME" "$TMPDIR" "$TORCH_HOME"
export PYTHONPATH=/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive:/mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B "$L/full_code/final_reader.py"
