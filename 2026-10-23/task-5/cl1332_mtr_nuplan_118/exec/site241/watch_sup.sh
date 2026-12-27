# usage: bash watch_sup.sh MAX_LOOKS      one look every 5 minutes; ends when the supplement has ended or reports a failure
cd /d/Codex/2026-10-23/task-5/cl1332_mtr_nuplan_118/exec/site241
for i in $(seq 1 ${1:-60}); do
  o=$(timeout 60 "/c/Program Files/Git/bin/bash.exe" go241.sh c45_sup_events.sh 2>/dev/null | grep "^EVENTS\| sup ")
  echo "$o"
  echo "$o" | grep -q "^EVENTS.* sup\|SUPFAIL" && { echo CHANGED; exit 0; }
  sleep 300
done
echo GAVE_UP
