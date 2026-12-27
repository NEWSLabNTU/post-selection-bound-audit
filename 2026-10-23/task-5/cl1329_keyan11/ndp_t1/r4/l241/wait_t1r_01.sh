#!/usr/bin/env bash
# Local waiter (PC, Git Bash). Read-only: every PERIOD seconds it runs t1r_look.sh on 241
# through ssh_log.py and stops when the look shows an exit record for the named root
# (EXIT line not "none"), or after MAXN looks. It starts, stops and writes nothing on 241.
# Usage: wait_t1r_01.sh <root tag r01|r02> <period s> <max looks>
set -u
TAG="$1"; PERIOD="$2"; MAXN="$3"
HERE="$(cd "$(dirname "$0")" && pwd)"
PY="C:/Users/12254/AppData/Local/Programs/Python/Python39/python.exe"
SSH="D:/Codex/2026-10-23/task-5/cl131_post_seed2_tools/phase_b/ssh_log.py"
n=0
while [ "$n" -lt "$MAXN" ]; do
  sleep "$PERIOD"
  n=$((n+1))
  stamp="$(date '+%m%d%H%M%S')"
  out="$HERE/t1r_look_w${stamp}.txt"
  "$PY" -I -B -X utf8 "$SSH" 10.4.42.241 --script "$HERE/t1r_look.sh" > "$out" 2>&1
  rc=$?
  ex="$(awk -v t="== NDPNet-T1-REHEARSAL-${TAG} present" '$0==t{f=1;next} /^== /{f=0} f&&/^EXIT /{print; exit}' "$out")"
  echo "LOOK $(date '+%H:%M:%S') rc=$rc file=$(basename "$out") ${ex:-EXIT unread}"
  if [ "$rc" -eq 0 ] && [ -n "$ex" ] && [ "$ex" != "EXIT none" ]; then
    echo "WAIT_RESULT EXITED $TAG"
    exit 0
  fi
done
echo "WAIT_RESULT MAX_LOOKS"
