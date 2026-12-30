#!/bin/sh
nvidia-smi --help >/dev/null 2>&1 || exit $?
set -eu
if [ "$#" -ne 1 ]; then exit 2; fi
case "$1" in
    ''|*[!a-f0-9]*) exit 2 ;;
esac
if [ "${#1}" -ne 64 ]; then exit 2; fi
umask 077
ulimit -c 0 || exit $?
export CL436_AB_29J_RELEASE_SHA256="$1"
export CUDA_VISIBLE_DEVICES='' NVIDIA_VISIBLE_DEVICES=void CUDA_CACHE_DISABLE=1 XDG_CACHE_HOME=/dev/null
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export BLIS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1
exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B \
    /home/thsxw/cl436_womd_reader/p12_29j/t5/cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29j/worker_ab_29j.py --supervise
