nvidia-smi
set -eu
umask 077
root=/home/thsxw/cl812_s06_rehearsal_01
bundle="$root/candidate_01"
py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
export PYTHONPATH="$bundle:/home/thsxw/cl131/cl149_gate:/home/thsxw/cl131/formal_s20261007/code"
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd "$bundle"
set -o pipefail
nice -n 19 "$py" -B -u "$bundle/rehearse.py" pair paired_run_01 2>&1 | tee "$root/paired_01_console.log"
