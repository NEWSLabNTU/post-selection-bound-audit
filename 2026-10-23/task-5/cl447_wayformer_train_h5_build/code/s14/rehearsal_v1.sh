#!/bin/bash
# CL447 supplement 14: the whole procedure on substitute TRAIN scenes, before the access entry and before any dev step.
#   synthetic tests -> substitute inputs -> two AutoBot substitutes (CL133's unchanged driver: with / without exemption)
#   -> pipeline full (must PASS) -> pipeline check, same model (must PASS) -> negative case (must FAIL with exit 1)
# argv: <code dir> <rehearsal dir>
set -u -C
C=$1; R=$2
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
OLDDRIVER=/home/thsxw/cl133/code/run_cl133_b1.py
L=$R/log
mkdir "$L" || exit 4
stop() { echo "STOP_$1" > "$L/state"; date -Iseconds > "$L/finished"; exit 1; }
pyin() { w=$1; shift; env -i HOME="$HOME" PATH=/usr/bin:/bin CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 \
  MPLCONFIGDIR="$w/mpl" XDG_CACHE_HOME="$w/cache" TMPDIR="$w/tmp" NUMBA_CACHE_DIR="$w/numba" \
  nice -n 19 ionice -c2 -n7 "$PY" -I -B "$@"; }
date -Iseconds > "$L/start"
( cd "$C" && sha256sum -c FROZEN ) > "$L/frozen.txt" 2>&1 || stop FROZEN
mkdir -p "$R/w0/tmp"
pyin "$R/w0" "$C/test_synthetic_v1.py" "$C" > "$L/synthetic.txt" 2>&1 || stop SYNTHETIC
pyin "$R/w0" "$C/make_rehearsal_v1.py" prepare "$C/bindings.json" "$R" > "$L/prepare.txt" 2>&1 || stop PREPARE
echo "$(grep "run_cl133_b1.py" "$C/cl133_driver.sha256" | cut -c1-64)  $OLDDRIVER" | sha256sum -c > "$L/driver.txt" || stop DRIVER
for n in ab_new ab_old; do
  w=$R/$n/work
  mkdir -p "$w/tmp"
  ( cd "$w" && pyin "$w" "$OLDDRIVER" "$R/$n/plan.json" "$(sha256sum "$R/$n/plan.json" | cut -c1-64)" ) > "$L/$n.stdout" 2> "$L/$n.stderr" || stop "BUILD_$n"
done
pyin "$R/w0" "$C/make_rehearsal_v1.py" configs "$C/bindings.json" "$R" > "$L/configs.txt" 2>&1 || stop CONFIGS
bash "$C/pipeline_v1.sh" "$C" "$R/pipe" full > "$L/pipe.txt" 2>&1 || stop PIPELINE_FULL
bash "$C/pipeline_v1.sh" "$C" "$R/self" check > "$L/self.txt" 2>&1 || stop PIPELINE_CHECK
mkdir -p "$R/negative/work/tmp"
pyin "$R/negative/work" "$C/accept_wf_dev_v1.py" "$R/negative/accept.json" "$(sha256sum "$R/negative/accept.json" | cut -c1-64)" "$R/negative/out" > "$L/negative.txt" 2>&1
c=$?
echo $c > "$L/negative.rc"
[ $c = 1 ] || stop NEGATIVE_DID_NOT_FAIL
echo PASS > "$L/state"
date -Iseconds > "$L/finished"
