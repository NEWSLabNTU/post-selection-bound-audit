nvidia-smi
set -eu
L=/mnt/evo/thsxw/womd_train/cl211_logs
while test ! -f "$L/full_exit.json"; do sleep 60; done
python3 -c 'import json; assert json.load(open("/mnt/evo/thsxw/womd_train/cl211_logs/full_exit.json"))["done"]==100'
export CL211_RUN=full CL208_SHARD=00008 PYTHONHASHSEED=0 CUDA_VISIBLE_DEVICES='' OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH=/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive:/mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B "$L/full_code/final_reader.py"
