#!/usr/bin/env bash
# CL447: run watch v6's whole poll on substitute inputs (no SSH) before it replaces v5.
#   clean -> 0, slow -> 0, unverified -> 5 (case 1), failed -> 5 (case 2)
# argv: <cl447 dir> <stored state prefix (no extension)> <log> <new scratch dir>
set -u -C
B=$1; S=$2; LOG=$3; X=$4
mkdir "$X" || exit 4
mkdir "$X/logs"
python -B "$B/code/watch_v6/make_substitute_logs_v1.py" "$LOG" "$X/logs" || exit 4
bad=0
for c in clean slow unverified failed; do
  case $c in clean|slow) want=0 ;; *) want=5 ;; esac
  python -B "$B/code/watch_v6/make_watch_v6.py" "$B/remote/watch_v3g_v6.sh" "$X/watch_$c.sh" --substitute "$S.txt" "$S.b64" "$X/logs/$c.log" "$X/out_$c" > "$X/make_$c.txt" || exit 4
  bash "$X/watch_$c.sh" > "$X/run_$c.txt" 2>&1
  got=$?
  if [ "$got" = "$want" ]; then r=OK; else r=BAD; bad=1; fi
  echo "case=$c want=$want got=$got $r"
  sed 's/^/    /' "$X/run_$c.txt"
done
echo "REHEARSAL $([ $bad = 0 ] && echo PASS || echo FAIL)"
exit $bad
