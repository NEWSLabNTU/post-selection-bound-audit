#!/bin/sh
# read-only look at 241 after the HP07-a04 handback; nothing is written or stopped
date -Is
hostname
uptime
grep -E 'MemTotal|MemAvailable|SwapFree' /proc/meminfo
echo "== gpu"
nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
echo "== compute apps"
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory,process_name --format=csv,noheader
echo "== own account processes"
ps -u "$(id -u)" -o pid=,ppid=,stat=,nlwp=,etimes=,rss=,args= | cut -c1-220
echo "== busiest processes, all accounts"
ps -eo user:12,pid,pcpu,pmem,nlwp,etimes,comm --sort=-pcpu | head -12
echo "== folders"
ls -d /home/thsxw/HP_SYNTH_ONLY_* /home/thsxw/k11_k6_a03 /home/thsxw/womd_recv_v1/DenseTNT_CL1329_E9_a03 2>&1 | head
echo "== home disk"
df -h /home | tail -1
date -Is
