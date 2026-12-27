cd /d/Codex/2026-10-23/task-5/cl1332_mtr_nuplan_118/exec/site241
for i in $(seq 1 40); do
  o=$(timeout 90 "/c/Program Files/Git/bin/bash.exe" go241.sh c32_n6.sh 2>/dev/null)
  echo "look $i $(date +%T)"; echo "$o" | grep -E "FACT|COST join|FAIL|RESULT|Error" | tail -n 6 | cut -c1-300
  echo "$o" | grep -qE "^RESULT|Error|Traceback" && { echo FOUND; exit 0; }
  sleep 150
done
echo GAVE_UP
