#!/bin/bash
set -euC
umask 077
ulimit -c 0
cd -- "$1/admit24r2"
printf '%s %s %s\n' "$$" "$TMUX_PANE" "$(date +%s)" > outer.start
rc=125
finish() {
    printf '%s %s\n' "$rc" "$(date +%s)" > outer.rc
    mkdir outer.exited
}
trap finish EXIT
export CUDA_VISIBLE_DEVICES="" OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
rc=0
/usr/bin/python3 -I -B "$PWD/driver.py" admission "$2" </dev/null >private.out 2>&1 || rc=$?
exit "$rc"
