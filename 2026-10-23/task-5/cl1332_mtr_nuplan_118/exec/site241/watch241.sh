# one look every 5 minutes at everything of mine on 241; ends when a stage named in $1 (regex over the state lines) is reached, or a failure appears
cd /d/Codex/2026-10-23/task-5/cl1332_mtr_nuplan_118/exec/site241
for i in $(seq 1 ${2:-60}); do
  o=$(timeout 90 "/c/Program Files/Git/bin/bash.exe" go241.sh all_state.sh 2>/dev/null | grep "^[a-z0-9]*: \|^20")
  echo "look $i"; echo "$o"
  echo "$o" | grep -qE "$1| [1-9][0-9]* fail" && { echo FOUND; exit 0; }
  sleep $((290 + RANDOM % 25))
done
echo GAVE_UP
