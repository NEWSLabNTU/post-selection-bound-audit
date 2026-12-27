#!/usr/bin/env bash
# Local waiter (PC, Git Bash) for the 241 r07 supervisor (research 11, 2026-12-24; owner ruling
# ORDER_OWNER_R07_NOW_20261224.md).  Read-only: every PERIOD seconds (never in minutes 14-20 of the hour, when the S5
# waiter uses ssh_log) it sends t1s7_look.sh through ssh_log.py into t1s7_look_w<stamp>.txt.  It sends nothing else:
# the stop by the rule belongs to the supervisor on 241.  It ends at the first look that shows the supervisor's end
# (SUP_END), a rule stop (S5_SLOWER_OWN_RUN_STOPPED), a supervisor STOP line, an r07 exit record with CHAIN_END, the
# supervisor gone, two unreadable looks in a row, or after MAXN looks.
# Usage: wait_t1s7_01.sh <period s> <max looks>
set -u
PERIOD="$1"; MAXN="$2"
HERE="$(cd "$(dirname "$0")" && pwd)"
PY="C:/Users/12254/AppData/Local/Programs/Python/Python39/python.exe"
SSH="D:/Codex/2026-10-23/task-5/cl131_post_seed2_tools/phase_b/ssh_log.py"
n=0; bad=0
while [ "$n" -lt "$MAXN" ]; do
  sleep "$PERIOD"
  m=$((10#$(date '+%M')))
  if [ "$m" -ge 14 ] && [ "$m" -le 20 ]; then echo "SKIP $(date '+%H:%M:%S')"; sleep 420; fi
  n=$((n+1))
  out="$HERE/t1s7_look_w$(date '+%m%d%H%M%S').txt"
  "$PY" -I -B -X utf8 "$SSH" 10.4.42.241 --script "$HERE/t1s7_look.sh" > "$out" 2>&1
  rc=$?
  echo "LOOK $(date '+%H:%M:%S') rc=$rc file=$(basename "$out") $(grep '^SUP alive\|^LOG lines\|^EXIT\|^JOURNAL\| CHECK \| LAUNCHED \| CPUS \| WAIT_CORES' "$out" | tr '\n' ' ' | cut -c1-700)"
  if ! grep -q '^SUP alive' "$out"; then
    bad=$((bad+1)); if [ "$bad" -ge 2 ]; then echo "WAIT_RESULT UNREADABLE"; exit 0; fi; continue
  fi
  bad=0
  if grep -q ' S5_SLOWER_OWN_RUN_STOPPED ' "$out"; then echo "WAIT_RESULT RULE_STOP"; exit 0; fi
  if grep -q ' SUP_END \| STOP ' "$out"; then echo "WAIT_RESULT SUP_END_OR_STOP"; exit 0; fi
  if grep -q ' CHAIN_END ' "$out"; then echo "WAIT_RESULT CHAIN_END"; exit 0; fi
  if grep -q '^SUP alive=$' "$out"; then echo "WAIT_RESULT SUP_GONE"; exit 0; fi
done
echo "WAIT_RESULT MAX_LOOKS"
