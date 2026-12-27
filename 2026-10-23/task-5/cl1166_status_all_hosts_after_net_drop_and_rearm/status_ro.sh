nvidia-smi --query-gpu=index,name,memory.used,memory.total,utilization.gpu --format=csv,noheader
echo "== host $(hostname) $(date -Iseconds) up $(uptime -s)"
echo "== compute apps"
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
for p in $(nvidia-smi --query-compute-apps=pid --format=csv,noheader); do ps -o user=,pid=,etime=,args= -p "$p" | cut -c1-230; done
echo "== own processes"
ps -ww -u "$(id -un)" -o pid=,ppid=,etime=,stat=,args= | grep -v -E ' (ps|grep|cut|sshd:|bash --noprofile|-bash|sftp-server|\(sd-pam\)|/lib/systemd/systemd)' | cut -c1-260
echo "== tmux"
tmux ls 2>&1 | cut -c1-200
echo "== disks"
df -B1G --output=target,avail / /home /mnt/evo /mnt/disk1 /mnt/p5plus /tmp 2>/dev/null
echo "== who"
who -b
echo "== end"
