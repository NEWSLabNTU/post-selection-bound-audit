#!/usr/bin/env bash
# v5 (from v3 by code/watch_0013/make_watch_v5.py): also exits when a finished CL471 relay is more than 30% above 0005.
# CL447: read-only watch of v3g on 243, v3 (supersedes watch_v3g_v2.sh, which stays as it is).
# Why: 0013's "WRITE exit 1" is the recorded path of the class-I batches (0002, 0003, 0005, 0008, 0013, 0019: the checker
#   counts by A, the driver's unchanged write_accept rule judges, EXPECT follows), see records/s14/check_write_rc.txt.
#   v2 would exit on that old line at every start and watch nothing.
# What changed: exactly the lines in records/s14/watch_ack_v3.txt (one line, copied from the saved flags) are not
#   re-reported. The flag rules (watch_flags_v2.py) are unchanged, so 0019's line and every other event still exit.
set -u -C
B=D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build
T5=D:/Codex/2026-10-23/task-5
ACK=$B/records/s14/watch_ack_v3.txt
RACK=$B/records/watch_0013/relay_ack_v4.txt
OUT=$B/raw/watch_v3g_v5; mkdir -p "$OUT"
END=$(( $(date +%s) + 86400 ))
FAILS=0; LAST=
while [ "$(date +%s)" -lt "$END" ]; do
  F=$OUT/state_$(date +%Y%m%dT%H%M%S)
  if python -B "$T5/cl131_post_seed2_tools/phase_b/ssh_log.py" 10.4.42.243 --script "$B/remote/s_r25_state.sh" --timeout 120 > "$F.b64" 2> "$F.txt" && grep -q '=== progress' "$F.txt"; then
    FAILS=0
    grep -q 'wf_driver_v3g' "$F.txt" || { echo "DRIVER_GONE $F"; exit 2; }
    python -B "$B/code/watch_flags_v2.py" "$F.txt" > "$F.flags" || { echo "FLAG_SCRIPT_ERROR $F"; exit 4; }
    tr -d '\r' < "$F.flags" | grep -Fxv -f <(tr -d '\r' < "$ACK") > "$F.new"
    [ -s "$F.new" ] && { echo "EVENT $F"; cat "$F.new"; exit 3; }
    NOW=$(sed -n '/=== progress/,$p' "$F.txt" | grep '^{' | tail -1)
    [ -n "$LAST" ] && [ "$NOW" != "$LAST" ] && { echo "PROGRESS $F"; echo "$NOW"; exit 0; }
    LAST=$NOW
    python -B "$B/code/watch_0013/relay_rate_v1.py" "$T5/cl471_wayformer_training/raw/pipeline_local.log" > "$F.relay" || { echo "RELAY_SCRIPT_ERROR $F"; exit 6; }
    awk '/SLOWER_THAN_30PCT/ && !/RUNNING/{print $1}' "$F.relay" | tr -d '\r' | grep -Fxv -f <(tr -d '\r' < "$RACK") > "$F.slow"
    [ -s "$F.slow" ] && { echo "RELAY_SLOWER $F"; cat "$F.slow"; exit 5; }
  else
    FAILS=$((FAILS+1)); echo "ssh failure $FAILS $(date)"
  fi
  if [ "$FAILS" -ge 3 ]; then sleep 3600; else sleep 1800; fi
done
echo "WATCH_24H"; exit 1
