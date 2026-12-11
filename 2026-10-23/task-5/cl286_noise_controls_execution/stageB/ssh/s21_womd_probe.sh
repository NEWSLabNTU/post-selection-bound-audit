# CL286 s21: read-only probe of PID 588710, GPU processes, WOMD training and /mnt/evo free space. Changes nothing.
date -Ins
echo "=== 588710"
ps -o user,pid,ppid,lstart,etime,ni,pcpu,cmd -ww -p 588710
readlink /proc/588710/cwd 2>&1
tr '\0' ' ' < /proc/588710/cmdline 2>&1; echo
ls -l /proc/588710/fd 2>/dev/null | grep -vE 'socket|pipe|/dev/|anon_inode' | awk '{print $NF}' | sort -u | head -40
echo "=== gpu apps"
nvidia-smi --query-compute-apps=gpu_bus_id,pid,process_name,used_memory --format=csv,noheader
for p in $(nvidia-smi --query-compute-apps=pid --format=csv,noheader); do ps -o user=,pid=,lstart=,etime=,cmd= -ww -p $p | cut -c1-400; done
echo "=== womd/waymo processes"
ps -eo user,pid,ppid,lstart,etime,cmd -ww | grep -iE 'womd|waymo|20261008' | grep -v grep | cut -c1-400
echo "=== df"
df -B1 /mnt/evo /home
df -h /mnt/evo /home
echo === end
