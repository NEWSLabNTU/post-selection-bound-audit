# usage: bash watch_events.sh "EVENTS seen so far" MAX_LOOKS      one look every 6 minutes; ends when the list of finished things differs from the one given
cd /d/Codex/2026-10-23/task-5/cl1332_mtr_nuplan_118/exec/site241
for i in $(seq 1 ${2:-100}); do
  o=$(timeout 60 "/c/Program Files/Git/bin/bash.exe" go241.sh c35_events.sh 2>/dev/null | grep "^EVENTS\| n6 ")
  echo "$o"; s=$(echo "$o" | grep "^EVENTS")
  [ -n "$s" ] && [ "$s" != "$1" ] && { echo CHANGED; exit 0; }
  sleep 360
done
echo GAVE_UP
