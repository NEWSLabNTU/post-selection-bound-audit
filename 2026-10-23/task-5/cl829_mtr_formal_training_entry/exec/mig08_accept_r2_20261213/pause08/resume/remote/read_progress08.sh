nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
# Read-only, small files only: has seed 08 ended?
R=/tmp3/thsxw_mtr_formal
O=$R/runs/cl829-mtr-nuplan-s20261008-a0001
date -Is
cat $R/control/cl829-mtr-nuplan-s20261008/runner-cl829-mtr-nuplan-s20261008-a0001/terminal.json 2>/dev/null || echo not_ended; echo
tail -n 1 $O/runs/*/timing_rank0.jsonl | cut -c1-160
ls -l $O/checkpoints 2>/dev/null; tail -n 3 $O/runs/*/run_events.jsonl | cut -c1-400
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
echo READ_DONE
