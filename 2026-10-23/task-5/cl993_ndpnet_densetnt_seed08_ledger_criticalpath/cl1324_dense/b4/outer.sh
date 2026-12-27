#!/bin/bash
set -euC
umask 077
ulimit -c 0
cd /home/thsxw/womd_recv_v1/DenseTNT_CL1312_AB/b4admit24
printf '%s %s %s\n' "$$" "$TMUX_PANE" "$(date +%s)" > outer.start
rc=125
finish() {
    printf '%s %s\n' "$rc" "$(date +%s)" > outer.rc
    mkdir outer.exited
}
trap finish EXIT
export CUDA_VISIBLE_DEVICES="" OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
rc=0
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B "$PWD/caller.py" admit </dev/null >private.out 2>&1 || rc=$?
exit "$rc"
