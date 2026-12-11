#!/bin/bash
# CL133 stage A2 (241): rerun the import test with guard rev2 in a fresh work dir; cwd = that work dir.
set -u
B=/home/thsxw/cl133; W=$B/work_importtest2; PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
[ -e "$W" ] && { echo "STOP: $W exists"; exit 4; }
mkdir -p "$W" && cd "$W"
env -i HOME=$HOME PATH=/usr/bin:/bin CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 \
  NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 \
  MPLCONFIGDIR=$W/mpl XDG_CACHE_HOME=$W/cache TMPDIR=$W/tmp NUMBA_CACHE_DIR=$W/numba \
  nice -n 19 $PY -I -B $B/code/import_test_241.py $B/plan_cl133_b1.json "$(sha256sum $B/plan_cl133_b1.json | cut -c1-64)" $W \
  > $B/logs/import_test2.json 2> $B/logs/import_test2.stderr
echo "import test rc=$?"
