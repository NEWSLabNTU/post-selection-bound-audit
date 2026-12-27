date -Is
nvidia-smi --query-gpu=index,uuid,name,memory.free,memory.used,utilization.gpu --format=csv
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv
free -b
cd /mnt/disk1/thsxw/cl1180_ndpnet_n1zero243 || exit 1
ls done |cut -c1-11 |sort |uniq -c
for f in job_N1.log job_N2_06.log; do echo "$f";grep -n ' SHARD_RC ' "$f" |tail -4 |cut -c1-134; grep -n ' SHARD_START ' "$f" |tail -3 |cut -c1-134; tail -1 "$f" |cut -c1-200;done
sed -n '11,12p' job_N2_06.log
tail -n 3 parallel06_01/takeover.log | cut -c1-180
date -Is
