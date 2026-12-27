date -Is
nvidia-smi --query-gpu=index,uuid,name,memory.free,memory.used,utilization.gpu --format=csv
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv
ps -p 1550413,1550414,1550415 -o pid,comm,etime,stat
free -b
date -Is
