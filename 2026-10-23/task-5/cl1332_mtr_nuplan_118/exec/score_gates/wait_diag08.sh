cd /d/Codex/2026-10-23/task-5/cl1332_mtr_nuplan_118/exec/score_gates
for i in $(seq 1 40); do
  o=$("/c/Program Files/Git/bin/bash.exe" look.sh diag08w_$(printf %02d $i) diag08_state.sh 2>&1)
  echo "$(date '+%H:%M:%S') look $i $(echo "$o" | grep "K6a\|DIAG_ALL\|pass" | tail -2 | tr '\n' ' ' | cut -c1-300)"
  echo "$o" | grep -q "DIAG_ALL_END" && { echo FOUND; exit 0; }
  sleep 200
done
echo GAVE_UP
