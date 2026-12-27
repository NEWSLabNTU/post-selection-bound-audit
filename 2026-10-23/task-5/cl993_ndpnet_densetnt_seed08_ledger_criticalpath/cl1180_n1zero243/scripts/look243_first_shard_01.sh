nvidia-smi --query-gpu=memory.used,memory.free,utilization.gpu --format=csv,noheader
# read only: the whole check line of the first finished shard of zero N1
J=/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243; date -Is; grep -E "SHARD_CHECK" $J/job_N1.log | fold -w 400; ls $J; ls $J/done 2>/dev/null | head
