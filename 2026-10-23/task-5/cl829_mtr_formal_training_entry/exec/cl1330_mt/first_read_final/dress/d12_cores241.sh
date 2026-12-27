nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date '+%F %T'
for p in 2099191 2099192 2099193 4017569 3696320 3959026; do echo "$p cores $(awk '/Cpus_allowed_list/{print $2}' /proc/$p/status) now on $(awk '{print $39}' /proc/$p/stat) threads $(ls /proc/$p/task | wc -l) forced switches $(awk '/^nonvol/{print $2}' /proc/$p/status) cgroup $(cat /proc/$p/cgroup | head -1 | cut -c1-80)"; done
for i in 1 2 3; do ps -eLo psr,pid,ni,stat,pcpu,comm --no-headers | awk '$4 ~ /^R/' | sort -n; echo --; sleep 2; done
lscpu -e=CPU,CORE,MAXMHZ | head -26
cat /sys/fs/cgroup/user.slice/cpu.max 2>/dev/null; cat /sys/fs/cgroup/user.slice/user-$(id -u).slice/cpu.max 2>/dev/null
