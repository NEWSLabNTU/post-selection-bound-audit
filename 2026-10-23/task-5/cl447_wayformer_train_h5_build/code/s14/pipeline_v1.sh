#!/bin/bash
# CL447 supplement 14: one pipeline, used unchanged for the rehearsal, the self-check and the real build.
#   full  : input check -> build -> product SHA list -> acceptance -> tie list -> product SHA list re-checked
#   check : acceptance -> tie list (a product that already exists)
# Any failure stops with its raw output kept; nothing is retried, nothing is overwritten (noclobber).
# argv: <code dir> <root> <full|check>
set -u -C
C=$1; ROOT=$2; MODE=$3
O=$ROOT/run
W=$ROOT/work
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
mkdir "$O" || exit 4
stop() { echo "STOP_$1" > "$O/state"; date -Iseconds > "$O/finished"; exit 1; }
pyenv() { env -i HOME="$HOME" PATH=/usr/bin:/bin CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 \
  MPLCONFIGDIR="$W/mpl" XDG_CACHE_HOME="$W/cache" TMPDIR="$W/tmp" NUMBA_CACHE_DIR="$W/numba" \
  nice -n 19 ionice -c2 -n7 "$PY" -I -B "$@"; }
digest() { sha256sum "$1" | cut -c1-64; }

date -Iseconds > "$O/start"
( cd "$C" && sha256sum -c FROZEN ) > "$O/frozen_before.txt" 2>&1 || stop FROZEN_BEFORE
case "$MODE" in full|check) ;; *) stop MODE ;; esac
mkdir "$W" && mkdir "$W/tmp" "$W/mpl" "$W/cache" "$W/numba" || stop WORKDIR
cd "$W" || stop WORKDIR

if [ "$MODE" = full ]; then
  df -B1 /mnt/evo > "$O/df_before.txt"
  [ "$(df -B1 --output=avail /mnt/evo | tail -1)" -ge 215000000000 ] || stop SPACE
  date -Iseconds > "$O/inputs_start"
  pyenv "$C/check_inputs_v1.py" "$ROOT/inputs.json" "$(digest "$ROOT/inputs.json")" "$O/inputs.json" > "$O/inputs.stdout" 2> "$O/inputs.stderr"
  c=$?; echo $c > "$O/inputs.rc"; [ $c = 0 ] || stop INPUTS
  date -Iseconds > "$O/build_start"
  pyenv "$C/run_wf_dev_h5_v1.py" "$ROOT/plan.json" "$(digest "$ROOT/plan.json")" > "$O/build.stdout" 2> "$O/build.stderr"
  c=$?; echo $c > "$O/build.rc"; [ $c = 0 ] || stop BUILD
  date -Iseconds > "$O/build_end"
  P=$(echo "$ROOT"/h5/*)
  ( cd "$P" && sha256sum 0.h5 build_receipt.json file_list.pkl native.log provenance.jsonl writer_identity.json ) > "$O/product.sha256" || stop PRODUCT_SHA
fi

date -Iseconds > "$O/accept_start"
pyenv "$C/accept_wf_dev_v1.py" "$ROOT/accept.json" "$(digest "$ROOT/accept.json")" "$O/acceptance" > "$O/accept.stdout" 2> "$O/accept.stderr"
c=$?; echo $c > "$O/accept.rc"; [ $c = 0 ] || stop ACCEPT
date -Iseconds > "$O/ties_start"
pyenv "$C/list_map_ties_v1.py" "$ROOT/ties.json" "$(digest "$ROOT/ties.json")" "$O/ties" > "$O/ties.stdout" 2> "$O/ties.stderr"
c=$?; echo $c > "$O/ties.rc"; [ $c = 0 ] || stop TIES
date -Iseconds > "$O/ties_end"

if [ "$MODE" = full ]; then
  ( cd "$P" && sha256sum -c "$O/product.sha256" ) > "$O/product_after.txt" 2>&1 || stop PRODUCT_CHANGED
  df -B1 /mnt/evo > "$O/df_after.txt"
fi
( cd "$C" && sha256sum -c FROZEN ) > "$O/frozen_after.txt" 2>&1 || stop FROZEN_AFTER
echo PASS > "$O/state"
date -Iseconds > "$O/finished"
