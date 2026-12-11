#!/usr/bin/env bash
set -eu
entry='/tmp3/thsxw_wf/cl807/r4_s04_a02/shared_gpu_resume_01/cl788_shared_memory_resume.py'
printf '%s  %s\n' 'e00889d76fca6f85edf82d9ee1ea994ee7322ffe13d0bb4a48a4a44c2652c715' "$entry" | sha256sum -c
export CUDA_VISIBLE_DEVICES='MIG-1f985427-c4d5-5325-8248-9d6294931ce8'
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
export TMPDIR='/tmp3/thsxw_wf/cl807/r4_s04_a02/tmp'
export TEMP="$TMPDIR" TMP="$TMPDIR"
export XDG_CACHE_HOME='/tmp3/thsxw_wf/cl807/r4_s04_a02/cache'
export TORCH_HOME="$XDG_CACHE_HOME/torch" MPLCONFIGDIR="$XDG_CACHE_HOME/matplotlib" CUDA_CACHE_PATH="$XDG_CACHE_HOME/cuda"
exec /home/thsxw/cl464/venv310/bin/python -B "$entry" launch
