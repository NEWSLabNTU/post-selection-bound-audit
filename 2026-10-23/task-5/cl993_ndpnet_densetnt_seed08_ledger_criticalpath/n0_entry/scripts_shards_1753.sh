nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
M=/home/thsxw/dense_main118_20261214
date '+%F %T'; grep -E ' SHARD_(START|RC|CHECK) ' $M/job.log | awk '{print $1,$2,$3,$4}' | cut -c1-120
