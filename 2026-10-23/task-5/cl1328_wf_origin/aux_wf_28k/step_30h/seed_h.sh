#!/bin/bash
nvidia-smi --query-gpu=index --format=csv,noheader >/dev/null 2>&1 || exit 75
set -euo pipefail
umask 077
ulimit -c 0
cd /home/thsxw/WF_W06_30H
[[ "$#" == 2 && "$1" =~ ^(06|07|08)$ && "$2" =~ ^[0-9a-f]{64}$ ]] || exit 76
[[ "$(stat -c %u:%a .)" == 1000090:700 && "$(stat -c %u:%a once)" == 1000090:700 ]]
[[ "$(pwd -P)" == "$PWD" && ! -L once && ! -L w06.pyz ]]
printf '%s  %s\n' '54935c9969ca7df3c066509288d2b1fbdff3c3372e91438497cc8d1899b7024f' 'w06.pyz' | sha256sum --status --strict -c -
set -C
exec 3>"once/W06-$1.outer"
printf 'START %s %s\n' "$1" "$$" >&3
rc=0
env -u LD_PRELOAD -u LD_LIBRARY_PATH CUDA_VISIBLE_DEVICES='' OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IB -X utf8 "$PWD/w06.pyz" "$1" "$2" 3>&- </dev/null >/dev/null 2>&1 || rc=$?
printf 'OUTER %s %s\n' "$1" "$rc" >&3
exec 3>&-
exit "$rc"
