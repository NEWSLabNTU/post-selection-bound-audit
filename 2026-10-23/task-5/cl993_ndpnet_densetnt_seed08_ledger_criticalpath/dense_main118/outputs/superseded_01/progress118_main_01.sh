nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# read only
date -Is; nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv,noheader; df -B1 --output=avail,target / /mnt/renegade; J=/home/thsxw/dense_main118_20261214
echo "shards done $(ls $J/done | grep -c _s) of 36"; grep -v "SHARD_CHECK" $J/job.log | tail -14 | cut -c1-260; grep "SHARD_CHECK" $J/job.log | tail -4 | cut -c1-330; tail -2 /home/thsxw/cl1148_ctrain/full.log; tmux ls
