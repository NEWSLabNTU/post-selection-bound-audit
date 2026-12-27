cd /d/Codex/2026-10-23/task-5/cl1332_mtr_nuplan_118/exec/score_gates
for i in $(seq 1 60); do
  o=$("/c/Program Files/Git/bin/bash.exe" look.sh k7wb_$(printf %02d $i) read_k7cause08_a02.sh 2>&1)
  echo "$(date '+%H:%M:%S') look $i $(echo "$o" | sed -n '/== RUN.log/,/== /p' | grep "START\|EXIT\|ALL_END" | tail -2 | tr '\n' ' ') $(echo "$o" | grep '^{' | tail -1 | cut -c1-160)"
  echo "$o" | grep -q "ALL_END" && { echo FOUND; exit 0; }
  sleep 120
done
echo GAVE_UP
