nvidia-smi --query-gpu=index,memory.used --format=csv
# Read-only wait: one look a minute for seed 08's terminal record; prints progress every minute so that the connection is not silent.  Ends by itself.
R=/tmp3/thsxw_mtr_formal
J=$R/control/cl829-mtr-nuplan-s20261008/runner-cl829-mtr-nuplan-s20261008-a0001
for i in $(seq 1 115); do
  if test -f $J/terminal.json; then date -Is; cat $J/terminal.json; echo; echo ENDED; exit 0; fi
  echo "$(date +%T) $(tail -n 1 $R/runs/cl829-mtr-nuplan-s20261008-a0001/runs/*/timing_rank0.jsonl | grep -o '"batch_idx":[0-9]*')"
  sleep 60
done
echo STILL_RUNNING
