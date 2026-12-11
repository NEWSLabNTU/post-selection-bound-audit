#!/usr/bin/env bash
set -eu
set -C
nvidia-smi > gpu_before.log
sha256sum -c CHECK_SHA256.before > source_before.log
export PYTHONPATH=/home/thsxw/cl474/code:/home/thsxw/cl131/cl240_placebo/v1:/home/thsxw/cl131/formal_s20261007/code
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
date -Iseconds > started
rc=0
/usr/bin/time -v -o run.time ionice -c2 -n7 nice -n 10 "$py" -B -u check_step1.py > first_run.log 2>&1 || rc=$?
echo "$rc" > calculation.rc
sha256sum -c CHECK_SHA256.before > source_after.log
date -Iseconds > ended
echo "$rc" > run.rc
exit "$rc"
