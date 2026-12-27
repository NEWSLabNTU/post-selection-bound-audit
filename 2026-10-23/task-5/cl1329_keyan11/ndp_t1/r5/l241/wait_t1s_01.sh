#!/usr/bin/env bash
# Local waiter (PC, Git Bash).  Read-only: every PERIOD seconds it runs t1s_look.sh on 241 through ssh_log.py.
# MODE seed: stops at the first look that shows a 'seed written' line or an exit record in r03 or r04.
# MODE end: stops when both r03 and r04 show an exit record.  Also stops after MAXN looks.
# It starts, stops and writes nothing on 241.   Usage: wait_t1s_01.sh <seed|end> <period s> <max looks>
set -u
MODE="$1"; PERIOD="$2"; MAXN="$3"
HERE="$(cd "$(dirname "$0")" && pwd)"
PY="C:/Users/12254/AppData/Local/Programs/Python/Python39/python.exe"
SSH="D:/Codex/2026-10-23/task-5/cl131_post_seed2_tools/phase_b/ssh_log.py"
n=0
while [ "$n" -lt "$MAXN" ]; do
  sleep "$PERIOD"
  n=$((n+1))
  stamp="$(date '+%m%d%H%M%S')"
  out="$HERE/t1s_look_w${stamp}.txt"
  "$PY" -I -B -X utf8 "$SSH" 10.4.42.241 --script "$HERE/t1s_look.sh" > "$out" 2>&1
  rc=$?
  ex=$(grep -c '^EXIT {' "$out")
  sw=$(grep -c '"t": "seed written"' "$out")
  echo "LOOK $(date '+%H:%M:%S') rc=$rc file=$(basename "$out") exits=$ex seed_written=$sw"
  if [ "$rc" -eq 0 ] && [ "$MODE" = seed ] && { [ "$sw" -gt 0 ] || [ "$ex" -gt 0 ]; }; then echo "WAIT_RESULT SEED_OR_EXIT"; exit 0; fi
  if [ "$rc" -eq 0 ] && [ "$MODE" = end ] && [ "$ex" -ge 2 ]; then echo "WAIT_RESULT BOTH_EXITED"; exit 0; fi
done
echo "WAIT_RESULT MAX_LOOKS"
