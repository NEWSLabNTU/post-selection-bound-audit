set -u
# CL992-S3 phase B steps 6, 7 (P8) and 8 (P9) on 142 as one detached, resumable job (owner 2026-12-07 22:47: these
# steps run in the background on 142, resumable, receipts on disk; write only this task's womd_v1 directory; delete
# nothing; status by /proc).  Order (plan r2 section 4 item 5, supplement A section 5):
#   X1 before (mkmeta of the bound UniTraj tree) -> step 6: s3_controller_wf_r4a.py controller_142.json (all 100 raw
#   roots; 00008 first and alone, its determinism check against the step-5 copies, then N=4 under the accepted rules)
#   -> P12 on the step-6 throttle log -> step 7: CL807 gate scan, extract-keys of the 100 Wayformer roots (4 at a time),
#   P8 against the AutoBot keys and the reference list relayed into womd_v1/p8 by p8_inputs_relay.sh -> step 8:
#   s3_repack_all_r4a.sh (lzf, P9 and verify_repack per root) -> P12 on the lzf throttle log -> X1 after + metadiff.
# Resume: every step checks its own completion record first and skips what is done: the controller skips roots with
# DONE.json and its exit.json says whether all 100 are done; a key file exists only after its extract completed (written
# as <name>.part.<pid>, then renamed); the repack skips roots with DONE_LZF.json; a check receipt ending in
# RESULT <row> PASS is kept.  Output files are never overwritten; a .part file of a dead attempt stays where it is.
# Stops (exit.json + exit code): 4 controller not complete (its exit.json names the reason); 6 a blocking receipt exists
# without PASS; 8 a blocking check failed (P8) or a key extract failed; 10 gate scan error; 13 P8 inputs missing;
# 16 repack script not complete (its own exit code and last line in the job log); 0 all done and every audit PASS;
# 15 all done, an audit (P12 or X1, which block nothing downstream) did not pass: reported, not hidden.
# Trial (S678_TRIAL=1): code digests, a CL807 gate scan, X1 mkmeta into the job folder, extract-keys of the step-5
# copy p7/a/training-00008 into the job folder, one controller --gate-once reading (the step-6 rules on the deployed
# config; its row is logged in logs/lzf/gate/throttle.jsonl), presence of the P8 inputs; then exit.
# No here-documents.  Liveness of the sampler's parent by /proc.
# usage (by the launch script): setsid nohup bash step678_job_142.sh JOB_DIR > JOB_DIR/stdout.txt 2>&1 &
export LC_ALL=C
J=${1:?job dir}
W=/tmp3/thsxw_wf/womd_v1
PY=/home/thsxw/cl464/venv310/bin/python
C=$W/code
CK=$C/s3checks_r2.py
CK4=$C/s3checks_r4a.py
U=/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch
R6=$W/receipts/step6
R7=$W/receipts/step7
R8=$W/receipts/step8
P8D=$W/p8
REF=$P8D/ref/full_sample_identity_manifest.jsonl
REF_SHA=9ca2b31fb50cef415458f31f64dadc41100e7bc60faa5fb2fe25585d7232415c
AB=$P8D/ab_keys_all.jsonl
WFK=$P8D/wf_keys
WFALL=$P8D/wf_keys_all.jsonl
SHARDS=$(grep -v '^#' $C/TRAIN_SHARDS_v1.txt | tr -d '\r')
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
export TMPDIR=$J/tmp MPLCONFIGDIR=$J/runtime/mpl XDG_CACHE_HOME=$J/runtime/cache TORCH_HOME=$J/runtime/torch
mkdir -p "$TMPDIR" "$MPLCONFIGDIR" "$XDG_CACHE_HOME" "$TORCH_HOME"
NICE="nice -n 19 ionice -c2 -n7"
AUDIT_FAIL=""

