# local waiter, read only: one look every 8 minutes; ends when the 08 checks with diagnosis and the 07 write-back have both ended, after three failed looks in a row, or after 4 hours
cd /d/Codex/2026-10-23/task-5/cl1332_mtr_nuplan_118/exec/score_gates
bad=0
for i in $(seq -w 1 30); do
  sleep 480
  out=$("/c/Program Files/Git/bin/bash.exe" look.sh wait08_$i look_wait08.sh)
  if echo "$out" | grep -q LOOK_END; then bad=0; else bad=$((bad+1)); fi
  echo "$(date '+%F %T') look $i bad $bad: $(echo "$out" | grep MARK_ | tr '\n' ' ')"
  [ $bad -ge 3 ] && { echo THREE_FAILED_LOOKS; exit 2; }
  if echo "$out" | grep -q MARK_NO_08_PROCESS && echo "$out" | grep -q MARK_NO_WRITEBACK_PROCESS; then echo "$out"; echo BOTH_ENDED; exit 0; fi
done
echo TIME_LIMIT; exit 3
