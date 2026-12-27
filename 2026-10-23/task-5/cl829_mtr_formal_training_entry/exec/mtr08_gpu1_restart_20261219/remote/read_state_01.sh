nvidia-smi --query-gpu=index,uuid,pci.bus_id,name,mig.mode.current,memory.used,utilization.gpu --format=csv
# Read-only, small files only (no checkpoint is read): seed 07's state, GPU1's identity, seed 08's earlier attempt, armed programs.
date -Is
nvidia-smi -L
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
R=/tmp3/thsxw_mtr_formal
echo "== own processes"
ps -eo pid,ppid,lstart,etimes,stat,args -u thsxw | grep -E "chain_mtr|auto_resume|entry_launcher|launch_0|resume_after|MTR_NUPLAN|thsxw_wf|python" | grep -v grep | cut -c1-330 | head -40
echo "== tmux"; tmux ls 2>&1
for S in 07 08; do
  echo "=== seed $S control"; ls -la --time-style=+%m-%dT%H:%M:%S $R/control/cl829-mtr-nuplan-s202610$S
  for J in $R/control/cl829-mtr-nuplan-s202610$S/runner-*; do echo "-- $J"; ls -la --time-style=+%m-%dT%H:%M:%S $J; for f in runner.json admission.json training.json terminal.json; do test -f $J/$f && { echo "$f:"; cat $J/$f; echo; }; done; tail -c 600 $J/stderr.log 2>/dev/null; echo; done
  echo "=== seed $S runs"; ls -d $R/runs/cl829-mtr-nuplan-s202610$S*
  for O in $R/runs/cl829-mtr-nuplan-s202610$S*; do echo "-- $O"; ls -la --time-style=+%m-%dT%H:%M:%S $O $O/checkpoints | tail -60; ls $O/runs/*/ ; for f in $O/runs/*/timing_rank0.jsonl $O/runs/*/step_log_rank0.jsonl; do echo "$f"; head -n 1 $f | cut -c1-300; tail -n 1 $f | cut -c1-300; done; tail -n 2 $O/runs/*/run_events.jsonl | cut -c1-500; cat $O/runs/*/run_end_record.json 2>/dev/null; done
  ls -la --time-style=+%m-%dT%H:%M:%S /home/thsxw/labdrive_home/mtr_formal/nuplan/202610$S | tail -50
done
echo "== chain state"; ls -laR --time-style=+%m-%dT%H:%M:%S $R/mtr0708_chain | head -60; tail -n 4 $R/mtr0708_chain/state_07/chain.log | cut -c1-700; cat $R/mtr0708_chain/state_07/CHAIN_DONE.json
echo "== resume state"; ls -la --time-style=+%m-%dT%H:%M:%S $R/mtr0708_resume $R/mtr0708_resume/state_*; tail -n 4 $R/mtr0708_resume/state_07/watch.log | cut -c1-500
df -h /tmp3 /home/thsxw/labdrive_home; free -g | head -2
date -Is
echo READ_DONE
