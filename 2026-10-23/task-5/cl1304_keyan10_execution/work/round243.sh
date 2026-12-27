date -Is
nvidia-smi --query-gpu=index,uuid,name,memory.free,memory.used,utilization.gpu --format=csv
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv
free -b
cd /mnt/disk1/thsxw/cl1180_ndpnet_n1zero243 || exit 1
ls done |cut -c1-11 |sort |uniq -c
for f in job_N1.log job_N2_06.log; do
echo "$f"
grep -n ' SHARD_RC ' "$f" | tail -6 | cut -c1-136
grep -n ' SHARD_START ' "$f" |tail -1 |cut -c1-150
grep -n ' GATE_R_HIT ' "$f" |cut -c1-427
tail -2 "$f" |cut -c1-210
done
date -Is
