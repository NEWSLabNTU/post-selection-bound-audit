nvidia-smi
set -eu
cd /mnt/evo/thsxw/womd_train/pilot
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 TF_NUM_INTRAOP_THREADS=1 TF_NUM_INTEROP_THREADS=1
export MPLCONFIGDIR="$PWD/runtime/mpl" XDG_CACHE_HOME="$PWD/runtime/cache" TMPDIR="$PWD/runtime/tmp" TORCH_HOME="$PWD/runtime/torch"
mkdir -p "$MPLCONFIGDIR" "$XDG_CACHE_HOME" "$TMPDIR" "$TORCH_HOME"
trap 'rc=$?; printf "{\"exit_code\":%s,\"ended_at\":\"%s\"}\n" "$rc" "$(date -Iseconds)" > pipeline_exit.json' EXIT
python3 -B - <<'PY'
import pathlib,time,json
p=pathlib.Path('raw_verification.json')
while not p.exists(): time.sleep(60)
assert json.loads(p.read_text())['status']=='PASS','STOP: raw verification failed'
PY
export PYTHONPATH=/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive:/mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B config_pilot.py
export PYTHONPATH=''
/mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2/bin/python -B convert_training_pilot.py
export PYTHONPATH=/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive:/mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B write_native_pilot.py
df -B1 /mnt/evo
