nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv
R=/tmp3/thsxw_mtr_formal
C=$R/mtr08_chain_r2
A=$R/mig08_acceptance_20261213
K=$R/control/cl829-mtr-nuplan-s20261008
O=$R/runs/cl829-mtr-nuplan-s20261008-a0001
date -Is
echo "== chain.log"; tail -n 12 $C/state_08/chain.log | cut -c1-900
echo "== chain stderr"; cat $C/chain_08_02.err $C/state_08/accept.stderr
echo "== CHAIN_DONE"; cat $C/state_08/CHAIN_DONE.json 2>/dev/null; echo
echo "== result"; sha256sum $A/state/ACCEPTANCE_RESULT.json 2>&1; cat $A/state/ACCEPTANCE_RESULT.json 2>/dev/null
echo "== auto resume 08"; for p in $R/mtr0708_resume/state*/*08* $R/mtr0708_resume/*08*; do [ -e "$p" ] && ls -ld "$p"; done; find $R/mtr0708_resume -maxdepth 4 -name "*.log" -newermt "2026-12-13 14:00" -exec sh -c 'echo "-- $1"; tail -n 3 "$1" | cut -c1-500' _ {} \;
echo "== control"; ls -la $K; ls -la $K/runner-cl829-mtr-nuplan-s20261008-a0001 2>&1
echo "== run"; ls -la $O $O/runs/* 2>&1 | head -60
for f in $O/runs/*/step_log_rank0.jsonl $O/runs/*/timing_rank0.jsonl; do echo "-- $f $(wc -l < $f)"; head -n 2 $f | cut -c1-500; tail -n 2 $f | cut -c1-500; done
pgrep -af "chain_mtr.py --seed|accept_mig08.py --mode|auto_resume_142|entry_launcher|train_entry" | cut -c1-260
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
df -B1G --output=avail /tmp3 | tail -1
date -Is
