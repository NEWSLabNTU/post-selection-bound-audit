nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
# read only
echo "NOW $(date -Is)"; J=/mnt/disk1/thsxw/cl1167_ndpnet_repeat243; tail -3 $J/job.log | cut -c1-260; cat $J/after/after.log; nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader; nvidia-smi --query-compute-apps=pid --format=csv,noheader | while read p; do ps -o user=,lstart= -p $p; done; tmux ls
