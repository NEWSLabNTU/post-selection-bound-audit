#!/usr/bin/env bash
# CL447: read-only watch of v3g on 243, v2 (supersedes watch_v3g.sh, see code/watch_flags_v2.py). Exits when there is something to handle: a new progress line, a failure event, the driver gone, or 24 h.
B=D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build
T5=D:/Codex/2026-10-23/task-5
OUT=$B/raw/watch_v3g; mkdir -p "$OUT"
END=$(( $(date +%s) + 86400 ))
FAILS=0; LAST=
while [ "$(date +%s)" -lt "$END" ]; do
  F=$OUT/state_$(date +%Y%m%dT%H%M%S)
  if python "$T5/cl131_post_seed2_tools/phase_b/ssh_log.py" 10.4.42.243 --script "$B/remote/s_r25_state.sh" --timeout 120 > "$F.b64" 2> "$F.txt" && grep -q '=== progress' "$F.txt"; then
    FAILS=0
    grep -q 'wf_driver_v3g' "$F.txt" || { echo "DRIVER_GONE $F"; exit 2; }
    python "$B/code/watch_flags_v2.py" "$F.txt" > "$F.flags" || { echo "FLAG_SCRIPT_ERROR $F"; exit 4; }
    [ -s "$F.flags" ] && { echo "EVENT $F"; cat "$F.flags"; exit 3; }
    NOW=$(sed -n '/=== progress/,$p' "$F.txt" | grep '^{' | tail -1)
    [ -n "$LAST" ] && [ "$NOW" != "$LAST" ] && { echo "PROGRESS $F"; echo "$NOW"; exit 0; }
    LAST=$NOW
  else
    FAILS=$((FAILS+1)); echo "ssh failure $FAILS $(date)"
  fi
  if [ "$FAILS" -ge 3 ]; then sleep 3600; else sleep 1800; fi
done
echo "WATCH_24H"; exit 1
