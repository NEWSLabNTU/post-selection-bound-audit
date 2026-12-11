#!/bin/bash
# CL966 segment A rehearsal driver on 241 (detached).  Synthetic labels only; never touches table_real or unlock.
# Steps (each skipped on a restart if its rc file already exists; a step found half-done without rc stops the driver):
#   0 synthetic label table (frozen cl162.labels, kind noise, seed 966) under rehearsal_a/synth_table
#   1 a1: run_d2.sh full with the CL231 report_P7.json as reference  -> comparator must refuse (P8)
#   2 synthetic reference P7 (d2_synth_ref.py)
#   3 a2: run_d2.sh full with the synthetic reference              -> pass path, day table, step 2
#   4 self-tests (server: P6/P7 cases; F1: P2-P5, P9)
#   5 P10: SHA-256 of the segment-B inputs that are not the label table or the unlock file
set -u
R=/home/thsxw/cl131/cl966_d2
K=$R/code
H=$R/rehearsal_a
C=/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code
F=/home/thsxw/cl131/policy_pipeline_v1_0/features
A=/home/thsxw/cl131/policy_real_cl231/runs/own/actions
S=/home/thsxw/cl131/policy_real_cl231/runs/own/selection
P7=/home/thsxw/cl131/policy_real_cl231/runs/own/report_P7.json
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
ts() { date '+%F %T %z'; }
log() { echo "$(ts) $*" >> "$H/driver.status"; }
envx() { env -u CL162_REAL_LABEL_UNLOCK CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 \
         NUMEXPR_NUM_THREADS=4 PYTHONDONTWRITEBYTECODE=1 "$@"; }
halfdone() { log "STOP: $1 exists without its rc file"; ts > "$H/driver.end"; echo "stopped" > "$H/driver.rc"; exit 9; }
ts > "$H/driver.start.$$"
log "start pid $$"
# 0
if [ ! -f "$H/synth.rc" ]; then
  [ -e "$H/synth_table" ] && halfdone synth_table
  ( cd "$C" && envx nice -n 19 "$PY" -B -m cl162.labels --features "$F" --out "$H/synth_table" --kind noise --seed 966 \
      < /dev/null > "$H/synth.stdout" 2> "$H/synth.stderr" )
  echo $? > "$H/synth.rc"; log "synth rc $(cat $H/synth.rc)"
fi
[ "$(cat $H/synth.rc)" = 0 ] || { log "STOP synthetic table failed"; ts > "$H/driver.end"; echo stopped > "$H/driver.rc"; exit 8; }
# 1
if [ ! -f "$H/a1/rc" ]; then
  [ -e "$H/a1" ] && halfdone a1
  bash "$K/run_d2.sh" full "$H/a1" "$H/synth_table" '' "$P7"; log "a1 $(cat $H/a1/rc)"
fi
# 2
if [ ! -f "$H/ref.rc" ]; then
  [ -e "$H/synth_ref_P7.json" ] && halfdone synth_ref_P7.json
  ( cd "$K" && envx nice -n 19 "$PY" -B d2_synth_ref.py --code "$C" --features "$F" --labels "$H/synth_table" \
      --actions-dir "$A" --out "$H/synth_ref_P7.json" < /dev/null > "$H/ref.stdout" 2> "$H/ref.stderr" )
  echo $? > "$H/ref.rc"; log "ref rc $(cat $H/ref.rc)"
fi
# 3
if [ ! -f "$H/a2/rc" ] && [ "$(cat $H/ref.rc)" = 0 ]; then
  [ -e "$H/a2" ] && halfdone a2
  bash "$K/run_d2.sh" full "$H/a2" "$H/synth_table" '' "$H/synth_ref_P7.json"; log "a2 $(cat $H/a2/rc)"
fi
# 4
if [ ! -f "$H/st_server.rc" ]; then
  ( cd "$K" && envx nice -n 19 "$PY" -B d2_selftest_server.py --code "$C" --features "$F" --labels "$H/synth_table" \
      --actions-dir "$A" --selection-dir "$S" --out "$H/selftest_server.txt" < /dev/null > "$H/st_server.stdout" 2> "$H/st_server.stderr" )
  echo $? > "$H/st_server.rc"; log "selftest server rc $(cat $H/st_server.rc)"
fi
if [ ! -f "$H/st_f1.rc" ] && [ -f "$H/a2/s1/day_table.csv" ]; then
  ( cd "$K" && envx nice -n 19 "$PY" -B d2_selftest_f1.py --day-table "$H/a2/s1/day_table.csv" \
      --facts "$K/f1_cluster_structure.json" --out "$H/selftest_f1.txt" --R 200 < /dev/null > "$H/st_f1.stdout" 2> "$H/st_f1.stderr" )
  echo $? > "$H/st_f1.rc"; log "selftest f1 rc $(cat $H/st_f1.rc)"
fi
# 5
if [ ! -f "$H/inputs.rc" ]; then
  { for f in "$C"/cl162/__init__.py "$C"/cl162/core.py "$C"/cl162/labels.py "$C"/cl162/report.py "$C"/cl162/run_pipeline.py \
             "$C"/cl162/label_variants.py "$C"/cl162/features_v1.py "$C"/inputs/stat_inference.py "$F"/MANIFEST.json "$P7" \
             "$A"/P_del_s20261006.csv "$A"/P_del_s20261007.csv "$A"/P_del_s20261008.csv \
             "$A"/G_direct_s20261006.csv "$A"/G_direct_s20261007.csv "$A"/G_direct_s20261008.csv \
             "$S"/P_del_s20261006.json "$S"/P_del_s20261007.json "$S"/P_del_s20261008.json \
             "$S"/G_direct_s20261006.json "$S"/G_direct_s20261007.json "$S"/G_direct_s20261008.json \
             "$K"/f1_cluster_structure.json "$K"/run_d2.sh "$K"/d2_dayseries.py "$K"/d2_compare.py "$K"/d2_lib.py "$K"/d2_f1.py "$PY"; do
      sha256sum "$f"; done; "$PY" -V; } > "$H/inputs_sha256.txt" 2>&1
  echo $? > "$H/inputs.rc"; log "inputs rc $(cat $H/inputs.rc)"
fi
log "end"
ts > "$H/driver.end"; echo done > "$H/driver.rc"
