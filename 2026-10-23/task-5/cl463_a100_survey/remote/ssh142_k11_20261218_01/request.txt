date -Is; hostname
nvidia-smi --query-gpu=index,memory.free,memory.used,utilization.gpu --format=csv,noheader
nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader
ps -p 2751054 -o pid=,etime=,stat=,comm= || echo "pid 2751054 not present"
date -Is
A="/tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261007-a0001"
cd "$A" || exit 1
ls -la --time-style=long-iso . | cut -c1-160
cd "$A/runs" || exit 1
for f in */timing_rank0.jsonl; do echo "$f"; wc -l "$f"; ls -l --time-style=full-iso "$f"; grep -E '"batch_idx"[ :]+0[,}]' "$f" | tail -3 | grep -Eo '"(epoch|batch_idx|end_s)"[ :]+[.0-9]+'; tail -1 "$f" | grep -Eo '"(epoch|batch_idx|end_s)"[ :]+[.0-9]+'; done
df -B1 --output=source,avail,target /tmp3 /home
date -Is
