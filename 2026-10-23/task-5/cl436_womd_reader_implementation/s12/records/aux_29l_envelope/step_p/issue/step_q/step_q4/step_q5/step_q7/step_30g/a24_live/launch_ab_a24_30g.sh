#!/bin/sh
set -eu
umask 077
ulimit -c 0

root=/home/thsxw/cl436_womd_reader/a24_ab_direct_30g
py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
worker="$root/run_ab_a24_live.py"
pin=ce968b19ca7a6366c332dd9845b5f5326783105e13dc8f3e0c2e82596f5b4a10

[ "$#" -eq 1 ]
[ "$(id -un)" = thsxw ]
[ -x "$py" ]
[ -f "$worker" ] && [ ! -L "$worker" ]
printf '%s  %s\n' "$pin" "$worker" | sha256sum -c - >/dev/null 2>&1
cd "$root"
export LC_ALL=C CUDA_VISIBLE_DEVICES= OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
export MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
exec /usr/bin/nice -n 10 /usr/bin/ionice -c 3 "$py" -IB "$worker" "$1"
