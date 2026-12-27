nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader; nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
R=/tmp3/thsxw_mtr_formal
C=$R/mtr0708_chain
date -Is
pgrep -af "chain_mtr.py --seed|accept_mig08.py|launch_0[78]_a0001.py"
for s in 08 07; do echo "== chain $s"; tail -n 12 $C/state_$s/chain.log | cut -c1-900; cat $C/state_$s/CHAIN_DONE.json 2>/dev/null; tail -c 400 $C/chain_$s.err; done
echo "== MIG acceptance"
tail -n 30 $R/mig08_acceptance_20261206/state/accept.log 2>/dev/null | cut -c1-900
cat $R/mig08_acceptance_20261206/state/ACCEPTANCE_RESULT.json 2>/dev/null
for s in 08 07; do
  I=cl829-mtr-nuplan-s202610$s
  echo "== run $s"
  ls -la $R/control/$I 2>/dev/null | tail -n +4
  cat $R/control/$I/runner-$I-a0001/admission.json $R/control/$I/runner-$I-a0001/terminal.json 2>/dev/null; echo
  tail -c 800 $R/control/$I/runner-$I-a0001/stderr.log 2>/dev/null
  for f in $R/runs/$I-a0001/runs/*/; do grep -h '"gpu_bus_checked"\|"kind":"device"' "$f/run_events.jsonl" 2>/dev/null | head -2; head -n 1 "$f/step_log_rank0.jsonl" 2>/dev/null | cut -c1-200; tail -n 1 "$f/step_log_rank0.jsonl" 2>/dev/null | cut -c1-200; stat -c '%y %n' "$f/step_log_rank0.jsonl" 2>/dev/null; done
  grep -h '"kind":"checkpoint_complete"\|"kind": "checkpoint_complete"' $R/runs/$I-a0001/RUN_LINEAGE.jsonl 2>/dev/null | cut -c1-300 | tail -n 3
  ls -la --time-style=full-iso /home/thsxw/labdrive_home/mtr_formal/nuplan/202610$s 2>/dev/null | tail -n 4
done
echo READ_CHAINS_DONE
