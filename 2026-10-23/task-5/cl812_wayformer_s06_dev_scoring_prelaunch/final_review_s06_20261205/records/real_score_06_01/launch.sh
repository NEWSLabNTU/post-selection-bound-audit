set -eu
umask 077
cd /home/thsxw/cl812_s06_rehearsal_01/score_mask_01
export PYTHONPATH=/home/thsxw/cl812_s06_rehearsal_01/candidate_01:/home/thsxw/cl131/cl149_gate:/home/thsxw/cl131/formal_s20261007/code
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B /home/thsxw/cl812_s06_rehearsal_01/score_mask_01/scoring_entries.py score /home/thsxw/cl812_s06_production_01/real_score_06_01/request.json 9f6877bf3b6b3dbf046e6581531573558354064b01579c3c99c3e657a4c8eb41
