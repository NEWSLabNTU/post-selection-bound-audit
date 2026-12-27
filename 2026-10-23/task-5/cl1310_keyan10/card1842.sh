set -eu
date -Is
hostname
uptime -s
nvidia-smi -i 0 --query-gpu=index,uuid,driver_version,memory.free,utilization.gpu --format=csv
nvidia-smi -i 0 --query-compute-apps=pid,process_name,used_memory --format=csv
ps -p 857064 -o pid,comm,etime,stat || :
cd /home/thsxw/cl1286_mtr06_gpu0
test ! -e before_cuda_restore_cl1310
flock -n process.lock true
date -Is
