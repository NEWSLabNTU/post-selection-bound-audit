nvidia-smi
set -eu
root=/home/thsxw/cl812_s06_rehearsal_01
bundle="$root/candidate_01"
py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
export PYTHONPATH="$bundle:/home/thsxw/cl131/cl149_gate:/home/thsxw/cl131/formal_s20261007/code"
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
nice -n 19 "$py" -B "$root/check_delivery.py" full "$root/full_run_01"
nice -n 19 "$py" -B "$bundle/final_relay_check.py" paired_run_01
