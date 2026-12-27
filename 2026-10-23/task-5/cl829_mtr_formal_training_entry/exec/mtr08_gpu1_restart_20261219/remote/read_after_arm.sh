nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# Read-only: the armed chain and watcher of seed 08 attempt a0002, and seed 07 beside them.
R=/tmp3/thsxw_mtr_formal
B=$R/mtr08_gpu1_20261219
K=$R/control/cl829-mtr-nuplan-s20261008-gpu1
date -Is
pgrep -af "FACTS_S08_A0002.json|CHAIN_FACTS.json|FACTS_S07.json|launch_07_a0001.py|launch_08_a0002.py"
echo "== chain"; tail -n 6 $B/state_chain/chain.log | cut -c1-900; cat $B/state_chain/CHAIN_DONE.json 2>/dev/null; cat $B/chain_stdout.txt
echo "== watcher"; tail -n 4 $B/state_resume/watch.log | cut -c1-500; cat $B/state_resume/WATCH_DONE.json 2>/dev/null; cat $B/watch_stdout.txt
echo "== attempt a0002"; ls -la $K; for f in admission training terminal; do cat $K/runner-cl829-mtr-nuplan-s20261008-a0002/$f.json 2>/dev/null; echo; done
for f in $R/runs/cl829-mtr-nuplan-s20261008-a0002/runs/*/step_log_rank0.jsonl; do test -f "$f" && { head -n 1 "$f" | cut -c1-160; tail -n 1 "$f" | cut -c1-160; }; done
echo "== seed 07"; for f in $R/runs/cl829-mtr-nuplan-s20261007-a*/runs/*/step_log_rank0.jsonl; do tail -n 1 "$f" | cut -c1-120; done; ls $R/runs/cl829-mtr-nuplan-s20261007-a*/runs/*/run_end_record.json 2>/dev/null
echo READ_AFTER_ARM_DONE
