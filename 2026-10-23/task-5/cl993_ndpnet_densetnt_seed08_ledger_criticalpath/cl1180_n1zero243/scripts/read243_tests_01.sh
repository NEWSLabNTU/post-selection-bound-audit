nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
# read only
echo "NOW $(date -Is)"; J=/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243; cat $J/tests/t01.log; cat $J/tests/t01/test_runner.txt; grep -v "^EXTRACTED" $J/s0/extract.log; tail -1 /mnt/disk1/thsxw/cl1167_ndpnet_repeat243/job.log | cut -c1-200; nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader; pgrep -af start60.py | cut -c1-160