log() { echo "$(date '+%F %T %z') $*"; }
finish() {
  printf '{"exit_code":%s,"stage":"%s","audit_fail":"%s","ended_at":"%s"}\n' "$1" "$2" "$AUDIT_FAIL" "$(date -Iseconds)" > "$J/exit.json"
  log "EXIT $1 $2 audit_fail=[$AUDIT_FAIL]"; exit "$1"
}
# gate_scan WHERE: the deployed CL807 gate scan (appends to the shared gate_scans_log); waits 600 s while a shard runs.
gate_scan() {
  local G
  while :; do
    ( cd $C && $PY -B s3_controller_wf_r4a.py controller_142.json --gate-shards-once ) >> "$J/gate_log.txt" 2>&1; G=$?
    case $G in
      0) log "GATE clear before $1"; return 0 ;;
      8) log "GATE_HOLD before $1 (CL807 cpu-shard running); waiting 600 s"; sleep 600 ;;
      *) log "GATE_ERROR before $1 rc=$G"; finish 10 "gate-error-$1" ;;
    esac
  done
}
# check RECEIPT ROW CMD...: blocking.  Keep a PASS receipt; stop on a receipt without PASS; else run CMD into it.
check() {
  local rc_file=$1 row=$2 last rc; shift 2
  if [ -e "$rc_file" ]; then
    last=$(grep -v '^[[:space:]]*$' "$rc_file" | tail -n 1)
    [ "$last" = "RESULT $row PASS" ] && { log "CHECK $row kept $rc_file"; return 0; }
    log "CHECK $row receipt exists without PASS: $rc_file [$last]"; finish 6 "receipt-$row"
  fi
  $NICE "$@" > "$rc_file.part.$$" 2>&1; rc=$?
  mv "$rc_file.part.$$" "$rc_file"
  last=$(grep -v '^[[:space:]]*$' "$rc_file" | tail -n 1)
  log "CHECK $row rc=$rc last=[$last] -> $rc_file"
  [ "$last" = "RESULT $row PASS" ] || finish 8 "check-$row"
}
# audit RECEIPT ROW CMD...: non-blocking (P12, X1).  An existing receipt is kept as it is; a result other than PASS is
# added to AUDIT_FAIL and the job goes on (the final exit is 15 instead of 0).
audit() {
  local rc_file=$1 row=$2 last rc; shift 2
  if [ ! -e "$rc_file" ]; then
    $NICE "$@" > "$rc_file.part.$$" 2>&1; rc=$?
    mv "$rc_file.part.$$" "$rc_file"
    log "AUDIT $row rc=$rc -> $rc_file"
  fi
  last=$(grep -v '^[[:space:]]*$' "$rc_file" | tail -n 1)
  log "AUDIT $row last=[$last]"
  [ "$last" = "RESULT $row PASS" ] || AUDIT_FAIL="$AUDIT_FAIL $(basename "$rc_file")"
}
# mkmeta_once OUT: X1 listing of the UniTraj tree (sizes, mtimes, names) into OUT, once.
mkmeta_once() {
  [ -e "$1" ] && { log "X1 listing kept $1"; return 0; }
  $NICE $PY -I -B "$CK" mkmeta --root "$U" --out "$1.part.$$" > "$1.log.$$" 2>&1 || { log "X1 mkmeta failed: $(tail -n 1 "$1.log.$$")"; finish 8 x1-mkmeta; }
  mv "$1.part.$$" "$1"
  log "X1 listing $1: $(tail -n 1 "$1.log.$$")"
}
# keys_one SHARD: extract-keys of one Wayformer raw root into wf_keys/<s>.jsonl (absent until complete).
keys_one() {
  local s=$1 out=$WFK/$1.jsonl
  [ -e "$out" ] && return 0
  $NICE $PY -I -B "$CK" extract-keys --root "$W/cache_raw/training-$s" --root-id "training-$s" --out "$out.part.$BASHPID" \
    > "$WFK/$s.log.$BASHPID" 2>&1 && mv "$out.part.$BASHPID" "$out"
}
cnt() { local n=0 f; for f in "$@"; do [ -e "$f" ] && n=$((n + 1)); done; echo $n; }  # existing paths among a glob
sampler() {  # resource log every 300 s while the job's shell is alive
  while [ -d "/proc/$1" ]; do
    echo "$(date -Iseconds) df_tmp3_avail=$(df -B1 --output=avail /tmp3 | tail -n 1 | tr -d ' ') memavail_kb=$(awk '/MemAvailable/{print $2}' /proc/meminfo) load=$(cut -d' ' -f1-3 /proc/loadavg) writers=$(pgrep -fc 's3_write_wf.py') repack=$(pgrep -fc 'repack_h5.py|s3checks_r2.py p9|verify_repack.py') extract=$(pgrep -fc 's3checks_r2.py extract-keys') raw_done=$(cnt $W/cache_raw/*/DONE.json) lzf_done=$(cnt $W/cache_lzf/*/DONE_LZF.json)"
    sleep 300
  done >> "$J/resource_log.txt"
}

