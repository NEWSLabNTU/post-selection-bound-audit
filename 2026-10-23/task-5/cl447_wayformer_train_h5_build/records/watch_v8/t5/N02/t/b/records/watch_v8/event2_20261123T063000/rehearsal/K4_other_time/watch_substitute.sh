#!/usr/bin/env bash
# v8 (from v7 by code/watch_v8/release_v8_v4b.py, ruling bb23d777 section 2): the ack list is records/watch_0019/watch_ack_v4.txt
#   = v3's line plus 0019's one "WRITE exit 1" line; every other alert still exits (the notes below are older).
# v7 (from v6 by code/watch_v7/make_watch_v7.py, ruling 512128de): the state is this round's complete stderr
#   from the wrapper's log (code/watch_v7/full_state_v1.py); if it cannot be bound, exit 7 and judge nothing.
# CL447: read-only watch of v3g on 243, v3 (supersedes watch_v3g_v2.sh, which stays as it is).
# Why: 0013's "WRITE exit 1" is the recorded path of the class-I batches (0002, 0003, 0005, 0008, 0013, 0019: the checker
#   counts by A, the driver's unchanged write_accept rule judges, EXPECT follows), see records/s14/check_write_rc.txt.
#   v2 would exit on that old line at every start and watch nothing.
# What changed: exactly the lines in records/s14/watch_ack_v3.txt (one line, copied from the saved flags) are not
#   re-reported. The flag rules (watch_flags_v2.py) are unchanged, so 0019's line and every other event still exit.
set -u -C
B=D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build/records/watch_v8/t5/N02/t/b
T5=D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build/records/watch_v8/t5/N02/t
PHB="D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build/records/watch_v8/t5/N02/t/b/records/watch_v8/event2_20261123T063000/rehearsal/K4_other_time/phb"
ACK=$B/records/watch_0019/watch_ack_v4.txt
CLLOG="D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build/records/watch_v8/t5/N02/t/b/records/watch_v8/event2_20261123T063000/pipeline_snapshot.log"
RREP=$B/records/watch_v6/relay_reported.txt
OUT="D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build/records/watch_v8/t5/N02/t/b/records/watch_v8/event2_20261123T063000/rehearsal/K4_other_time/out"; mkdir -p "$OUT"
END=$(( $(date +%s) + 86400 ))
FAILS=0; LAST=
while [ "$(date +%s)" -lt "$END" ]; do
  F=$OUT/state_$(date +%Y%m%dT%H%M%S)
  python -B "D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build/records/watch_v8/t5/N02/t/b/code/watch_v7/replay_wrapper_v2.py" "D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build/records/watch_v8/t5/N02/t/b/records/watch_v8/event2_20261123T063000/rehearsal/K4_other_time/spec.json" 10.4.42.243 --script "$B/remote/s_r25_state.sh" --timeout 120 > "$F.b64" 2> "$F.tail"
  WRC=$?
  python -B "$B/code/watch_v7/full_state_v1.py" "$PHB" "$F.b64" "$F.tail" "$F.txt" > "$F.source" 2>&1 || { echo "STATE_SOURCE_ERROR $F"; cat "$F.source"; exit 7; }
  if [ "$WRC" = 0 ] && grep -q '=== progress' "$F.txt"; then
    FAILS=0
    grep -q 'wf_driver_v3g' "$F.txt" || { echo "DRIVER_GONE $F"; exit 2; }
    python -B "$B/code/watch_flags_v2.py" "$F.txt" > "$F.flags" || { echo "FLAG_SCRIPT_ERROR $F"; exit 4; }
    tr -d '\r' < "$F.flags" | grep -Fxv -f <(tr -d '\r' < "$ACK") > "$F.new"
    [ -s "$F.new" ] && { echo "EVENT $F"; cat "$F.new"; exit 3; }
    python -B "$B/code/watch_0013/relay_rate_v1.py" "$CLLOG" > "$F.relay" || { echo "RELAY_SCRIPT_ERROR $F"; exit 6; }
    python -B "$B/code/watch_v6/relay_cases_v1.py" "$F.txt" "$F.b64" "$CLLOG" > "$F.cases" || { echo "RELAY_CASES_ERROR $F"; cat "$F.cases"; exit 6; }
    grep '^HIT ' "$F.cases" | tr -d '\r' | grep -Fxv -f <(tr -d '\r' < "$RREP") > "$F.cases_new"
    [ -s "$F.cases_new" ] && { echo "RELAY_CASE $F"; cat "$F.cases_new"; exit 5; }
    NOW=$(sed -n '/=== progress/,$p' "$F.txt" | grep '^{' | tail -1)
    [ -n "$LAST" ] && [ "$NOW" != "$LAST" ] && { echo "PROGRESS $F"; echo "$NOW"; exit 0; }
    LAST=$NOW
  else
    FAILS=$((FAILS+1)); echo "ssh failure $FAILS $(date)"
  fi
  echo "SUBSTITUTE_POLL_END fails=$FAILS"; exit 0
done
echo "WATCH_24H"; exit 1
