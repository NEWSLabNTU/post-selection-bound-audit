nvidia-smi --query-gpu=memory.used,memory.free,utilization.gpu --format=csv,noheader
# read only: who is on the card, the speed lines of the zero N1 job, the foreign process that was there
date -Is; nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader; for p in $(nvidia-smi --query-compute-apps=pid --format=csv,noheader); do ps -o pid,user,etime,args -p $p | tail -1 | cut -c1-200; done; ps -o pid,user,etime,args -p 3768193,3788438 | cut -c1-160
J=/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243; grep -E "RATE|SHARD_RC|SHARD_CHECK|GATE|WAIT|CARD" $J/job_N1.log | tail -12 | cut -c1-330; tail -2 $J/job_N1.log | cut -c1-200; df -h $J | tail -1
