#!/bin/bash
# CL966 D2 launcher, the same file for segment A (rehearsal) and segment B (the one real read).
#   run_d2.sh full  OUT LABELS UNLOCK REF   step 1 + comparator (d2_dayseries.py), then step 2 (d2_f1.py) if rc 0
#   run_d2.sh step2 OUT                     resume: step 2 only on OUT/s1/day_table.csv (opens no label table)
# Segment A: UNLOCK='' and LABELS = a synthetic table.  Segment B: LABELS = the real table, UNLOCK = the unlock file.
# OUT must not exist (no silent second read).  CPU only, nice 19, 4 threads.  Start / end / rc files under OUT.
set -u
R=/home/thsxw/cl131/cl966_d2
K=$R/code
C=/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code
F=/home/thsxw/cl131/policy_pipeline_v1_0/features
A=/home/thsxw/cl131/policy_real_cl231/runs/own/actions
S=/home/thsxw/cl131/policy_real_cl231/runs/own/selection
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
ts() { date '+%F %T %z'; }
envx() { env -u CL162_REAL_LABEL_UNLOCK CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 \
         NUMEXPR_NUM_THREADS=4 PYTHONDONTWRITEBYTECODE=1 "$@"; }
mode=${1:-}; OUT=${2:-}
[ -n "$mode" ] && [ -n "$OUT" ] || { echo "usage: run_d2.sh full OUT LABELS UNLOCK REF | step2 OUT"; exit 2; }
step2() {
  if [ -e "$OUT/s2" ]; then echo "$(ts) refused: $OUT/s2 exists" >> "$OUT/launcher.log"; return 2; fi
  ts > "$OUT/s2.start"
  ( cd "$K" && envx nice -n 19 "$PY" -B d2_f1.py --day-table "$OUT/s1/day_table.csv" --facts "$K/f1_cluster_structure.json" \
      --out "$OUT/s2" < /dev/null > "$OUT/s2.stdout" 2> "$OUT/s2.stderr" )
  local rc=$?
  echo $rc > "$OUT/s2.rc"; ts > "$OUT/s2.end"
  return $rc
}
if [ "$mode" = full ]; then
  [ $# -eq 5 ] || { echo "full needs OUT LABELS UNLOCK REF"; exit 2; }
  LABELS=$3; UNLOCK=$4; REF=$5
  if [ -e "$OUT" ]; then echo "refused: $OUT exists"; exit 2; fi
  mkdir -p "$OUT"
  echo "$(ts) pid $$ full labels=$LABELS unlock=$UNLOCK ref=$REF" > "$OUT/launcher.log"
  ts > "$OUT/start"
  ts > "$OUT/s1.start"
  ( cd "$K" && envx nice -n 19 "$PY" -B d2_dayseries.py --code "$C" --features "$F" --labels "$LABELS" --unlock "$UNLOCK" \
      --actions-dir "$A" --selection-dir "$S" --reference "$REF" --stat-inference "$C/inputs/stat_inference.py" \
      --delta 3.1852250056378315 --tol 1e-9 --out "$OUT/s1" < /dev/null > "$OUT/s1.stdout" 2> "$OUT/s1.stderr" )
  rc1=$?
  echo $rc1 > "$OUT/s1.rc"; ts > "$OUT/s1.end"
  rc2=skipped
  if [ "$rc1" = 0 ]; then step2; rc2=$?; fi
  echo "s1=$rc1 s2=$rc2" > "$OUT/rc"; ts > "$OUT/end"
elif [ "$mode" = step2 ]; then
  [ -f "$OUT/s1/DONE" ] || { echo "refused: no completed step 1 in $OUT"; exit 2; }
  step2; rc2=$?
  echo "s1=resume s2=$rc2" > "$OUT/rc.step2"; ts > "$OUT/end.step2"
else
  echo "unknown mode $mode"; exit 2
fi
