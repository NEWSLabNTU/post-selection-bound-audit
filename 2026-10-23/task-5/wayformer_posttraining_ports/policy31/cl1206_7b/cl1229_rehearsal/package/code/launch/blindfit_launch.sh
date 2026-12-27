#!/bin/bash
set -eu
umask 077
ulimit -c 0
exec </dev/null >/dev/null 2>&1
exec env -i PATH=/usr/bin:/bin LANG=C.UTF-8 CUDA_VISIBLE_DEVICES= nice -n 19 ionice -c2 -n7 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IBS /home/thsxw/cl788/cl1229_synth_r2/simulate.py "$@"
