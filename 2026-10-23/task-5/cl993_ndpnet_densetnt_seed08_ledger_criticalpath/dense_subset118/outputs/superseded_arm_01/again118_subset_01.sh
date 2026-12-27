nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
set -eu
J=/home/thsxw/dense_subset118_20261214; echo "START $(date -Is)"; nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv,noheader; df -B1 --output=avail / | tail -1
if tmux has-session -t "=dense_subset118" 2>/dev/null; then echo "REFUSED: session dense_subset118 exists"; exit 1; fi
# start again after a stop: finished shards are kept. Refuses while a YIELD file is there; give the card back first by renaming it.
if test -e "$J/YIELD"; then echo "REFUSED: YIELD exists"; exit 1; fi
cd "$J"; sha256sum -c --quiet SUMS; bash code/subset_job.sh check
tmux new-session -d -s dense_subset118 "bash $J/code/subset_job.sh >> $J/job.log 2>&1"
sleep 20; tail -12 "$J/job.log" | cut -c1-400; tmux ls; echo "END $(date -Is)"
