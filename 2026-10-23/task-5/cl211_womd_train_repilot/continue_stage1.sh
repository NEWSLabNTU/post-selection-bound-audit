nvidia-smi
set -eu
L=/mnt/evo/thsxw/womd_train/cl211_logs
while test ! -f "$L/repilot_a/pipeline_exit.json"; do sleep 30; done
python3 -c 'import json; assert json.load(open("/mnt/evo/thsxw/womd_train/cl211_logs/repilot_a/pipeline_exit.json"))["exit_code"]==0'
export CL211_RUN=repilot_b
bash "$L/code/run_repilot.sh"
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONHASHSEED=0
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B "$L/code/compare_repilot.py"
