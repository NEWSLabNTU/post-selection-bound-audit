nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
echo "NOW $(date -Is)"
J=/home/thsxw/dense_n1zero118_20261213
tmux ls
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
df -B1 --output=target,avail /
grep -v '^PASS\|VERSIONS' "$J/job.log" | cut -c1-1100 | tail -40
for d in "$J"/runs/*/; do echo "$d $(grep -c window_setup "$d/timing.jsonl")"; done | tail -6
ls "$J/done" | tr '\n' ' '; ls "$J"
