date -Is
nvidia-smi --query-gpu=index,uuid,name,memory.free,memory.used,utilization.gpu --format=csv
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv
free -b
df -B1 /home /mnt/renegade /home/thsxw/labdrive_home
ls -ld /home/thsxw /mnt/renegade/thsxw /home/thsxw/labdrive_home
cd /home/thsxw/dense_subset118_20261214 || exit 1
grep -nE ' (SEED_TOTAL|JOB_END|LANE_END|WORKER_END) ' job.log | cut -c1-1250
ls done | cut -c1-8 |sort |uniq -c
grep -n 'SHARD_RC' job.log | tail -12 |cut -c1-158
grep -n 'SHARD_START' job.log |tail -4 |cut -c1-125
tail -2 job.log |cut -c1-194
date -Is
