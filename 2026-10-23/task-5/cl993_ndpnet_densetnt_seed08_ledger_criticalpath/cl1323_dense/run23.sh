#!/bin/bash
set -euf -o pipefail
umask 077
ulimit -c 0
set -C
cd /mnt/renegade/thsxw/CL1323_dense_07_08
test "$(pwd -P)" = "$PWD"
mkdir evidence
date -Is > evidence/begin
rc=0
env -i PATH=/usr/bin:/bin HOME="$PWD" TMPDIR="$PWD" LANG=C.UTF-8 CUDA_VISIBLE_DEVICES= OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 /home/thsxw/cl820/cl823/venv/bin/python -I -B "$PWD/relay23.py" "$1" "$2" > evidence/private.log 2>&1 || rc=$?
date -Is > evidence/end
printf '%d\n' "$rc" > evidence/rc
exit "$rc"
