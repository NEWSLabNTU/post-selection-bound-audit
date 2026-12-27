nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
# read only
echo "NOW $(date -Is)"; J=/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243; cat $J/s0/extract.log | cut -c1-500; tail -3 /mnt/disk1/thsxw/cl1167_ndpnet_repeat243/job.log | cut -c1-240; wc -l /mnt/disk1/thsxw/cl1167_ndpnet_repeat243/runs/a_20261007_p1_t1/timing.jsonl; ps -u thsxw -o pid=,etimes=,args= | grep "start60\|cl1169\|cl1180" | grep -v grep | cut -c1-200; nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader
