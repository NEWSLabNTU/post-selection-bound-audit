set -u
# CL992-S3 phase B steps 4 and 5 on 142 as one detached job (owner 2026-12-07 18:46: long steps run detached on 142,
# resumable, receipts on disk; the PC only polls receipts).  Order (plan r2 section 4 item 5, plan r3 section 4 item 5):
#   gate -> step 4: S3_RUN=pre (s3_run_shard.sh: P5 producer s3_config_wf.py, then s3_write_wf.py on one scene of 00008)
#        -> P6loc (locations), S6 (keyset --out, then --check), P5 (p5 with the S6 key set and CL211's resolved 00008)
#   gate -> step 5: S3_RUN=p7a and p7b as two concurrent processes (full 00008 into womd_v1/p7/{a,b})
#        -> P7 (p7), P6 on both full-shard receipts.
# P6 runs on the step-5 receipts, not on the step-4 one: s3checks_r2.py p6 takes the shard's converted count as the
# number of scenes, which holds for a full-shard write; the step-4 run traces one scene, and s3_write_wf.py itself
# asserts scene reads == trajectory_filter calls == scenes written for it.
# Resume: a writer run whose pipeline_exit.json says exit 0 is not rerun; a run folder without it, or with another exit,
# stops the job (exit 7).  A check receipt that ends in RESULT <row> PASS is kept; one that does not stops (exit 6).
# A failing check stops (exit 8); a CL807 cpu-shard at a gate stops before the step (exit 9); a gate reading without the
# field stops (exit 10); /tmp3 free below the accepted line plus two root caps stops before step 5 (exit 11).
# Every write is under /tmp3/thsxw_wf/womd_v1 (logs/, receipts/step4, receipts/step5, pre/, p7/).  No here-documents.
# Trial mode (S45_TRIAL=1): gate, then the P5 producer in print-only mode (it writes nothing; the guard refuses writes),
# then exit; it exercises the launch, the environment and the receipts only.
# usage (by the launch script): setsid nohup bash step45_job_142.sh JOB_DIR > JOB_DIR/stdout.txt 2>&1 &
export LC_ALL=C
J=${1:?job dir}
W=/tmp3/thsxw_wf/womd_v1
PY=/home/thsxw/cl464/venv310/bin/python
CK=$W/code/s3checks_r2.py
TH=$W/code/s3_throttle_r3.py
U=/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch
DS=$U/unitraj/datasets
R4=$W/receipts/step4
R5=$W/receipts/step5
LINE=510000000000
ROOT_QUOTA=40000000000
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
export TMPDIR=$J/tmp MPLCONFIGDIR=$J/runtime/mpl XDG_CACHE_HOME=$J/runtime/cache TORCH_HOME=$J/runtime/torch
mkdir -p "$TMPDIR" "$MPLCONFIGDIR" "$XDG_CACHE_HOME" "$TORCH_HOME"
NICE="nice -n 19 ionice -c2 -n7"

log() { echo "$(date '+%F %T %z') $*"; }
finish() {
  printf '{"exit_code":%s,"stage":"%s","ended_at":"%s"}\n' "$1" "$2" "$(date -Iseconds)" > "$J/exit.json"
  log "EXIT $1 $2"; exit "$1"
}
gate() {
  local G; G=$($PY -I -B "$TH" gate 2>&1); echo "$(date -Iseconds) $1 $G" >> "$J/gate_log.txt"
  case "$G" in
    *'"running": false'*) log "GATE clear before $1" ;;
    *'"running": true'*) log "GATE_HOLD before $1"; finish 9 "gate-$1" ;;
    *) log "GATE_ERROR before $1: $G"; finish 10 "gate-error-$1" ;;
  esac
}
# check RECEIPT ROW CMD...: keep a PASS receipt; stop on a receipt without PASS; else run CMD into the receipt.
check() {
  local rc_file=$1 row=$2 last rc; shift 2
  if [ -e "$rc_file" ]; then
    last=$(grep -v '^[[:space:]]*$' "$rc_file" | tail -n 1)
    [ "$last" = "RESULT $row PASS" ] && { log "CHECK $row kept $rc_file"; return 0; }
    log "CHECK $row receipt exists without PASS: $rc_file [$last]"; finish 6 "receipt-$row"
  fi
  $NICE "$@" > "$rc_file.part" 2>&1; rc=$?
  mv "$rc_file.part" "$rc_file"
  last=$(grep -v '^[[:space:]]*$' "$rc_file" | tail -n 1)
  log "CHECK $row rc=$rc last=[$last] -> $rc_file"
  [ "$last" = "RESULT $row PASS" ] || finish 8 "check-$row"
}
# write_run RUN: prints its state, returns 0 when RUN's pipeline exited 0 (now or earlier), else 7.
write_run() {
  local run=$1 L=$W/logs/$1/00008 rc
  if [ -e "$L/pipeline_exit.json" ]; then
    if grep -q '"exit_code":0[,}]' "$L/pipeline_exit.json"; then log "WRITE $run already done: $(cat "$L/pipeline_exit.json")"; return 0; fi
    log "WRITE $run earlier run failed: $(cat "$L/pipeline_exit.json")"; return 7
  fi
  [ -e "$L" ] && { log "WRITE $run folder exists without pipeline_exit.json"; return 7; }
  log "WRITE $run start"
  S3_RUN=$run S3_SHARD=00008 bash "$W/code/s3_run_shard.sh" > "$J/write_$run.out" 2>&1; rc=$?
  log "WRITE $run rc=$rc pipeline_exit=$(cat "$L/pipeline_exit.json" 2>/dev/null) last=[$(tail -n 1 "$J/write_$run.out")]"
  [ "$rc" = 0 ] && return 0 || return 7
}
sampler() {  # resource log every 300 s while the job runs
  while kill -0 "$1" 2>/dev/null; do
    echo "$(date -Iseconds) df_tmp3_avail=$(df -B1 --output=avail /tmp3 | tail -n 1 | tr -d ' ') memavail_kb=$(awk '/MemAvailable/{print $2}' /proc/meminfo) load=$(cut -d' ' -f1-3 /proc/loadavg) writers=$(pgrep -fc 's3_write_wf.py')"
    sleep 300
  done >> "$J/resource_log.txt"
}

