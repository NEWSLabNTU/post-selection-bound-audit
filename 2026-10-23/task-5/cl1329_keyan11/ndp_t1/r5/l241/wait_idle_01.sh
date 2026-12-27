#!/usr/bin/env bash
# Local waiter (PC, Git Bash), read-only: every PERIOD seconds it runs t1s6_idle.sh on 241 through ssh_log.py (never in
# minutes 14-20 of the hour, when the S5 waiter uses ssh_log) and stops at the first look with at least 8 usable idle
# cores, or after MAXN looks.  It starts, stops and writes nothing on 241; it does not send the launch script.
# Usage: wait_idle_01.sh <period s> <max looks>   (research 11, 2026-12-24)
set -u
PERIOD="$1"; MAXN="$2"
HERE="$(cd "$(dirname "$0")" && pwd)"
PY="C:/Users/12254/AppData/Local/Programs/Python/Python39/python.exe"
SSH="D:/Codex/2026-10-23/task-5/cl131_post_seed2_tools/phase_b/ssh_log.py"
n=0
while [ "$n" -lt "$MAXN" ]; do
  sleep "$PERIOD"
  m=$((10#$(date '+%M')))
  if [ "$m" -ge 14 ] && [ "$m" -le 20 ]; then echo "SKIP $(date '+%H:%M:%S')"; continue; fi
  n=$((n+1))
  out="$HERE/t1s6_idle_w$(date '+%m%d%H%M%S').txt"
  "$PY" -I -B -X utf8 "$SSH" 10.4.42.241 --script "$HERE/t1s6_idle.sh" > "$out" 2>&1
  rc=$?
  k=$(grep '^IDLE_CORES_USABLE' "$out" | awk '{print $2}')
  echo "LOOK $(date '+%H:%M:%S') rc=$rc file=$(basename "$out") usable=${k:-none} $(grep '^LOOK' "$out" | cut -c1-80)"
  if [ "$rc" -eq 0 ] && [ -n "$k" ] && [ "$k" -ge 8 ]; then echo "WAIT_RESULT IDLE"; exit 0; fi
done
echo "WAIT_RESULT MAX_LOOKS"
