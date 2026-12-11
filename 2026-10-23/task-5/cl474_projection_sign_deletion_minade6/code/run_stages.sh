#!/usr/bin/env bash
set -eu
cd /home/thsxw/cl474/supp02
export CUDA_VISIBLE_DEVICES=
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export PYTHONPATH=/home/thsxw/cl131/cl240_placebo/v1:/home/thsxw/cl131/formal_s20261007/code
py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
set -C
while [[ ! -f counts.rc ]]; do sleep 30; done
[[ "$(cat counts.rc)" == 0 && "$(cat degenerate.rc)" == 0 ]]
for stage in dry real; do
    [[ ! -e "$stage.log" && ! -e "$stage.rc" ]]
    nvidia-smi >/dev/null
    rc=0
    /usr/bin/time -v -o "$stage.time" ionice -c2 -n7 nice -n 10 "$py" -B -u code/cl474_run.py "$stage" > "$stage.log" 2>&1 || rc=$?
    echo "$rc" > "$stage.rc"
    [[ "$rc" == 0 ]] || exit "$rc"
done