log "START job $J trial=${S45_TRIAL:-0} pid=$$"
printf '{"pid":%s,"started_at":"%s","trial":"%s"}\n' "$$" "$(date -Iseconds)" "${S45_TRIAL:-0}" > "$J/start.json"
sampler $$ &

if [ "${S45_TRIAL:-0}" = 1 ]; then
  gate trial
  ( cd "$W/code" && S3_PRINT_ONLY=1 S3_RUN=pre S3_SHARD=00008 PYTHONPATH=/home/thsxw/cl464/src/MetaDrive:/home/thsxw/cl464/src/ScenarioNet \
      $NICE $PY -B s3_config_wf.py ) > "$J/trial_print.txt" 2>&1
  rc=$?
  log "TRIAL print-only P5 producer rc=$rc blocks=$(grep -c ' BEGIN$' "$J/trial_print.txt") last=[$(tail -n 1 "$J/trial_print.txt")]"
  [ "$rc" = 0 ] && finish 0 trial-done || finish 12 trial-failed
fi

mkdir -p "$R4" "$R5"
# ---------------------------------------------------------------- step 4
gate step4
write_run pre || finish 7 write-pre
LP=$W/logs/pre/00008
log "PRE pilot_result: $(tr -d '\n' < "$LP/pilot_result.json" | cut -c1-600)"
check "$R4/P6loc.txt" P6loc $PY -I -B "$CK" locations --common-utils "$DS/common_utils.py" --base-dataset "$DS/base_dataset.py" \
  --common-utils-sha f26f3866d4058beea7f5f139db572ca0cfdda748b6950f6ae546852876ff1e7a \
  --base-dataset-sha c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3
KEYARGS="--base-dataset $DS/base_dataset.py --extra $DS/wayformer_dataset.py=config $W/code/E/run_dynamic_autobot_sample.py=CONFIG --w-config $LP/w_config.json"
if [ ! -e "$R4/keyset.txt" ]; then
  $NICE $PY -I -B "$CK" keyset $KEYARGS --out "$R4/keyset.txt" > "$R4/S6_derive.txt" 2>&1 || finish 8 S6-derive
  log "S6 derive: $(tail -n 1 "$R4/S6_derive.txt")"
fi
check "$R4/S6.txt" S6 $PY -I -B "$CK" keyset $KEYARGS --check "$R4/keyset.txt"
KS=$(sha256sum "$R4/keyset.txt" | cut -c1-64)
check "$R4/P5.txt" P5 $PY -I -B "$CK" p5 --base-raw "$LP/nuplan_values.json" --new-raw "$LP/womd_values.json" \
  --base-resolved "$LP/nuplan_resolved.json" --new-resolved "$LP/womd_resolved.json" \
  --cl211-resolved "$J/cl211_womd_resolved_00008.json" --prep-keys "$R4/keyset.txt" --prep-keys-sha "$KS"
log "STEP4_DONE"
# ---------------------------------------------------------------- step 5
gate step5
free=$(df -B1 --output=avail /tmp3 | tail -n 1 | tr -d ' ')
log "STEP5 /tmp3 avail=$free line=$LINE two_root_caps=$((2 * ROOT_QUOTA))"
[ "$((free - 2 * ROOT_QUOTA))" -gt "$LINE" ] || finish 11 pause-line
write_run p7a & pa=$!
write_run p7b & pb=$!
wait $pa; ra=$?
wait $pb; rb=$?
log "STEP5 writes p7a=$ra p7b=$rb"
[ "$ra" = 0 ] && [ "$rb" = 0 ] || finish 7 write-p7
check "$R5/P7.txt" P7 $PY -I -B "$CK" p7 --root-a "$W/p7/a/cache_raw/training-00008" --root-b "$W/p7/b/cache_raw/training-00008"
check "$R5/P6_p7a.txt" P6 $PY -I -B "$CK" p6 --receipt "$W/logs/p7a/00008/pilot_result.json" --unitraj-root "$U"
check "$R5/P6_p7b.txt" P6 $PY -I -B "$CK" p6 --receipt "$W/logs/p7b/00008/pilot_result.json" --unitraj-root "$U"
log "STEP5_DONE"
finish 0 done
