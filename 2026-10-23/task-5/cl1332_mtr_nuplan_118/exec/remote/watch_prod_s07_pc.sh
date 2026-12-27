# PC side: reads the state of the seed-07 production every 90 minutes with read_prod_s07.sh (read only), one new record each time.
# Ends when the certificate ledger is read back, when the chain stops, when a job is continued after a failure, or after 28 readings.
cd 'D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212' || exit 2
PY=/c/Users/12254/AppData/Local/Programs/Python/Python39/python.exe
for i in $(seq -w 1 28); do
  sleep 5400
  R=s07_prod_watch_$i.txt
  $PY -B tools/run118.py 'D:/Codex/2026-10-23/task-5/cl1332_mtr_nuplan_118/exec/remote/read_prod_s07.sh' $R --timeout 300 > /dev/null 2>&1
  F=records/$R
  echo "$R $(grep -h '"event": "progress"' $F 2>/dev/null | tail -n 1 | cut -c1-150)"
  if grep -q 'prod_certificate_s07 \(READBACK_EXIT\|NOT_READ_BACK\)\|CHAIN_STOPPED' $F 2>/dev/null; then echo ENDED; break; fi
  if grep -q 'start prod_certificate_s07 .*failures [1-9]' $F 2>/dev/null; then echo CONTINUED_AFTER_FAILURE; break; fi
done
cat "$F"
