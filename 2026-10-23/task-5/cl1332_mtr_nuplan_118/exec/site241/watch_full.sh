# one short look every 4 minutes; ends when both full rehearsals have ended, or on a FAIL line, or after 60 looks
cd /d/Codex/2026-10-23/task-5/cl1332_mtr_nuplan_118/exec/site241
for i in $(seq 1 60); do
  o=$(timeout 60 "/c/Program Files/Git/bin/bash.exe" go241.sh c25_short.sh 2>/dev/null | grep " full06 "); echo "$o"
  echo "$o" | grep -qE "full06 [0-9]+ pass 0 fail [1-9][0-9]* end \| full07 [0-9]+ pass 0 fail [1-9]" && { echo BOTH_ENDED; exit 0; }
  echo "$o" | grep -qE " [1-9][0-9]* fail" && { echo FAIL_SEEN; exit 0; }
  sleep 240
done
echo GAVE_UP
