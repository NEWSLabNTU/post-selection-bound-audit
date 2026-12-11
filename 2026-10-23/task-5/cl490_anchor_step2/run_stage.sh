#!/usr/bin/env bash
set -eu
set -o noclobber
stage=$1
case "$stage" in dry|real) ;; *) exit 2 ;; esac
cd /home/thsxw/cl490
nvidia-smi > "gpu_$stage.log"
sha256sum -c source.sha256 > "source_before_$stage.log"
mkdir "$stage"
cd "$stage"
export PYTHONPATH=/home/thsxw/cl488:/home/thsxw/cl474/code:/home/thsxw/cl131/cl240_placebo/v1:/home/thsxw/cl131/formal_s20261007/code
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
date -Iseconds > started
rc=0
/usr/bin/time -v -o run.time ionice -c2 -n7 nice -n 10 "$py" -B -u ../run_anchor.py "$stage" 2>&1 | tee run.log || rc=$?
echo "$rc" > calculation.rc
date -Iseconds > ended
cd ..
sha256sum -c source.sha256 > "source_after_$stage.log"
echo "$rc" > "$stage/run.rc"
exit "$rc"
