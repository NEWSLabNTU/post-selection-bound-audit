set -u
date -Is
hostname
nvidia-smi --query-gpu=index,uuid,name,utilization.gpu,memory.used,memory.free --format=csv
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_gpu_memory --format=csv
for p in $(nvidia-smi --query-compute-apps=pid --format=csv,noheader,nounits | sort -u);do
 if [ "$(ps -o uid= -p "$p" | tr -d ' ')" = "$(id -u)" ];then ps -p "$p" -o pid,ppid,etime,comm;readlink /proc/"$p"/cwd; fi
done
tmux list-sessions -F '#S' 2>&1 || :
df -B1 /home/thsxw /mnt/p5plus /mnt/evo /mnt/disk1 /var/tmp 2>/dev/null || :
free -b | head -2
date -Is
