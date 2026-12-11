nvidia-smi
set -eu
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1
nice -n 19 bash --noprofile --norc -s <<'CL196'
set -eu
u=/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj
printf 'UNITRAJ ROOT INIT\n'
if test -f "$u/__init__.py"; then cat "$u/__init__.py"; fi
printf 'VISUALIZATION IMPORTS\n'
head -n 30 "$u/utils/visualization.py"
printf 'NATIVE RUNTIME VERSIONS\n'
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B - <<'PY'
import sys,numpy,torch,omegaconf
print(sys.version)
print('numpy',numpy.__version__,'torch',torch.__version__,'omegaconf',omegaconf.__version__)
PY
CL196
