nvidia-smi --query-gpu=index,memory.used --format=csv
# Read-only wait of at most 9 minutes for seed 08's terminal record, one look every 5 seconds.
R=/tmp3/thsxw_mtr_formal
J=$R/control/cl829-mtr-nuplan-s20261008/runner-cl829-mtr-nuplan-s20261008-a0001
for i in $(seq 1 108); do
  if test -f $J/terminal.json; then date -Is; cat $J/terminal.json; echo; echo ENDED; break; fi
  sleep 5
done
tail -n 1 $R/runs/cl829-mtr-nuplan-s20261008-a0001/runs/*/timing_rank0.jsonl | cut -c1-120
ls -l $R/runs/cl829-mtr-nuplan-s20261008-a0001/checkpoints
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Is
echo WAIT_DONE
