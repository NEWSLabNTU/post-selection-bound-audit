#!/bin/bash
# CL133 stage B (241): full B1 dev H5 build, single process, nice 19, cwd = work dir, strict guard inside the driver.
set -u
B=/home/thsxw/cl133; W=$B/work; PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
echo "stage B start $(date -Is)"; nvidia-smi --query-gpu=index,memory.used --format=csv,noheader; df -B1 /mnt/evo
[ -e "$W" ] && { echo "STOP: $W exists"; exit 4; }
mkdir -p "$W" && cd "$W"
/usr/bin/time -v env -i HOME=$HOME PATH=/usr/bin:/bin CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 \
  NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 \
  MPLCONFIGDIR=$W/mpl XDG_CACHE_HOME=$W/cache TMPDIR=$W/tmp NUMBA_CACHE_DIR=$W/numba \
  nice -n 19 $PY -I -B $B/code/run_cl133_b1.py $B/plan_cl133_b1.json "$(sha256sum $B/plan_cl133_b1.json | cut -c1-64)"
echo "build rc=$?"
df -B1 /mnt/evo
echo "STAGE_B_DONE $(date -Is)"
