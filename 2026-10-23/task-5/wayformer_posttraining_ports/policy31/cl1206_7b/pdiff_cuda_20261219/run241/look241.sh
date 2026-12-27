nvidia-smi
set -u
hostname; date '+%F %T %z'
echo '== compute processes'
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_gpu_memory --format=csv
nvidia-smi --query-gpu=index,memory.total,memory.used,memory.free,utilization.gpu --format=csv
for p in $(nvidia-smi --query-compute-apps=pid --format=csv,noheader); do ps -o pid=,user=,lstart=,etime=,args= -p "$p" | cut -c1-240; done
echo '== processes naming HP07-a05'
ps -eo pid=,ppid=,user=,etime=,args= | grep 'HP07-a05' | grep -v grep | cut -c1-220
echo '== home bytes'
df -B1 --output=source,size,used,avail,target /home
echo '== our root'
ls -ld /home/thsxw/cl788/wfpdiff_cuda_standin
echo '== end'
date '+%F %T %z'
