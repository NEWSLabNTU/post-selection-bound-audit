# PC side: reads the state with read_all_s07_s06.sh (read only) once at the start and then every 60 minutes, one new record each time.
# Ends when the comparison of seed 06 has ended (the last step), when either comparison was not run, when the chain stops,
# when a job is continued after a failure, or after 24 readings.  Usage: bash watch_all_s07_s06_pc.sh   (test: ... test RECORD)
state_of() {  # $1 = record file; prints why to end, or WAIT
  if grep -q 'FULL_NOT_RUN' "$1"; then echo FULL_NOT_RUN
  elif grep -q 'CHAIN_STOPPED\|prod_certificate_s07 NOT_READ_BACK' "$1"; then echo CHAIN_STOPPED
  elif grep -q 'start prod_[a-z]*_s07 .*failures [1-9]' "$1"; then echo CONTINUED_AFTER_FAILURE
  elif [ "$(sed -n '/^== full comparison 06/,$p' "$1" | grep -c 'FULL_EXIT')" -ge 1 ]; then echo ALL_ENDED
  else echo WAIT; fi
}
if [ "$1" = test ]; then state_of "$2"; exit 0; fi
cd 'D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212' || exit 2
PY=/c/Users/12254/AppData/Local/Programs/Python/Python39/python.exe
for i in $(seq -w 1 24); do
  R=s07_all_watch_$i.txt
  $PY -B tools/run118.py 'D:/Codex/2026-10-23/task-5/cl1332_mtr_nuplan_118/exec/remote/read_all_s07_s06.sh' $R --timeout 300 > /dev/null 2>&1
  F=records/$R
  S=NO_READING
  if grep -q '^READ_END' "$F" 2>/dev/null; then S=$(state_of "$F"); fi
  echo "$(date '+%F %T') $R $S $(grep -h '"event": "progress"' "$F" 2>/dev/null | tail -n 1 | cut -c1-150)"
  case $S in WAIT|NO_READING) sleep 3600;; *) break;; esac
done
