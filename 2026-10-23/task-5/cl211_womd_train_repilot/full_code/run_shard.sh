nvidia-smi
set -eu
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 CL208_SHARD=${CL208_SHARD:?} PYTHONHASHSEED=0
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 TF_NUM_INTRAOP_THREADS=1 TF_NUM_INTEROP_THREADS=1
cd /mnt/evo/thsxw/womd_train/cl211_logs/full_code
CL208_RUN=/mnt/evo/thsxw/womd_train/cl211_logs/shards/$CL208_SHARD
export MPLCONFIGDIR="$CL208_RUN/runtime/mpl" XDG_CACHE_HOME="$CL208_RUN/runtime/cache" TMPDIR="$CL208_RUN/runtime/tmp" TORCH_HOME="$CL208_RUN/runtime/torch"
mkdir -p "$MPLCONFIGDIR" "$XDG_CACHE_HOME" "$TMPDIR" "$TORCH_HOME"
trap 'rc=$?; printf "{\"exit_code\":%s,\"ended_at\":\"%s\"}\n" "$rc" "$(date -Iseconds)" > "$CL208_RUN/pipeline_exit.json"' EXIT
export PYTHONPATH=/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive:/mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B config_pilot.py
export PYTHONPATH=''
/mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2/bin/python -B convert_training_pilot.py
export PYTHONPATH=/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive:/mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B write_native_pilot.py
df -B1 /mnt/evo
