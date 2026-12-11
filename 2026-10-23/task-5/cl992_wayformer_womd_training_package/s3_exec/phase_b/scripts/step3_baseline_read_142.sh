set -u
# CL992-S3 phase B step 3, before the first send: gate scan and MTR baseline on 142 (plan r3 section 3 G1/G3, order item 4;
# supplement 02 sections 2 and 4). Read-only: writes nothing, signals nothing. Under /tmp3/thsxw_wf/cl807 it reads the
# launch and merge receipts of the seed-07 and seed-08 gate roots (launch/, launch/merge/, launch/gpu_chain_01/) and lists
# names and modification times only; no share folder is entered. No here-documents (O2).
# Roots default to the bound 142 paths; S3_* variables exist only for the PC stand-in test.
export LC_ALL=C
W=${S3_W:-/tmp3/thsxw_wf/womd_v1}
C=${S3_C:-/tmp3/thsxw_wf/cl807}
R=${S3_R:-/tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0002/runs/bb2dada56e5546769cbf5c08950e2de9}
PY=${S3_PY:-/home/thsxw/cl464/venv310/bin/python}
PROC=${S3_PROC:-/proc}
DFP=${S3_DFPATH:-/tmp3}
INO=${S3_INO:-83100216}
TH=$W/code/s3_throttle_r3.py
T=$R/timing_rank0.jsonl
E=$R/run_end_record.json
HIDE='truth|sealed|confirmation|judgement|DEV_TRUTH'
echo "CLOCK $(date '+%F %T %z') epoch $(date +%s.%N)"
echo "ROOTS W=$W C=$C R=$R PY=$PY PROC=$PROC INO=$INO"
echo "== df -B1 $DFP"; df -B1 "$DFP"
echo "== free -b"; free -b
echo "== loadavg"; cat /proc/loadavg
echo "== nvidia-smi"; nvidia-smi -L; nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
echo "== throttle digest (deploy 1: 9f7f515c09e1a691f1b076a715cab6e0f3db8e63edfed284363ddda1bfd3b720)"; sha256sum "$TH"
echo "== gate"
nice -n 19 "$PY" -I -B "$TH" gate --proc "$PROC"; echo "GATE_RC $?"
echo "== cl807 top level (names, mtime; hidden-name filter applied)"
ls -la --time-style=+%FT%T%z "$C" | grep -v -i -E "$HIDE"
BUSY=''
MISSING=0
S07END=''
for s in s07 s08; do
  G=$C/${s}_gates_r1
  echo "== $s launch/ (names, mtime)"
  ls -la --time-style=+%FT%T%z "$G/launch" | grep -v -i -E "$HIDE"
  for k in 0 1 2 3 4 5 6 7; do
    d=$G/launch/shard_k${k}_of_8
    if [ ! -f "$d/pid.txt" ]; then echo "SHARD $s k=$k MISSING pid.txt"; MISSING=1; continue; fi
    ps_=$(stat -c %Y "$d/pid.txt")
    if [ -f "$d/exit.txt" ]; then
      pe=$(stat -c %Y "$d/exit.txt"); rc=$(cat "$d/exit.txt")
    else
      pe=running; rc=none
    fi
    echo "SHARD $s k=$k pid=$(cat "$d/pid.txt") start=$ps_ $(date -d @$ps_ '+%FT%T%z') end=$pe $( [ "$pe" = running ] || date -d @$pe '+%FT%T%z') exit=$rc"
    BUSY="$BUSY $ps_/$pe"
    if [ "$s" = s07 ] && [ "$pe" != running ]; then
      if [ -z "$S07END" ] || [ "$pe" -gt "$S07END" ]; then S07END=$pe; fi
    fi
  done
  for f in LAUNCH_RECEIPT_B0.json LAUNCH_RECEIPT_MEMORY.json; do
    echo "-- $s launch/$f $(stat -c '%Y %y' "$G/launch/$f" 2>/dev/null || echo absent)"
    cat "$G/launch/$f" 2>/dev/null; echo
  done
  echo "-- $s launch/merge (names, mtime)"
  ls -la --time-style=+%FT%T%z "$G/launch/merge" 2>/dev/null | grep -v -i -E "$HIDE"
  for f in merge.start merge.end merge.exit s5.exit s5.end failed_step.txt; do
    echo "MERGE $s $f $(cat "$G/launch/merge/$f" 2>/dev/null || echo absent)"
  done
  echo "-- $s launch/gpu_chain_01 (names, mtime)"
  ls -la --time-style=+%FT%T%z "$G/launch/gpu_chain_01" 2>/dev/null | grep -v -i -E "$HIDE" || echo "gpu_chain_01 absent"
  echo "-- $s launch/gpu_chain_preflight.json $(stat -c '%Y %y' "$G/launch/gpu_chain_preflight.json" 2>/dev/null || echo absent)"
done
echo "BUSY_LIST$BUSY"
echo "S07_GATE_END ${S07END:-none}"
echo "== mtr-clean-hour"
if [ "$MISSING" = 0 ] && [ -n "$S07END" ]; then
  nice -n 19 "$PY" -I -B "$TH" mtr-clean-hour --timing "$T" --expect-ino "$INO" --busy $BUSY --s07-gate-end "$S07END"; echo "MCH_RC $?"
else
  echo "MCH_SKIPPED missing=$MISSING s07_end=${S07END:-none}"
fi
echo "== mtr latest hour"
nice -n 19 "$PY" -I -B "$TH" mtr --timing "$T" --end-record "$E" --pid 632320 --cmd-contains MTR_NUPLAN_S20261006_NAS_A0002.json --expect-ino "$INO" --hours 1; echo "MTR_RC $?"
echo "== mtr: the B0 receipt hour (2026-12-06 19:00-20:00 +0800) and the six hours before it"
E20=$(date -d '2026-12-06 20:00:00 +0800' +%s)
for k in 0 1 2 3 4 5 6; do
  M=$(stat -c %Y "$T")
  X=$(( M - E20 + 3600 * k ))
  echo "B0HOUR k=$k timing_mtime=$M e20=$E20 end_offset_s=$X"
  nice -n 19 "$PY" -I -B "$TH" mtr --timing "$T" --end-record "$E" --expect-ino "$INO" --hours 1 --end-offset-s "$X"; echo "B0HOUR_RC k=$k $?"
done
echo "CLOCK_END $(date '+%F %T %z') epoch $(date +%s.%N)"
