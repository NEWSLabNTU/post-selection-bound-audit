set -eu
date -Is
hostname
nvidia-smi -i 0 --query-gpu=index,name,uuid,driver_version,memory.free,utilization.gpu --format=csv
nvidia-smi -i 0 --query-compute-apps=gpu_uuid,used_memory --format=csv
df -B1 --output=target,avail /var/tmp
date -Is
