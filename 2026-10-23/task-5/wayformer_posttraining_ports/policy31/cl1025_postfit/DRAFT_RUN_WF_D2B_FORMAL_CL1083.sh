#!/usr/bin/env bash
# CL1078 operator draft. Do not execute without separately released inputs.
set -eu
test "$#" -eq 3
AUTH=$1
SNAPSHOT=$2
UNLOCK=$3
OUT=/home/thsxw/cl788/wayformer_nuplan_postfit_cl1025
PKG="$OUT/cl1083_formal_prep_01"
CFG="$PKG/FORMAL_CONFIG.json"
FORMAL=/home/thsxw/cl788/wayformer_nuplan_policy31_formal_20261211_a01
OWN="$FORMAL/fits/own_base"
RUNTIME=/home/thsxw/cl788/wayformer_nuplan_policy31_runtime_cl1015
FEATURES=/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features
DAY="$OUT/cl1083_formal_day_01"
F1="$OUT/cl1083_formal_day_01_f1"
LOG="$OUT/cl1083_formal_log_01"
test -f "$CFG"; test -f "$AUTH"; test -f "$SNAPSHOT"; test -f "$UNLOCK"
test ! -e "$DAY"; test ! -e "$F1"
D2_PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
export D2_PY
cfg_line=$(sha256sum -- "$CFG"); auth_line=$(sha256sum -- "$AUTH")
cmd=(bash "$PKG/run_d2_b_cl1044_r2.sh" --mode formal --code "$RUNTIME" --features "$FEATURES" --labels "$FORMAL/labels" --actions-dir "$OWN/actions" --selection-dir "$OWN/selection" --reference "$OWN/report_P7.json" --stat-inference "$RUNTIME/inputs/stat_inference.py" --delta-lock "$PKG/DELTA_WF.json" --out "$DAY" --f1-out "$F1" --config "$CFG" --config-sha "${cfg_line%% *}" --authority "$AUTH" --authority-sha "${auth_line%% *}" --access-snapshot "$SNAPSHOT" --unlock "$UNLOCK")
exec bash "$PKG/run_wf_d2b_claim_once_cl1083.sh" "$OUT" "$AUTH" "$LOG" "$D2_PY" "${cmd[@]}"
