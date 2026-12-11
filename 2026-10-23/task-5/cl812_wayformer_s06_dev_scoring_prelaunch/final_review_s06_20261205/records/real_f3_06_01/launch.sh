set -eu
umask 077
cd /home/thsxw/cl812_s06_rehearsal_01/candidate_01
export PYTHONPATH="$PWD:/home/thsxw/cl131/cl149_gate:/home/thsxw/cl131/formal_s20261007/code"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=
exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B /home/thsxw/cl812_s06_rehearsal_01/candidate_01/scoring_entries.py f3 /home/thsxw/cl812_s06_production_01/real_f3_06_01/request.json c17c4e39ce72f3961a46b780f3f5e343bfc983889a771d719d2e07e8318ec155
