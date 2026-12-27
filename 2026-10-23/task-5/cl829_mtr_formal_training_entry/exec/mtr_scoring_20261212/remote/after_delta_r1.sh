export PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10
set +e
nice -n 19 $PY -B test_delta_mtr_lock.py $B/delta_mtr_lock.py /home/thsxw/cl131/cl149_gate/ego_scorer.py $B/work
echo "DELTA_TEST_RC $?"
date -Is
