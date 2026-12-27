# one look every 6 minutes at the 08 production on 118; ends when the pattern $1 is in the output, or after $2 looks
cd /d/Codex/2026-10-23/task-5/cl1332_mtr_nuplan_118/exec
for i in $(seq 1 ${2:-40}); do
  o=$(timeout 110 "/c/Program Files/Git/bin/bash.exe" score_gates/look.sh prod08_w_$(date +%d%H%M) prod08_speed.sh 2>/dev/null)
  echo "look $i $(date +%T)"; echo "$o" | grep -E "start prod|end prod|CHAIN|\"event\"|Traceback|Error" | tail -n 5 | cut -c1-220
  echo "$o" | grep -qE "$1|CHAIN_STOPPED|Traceback" && { echo FOUND; exit 0; }
  sleep 360
done
echo GAVE_UP
