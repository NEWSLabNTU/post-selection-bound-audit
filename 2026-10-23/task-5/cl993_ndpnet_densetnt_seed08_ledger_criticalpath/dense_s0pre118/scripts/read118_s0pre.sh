nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# Read-only on 118: progress of the two CL1076 jobs.
J=/home/thsxw/dense_s0pre118_20261213
echo "NOW $(date -Is)"; tmux ls 2>&1
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
cut -c1-400 "$J/job.log"; echo "== checks"; cut -c1-900 "$J/checks.log"; cat "$J/checks/steps.txt" 2>/dev/null
for r in "$J"/runs/*/; do echo "$r windows $(grep -c window_setup "$r/timing.jsonl" 2>/dev/null)"; done
ls "$J"
