#!/usr/bin/env bash
# Local waiter (PC, Git Bash) for the 241 early-seal chain r06 (research 11, 2026-12-24; SUPP03 43ab8a21 section 2).
# Every PERIOD seconds (never in minutes 14-20 of the hour, when the S5 waiter uses ssh_log) it sends the read-only
# look LOOK (t1s6_look_01.sh, the before-launch S5 lane mean filled in) through ssh_log.py into t1s6_look_w<stamp>.txt.
# A look that prints SLOW_CONFIRMED makes it send t1s6_stop_01.sh once with --allow-term-own (SUPP03: "S5 若明显变慢，
# 先停你自己这一份再报") and stop.  It stops at the first look with EXIT present, or after MAXN looks.
# Usage: wait_t1s6_01.sh <period s> <max looks>
set -u
PERIOD="$1"; MAXN="$2"
HERE="$(cd "$(dirname "$0")" && pwd)"
PY="C:/Users/12254/AppData/Local/Programs/Python/Python39/python.exe"
SSH="D:/Codex/2026-10-23/task-5/cl131_post_seed2_tools/phase_b/ssh_log.py"
n=0
while [ "$n" -lt "$MAXN" ]; do
  sleep "$PERIOD"
  m=$((10#$(date '+%M')))
  if [ "$m" -ge 14 ] && [ "$m" -le 20 ]; then echo "SKIP $(date '+%H:%M:%S')"; sleep 420; fi
  n=$((n+1))
  out="$HERE/t1s6_look_w$(date '+%m%d%H%M%S').txt"
  "$PY" -I -B -X utf8 "$SSH" 10.4.42.241 --script "$HERE/t1s6_look_01.sh" > "$out" 2>&1
  rc=$?
  echo "LOOK $(date '+%H:%M:%S') rc=$rc file=$(basename "$out") $(grep '^LOG lines\|^EXIT\|^LANEMEAN\|^S5_\|^SLOW' "$out" | tr '\n' ' ' | cut -c1-400)"
  if grep -q '^SLOW_CONFIRMED' "$out"; then
    so="$HERE/t1s6_stop_01_call01.txt"
    "$PY" -I -B -X utf8 "$SSH" 10.4.42.241 --allow-term-own --script "$HERE/t1s6_stop_01.sh" > "$so" 2>&1
    echo "STOP_SENT rc=$? $(date '+%H:%M:%S') $(grep '^OWN\|^S5_SLOWER\|^EXIT' "$so" | tr '\n' ' ')"
    echo "WAIT_RESULT STOPPED_FOR_S5"; exit 0
  fi
  if [ "$rc" -eq 0 ] && grep -q '^EXIT {' "$out"; then echo "WAIT_RESULT EXITED"; exit 0; fi
done
echo "WAIT_RESULT MAX_LOOKS"