log "START job $J trial=${S678_TRIAL:-0} pid=$$"
printf '{"pid":%s,"started_at":"%s","trial":"%s"}\n' "$$" "$(date -Iseconds)" "${S678_TRIAL:-0}" > "$J/start.json"
sampler $$ &
( cd $C && sha256sum *.py *.sh *.json *.txt E/* ) > "$J/code_sha256.txt" 2>&1
log "code digests: $(wc -l < "$J/code_sha256.txt") files -> $J/code_sha256.txt"

if [ "${S678_TRIAL:-0}" = 1 ]; then
  gate_scan trial
  mkmeta_once "$J/trial_X1.txt"
  T7=$W/p7/a/cache_raw/training-00008
  $NICE $PY -I -B "$CK" extract-keys --root "$T7" --root-id training-00008 --out "$J/trial_keys_00008.jsonl" > "$J/trial_keys.log" 2>&1
  rc=$?
  log "TRIAL extract-keys p7/a 00008 rc=$rc [$(tail -n 1 "$J/trial_keys.log")] lines=$(wc -l < "$J/trial_keys_00008.jsonl") null_or_empty_ids=$(grep -cE '"(scenario_id|center_objects_id)": (null|"")' "$J/trial_keys_00008.jsonl")"
  ( cd $C && $PY -B s3_controller_wf_r4a.py controller_142.json --gate-once ) > "$J/trial_gate_once.txt" 2>&1
  g=$?
  log "TRIAL controller --gate-once rc=$g action=[$(grep -o '"action": "[A-Z_0-9]*"' "$J/trial_gate_once.txt" | tail -n 1)] mtr=[$(grep -o '"mtr": {[^}]*}' "$J/trial_gate_once.txt" | tail -n 1 | cut -c1-300)]"
  for f in "$REF" "$AB"; do [ -e "$f" ] && log "TRIAL P8 input present $f $(stat -c %s "$f") B" || log "TRIAL P8 input absent $f"; done
  [ "$rc" = 0 ] && [ "$g" = 0 ] && finish 0 trial-done || finish 12 trial-failed
fi

mkdir -p "$R6" "$R7" "$R8" "$WFK"
# ---------------------------------------------------------------- X1 before
mkmeta_once "$R6/X1_before.txt"
# ---------------------------------------------------------------- step 6
CX=$W/logs/full_controller/exit.json
if [ -e "$CX" ] && grep -q '"done": 100,' "$CX" && grep -q '"stop": null' "$CX"; then
  log "STEP6 already complete: $(tr -d '\n ' < "$CX" | cut -c1-300)"
else
  log "STEP6 controller start"
  ( cd $C && $PY -B s3_controller_wf_r4a.py controller_142.json ) >> "$J/controller.out" 2>&1; rc=$?
  log "STEP6 controller rc=$rc exit.json=[$([ -e "$CX" ] && tr -d '\n ' < "$CX" | cut -c1-400)]"
  [ "$rc" = 0 ] || finish 4 step6-controller
fi
n6=$(cnt $W/cache_raw/*/DONE.json)
log "STEP6 DONE.json roots=$n6 determinism=[$(cat $W/logs/full_controller/determinism_00008.json 2>&1 | cut -c1-200)]"
[ "$n6" = 100 ] || finish 4 step6-count
if [ ! -e "$R6/done_roots.jsonl" ]; then
  for s in $SHARDS; do tr -d '\n' < $W/cache_raw/training-$s/DONE.json; echo; done > "$R6/done_roots.jsonl.part.$$" && mv "$R6/done_roots.jsonl.part.$$" "$R6/done_roots.jsonl"
