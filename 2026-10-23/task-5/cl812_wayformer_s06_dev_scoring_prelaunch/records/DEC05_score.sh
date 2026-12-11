set -eu
umask 077
r=/home/thsxw/cl812_s06_rehearsal_01
cd "$r/dec05_pair_01"
export PYTHONPATH="$r/candidate_01:/home/thsxw/cl131/cl149_gate:/home/thsxw/cl131/formal_s20261007/code"
export CUDA_VISIBLE_DEVICES="" PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
exec nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -Bu fixture.py score
