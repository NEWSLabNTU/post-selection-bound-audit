nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1077 on 118: start (or start again after a stop) the shard job in a new tmux session.
set -eu
J=/home/thsxw/dense_n1zero118_20261213
echo "START $(date -Is)"
test -e "$J/code/n1zero_job_02.sh"; test -e "$J/rows/s0_rows_20261008.gz"
if tmux has-session -t "=dense_n1zero118" 2>/dev/null; then echo "REFUSED: session dense_n1zero118 exists"; exit 1; fi
nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv,noheader
tmux new-session -d -s dense_n1zero118 "bash $J/code/n1zero_job_02.sh $J >> $J/job.log 2>&1"
sleep 45
tmux ls
grep -v '^PASS digest' "$J/job.log" | cut -c1-300
echo "END $(date -Is)"