fi
audit "$R6/P12_full.txt" P12 $PY -I -B "$CK4" p12 --lines $C/lines_142.json --log $W/logs/full_controller/throttle.jsonl --gate-scans $W/logs/gate_scans.jsonl --exempt-s 3600
log "STEP6_DONE"
# ---------------------------------------------------------------- step 7 (P8)
gate_scan step7
kp=""
for s in $SHARDS; do
  keys_one "$s" & kp="$kp $!"
  while [ "$(jobs -rp | wc -l)" -gt 4 ]; do sleep 5; done   # the sampler is one of the jobs: four extracts at a time
done
for p in $kp; do wait "$p"; done
miss=0; for s in $SHARDS; do [ -e "$WFK/$s.jsonl" ] || { miss=$((miss + 1)); log "STEP7 extract failed $s: $(tail -q -n 1 $WFK/$s.log.* 2>&1 | tail -n 1)"; }; done
[ "$miss" = 0 ] || finish 8 step7-extract
if [ ! -e "$WFALL" ]; then
  for s in $SHARDS; do cat "$WFK/$s.jsonl"; done > "$WFALL.part.$$" && mv "$WFALL.part.$$" "$WFALL"
fi
[ -e "$REF" ] && [ -e "$AB" ] || { log "STEP7 P8 inputs missing: ref=$([ -e "$REF" ] && echo yes || echo no) ab=$([ -e "$AB" ] && echo yes || echo no)"; finish 13 p8-inputs; }
[ -e "$R7/P8_inputs.txt" ] || { sha256sum "$REF" "$AB" "$WFALL"; wc -l "$REF" "$AB" "$WFALL"; } > "$R7/P8_inputs.txt"
log "STEP7 inputs: $(tr '\n' ' ' < "$R7/P8_inputs.txt" | cut -c1-600)"
check "$R7/P8.txt" P8 $PY -I -B "$CK" p8 --ref "$REF" --ref-sha "$REF_SHA" --ab-keys "$AB" --wf-keys "$WFALL"
log "STEP7_DONE"
# ---------------------------------------------------------------- step 8 (P9)
n8=$(cnt $W/cache_lzf/*/DONE_LZF.json)
if [ "$n8" = 100 ]; then
  log "STEP8 already complete: DONE_LZF roots=100"
else
  log "STEP8 repack start (DONE_LZF roots=$n8)"
  bash $C/s3_repack_all_r4a.sh >> "$J/repack.out" 2>&1; rc=$?
  log "STEP8 repack rc=$rc last=[$(tail -n 1 "$J/repack.out")]"
  [ "$rc" = 0 ] && [ "$(tail -n 1 "$J/repack.out")" = LZF_ALL_DONE ] || finish 16 step8-repack
fi
if [ ! -e "$R8/p9_per_root.txt" ]; then
  for s in $SHARDS; do
    # p9.txt ends with s3_run_child.py's S3_CHILD line; the check's own verdict is its RESULT P9 line
    echo "$s p9=[$(grep '^RESULT P9 ' $W/logs/lzf/$s.p9.txt | tail -n 1)] child=[$(grep -o '"exit_code": [0-9]*' $W/logs/lzf/$s.p9.json)] verify=[$(grep '^VERIFY ' $W/logs/lzf/$s.verify.txt | tail -n 1 | cut -c1-160)] done_lzf=$(tr -d '\n' < $W/cache_lzf/training-$s/DONE_LZF.json)"
  done > "$R8/p9_per_root.txt.part.$$" && mv "$R8/p9_per_root.txt.part.$$" "$R8/p9_per_root.txt"
fi
np9=$(grep -c ' p9=\[RESULT P9 PASS\] ' "$R8/p9_per_root.txt")
log "STEP8 P9 PASS roots=$np9 of 100"
[ "$np9" = 100 ] || finish 8 step8-p9-count
audit "$R8/P12_lzf.txt" P12 $PY -I -B "$CK4" p12 --lines $C/lines_142.json --log $W/logs/lzf/gate/throttle.jsonl --gate-scans $W/logs/gate_scans.jsonl --exempt-s 3600
log "STEP8_DONE"
# ---------------------------------------------------------------- X1 after
mkmeta_once "$R8/X1_after.txt"
audit "$R8/X1.txt" X1 $PY -I -B "$CK" metadiff --row X1 --before "$R6/X1_before.txt" --after "$R8/X1_after.txt"
[ -z "$AUDIT_FAIL" ] && finish 0 done || finish 15 done-audit-not-pass
