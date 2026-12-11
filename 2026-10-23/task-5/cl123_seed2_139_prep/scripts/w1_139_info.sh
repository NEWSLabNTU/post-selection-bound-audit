#!/usr/bin/env bash
# CL123 W1: 139 host facts (read-only), then create the sandbox directory (the only write).
set -u
export LC_ALL=C
echo "=== gpu (checked first)"; nvidia-smi --query-gpu=index,pci.bus_id,uuid,name,driver_version,memory.used,memory.total,utilization.gpu --format=csv 2>&1
nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv 2>&1
echo "=== hostname"; hostname
echo "=== date"; date -Is
echo "=== uptime"; uptime
echo "=== id"; id -un
echo "=== nproc"; nproc
echo "=== lscpu"; lscpu
echo "=== flags avx512"; grep -m1 '^flags' /proc/cpuinfo | tr ' ' '\n' | grep -E '^(avx512|avx2|fma|amx|avx_vnni)' | sort | tr '\n' ' '; echo
echo "=== free -b"; free -b
echo "=== df"; df -B1 /mnt/wd /home
echo "=== pressure io"; cat /proc/pressure/io
echo "=== loadavg"; cat /proc/loadavg
echo "=== cl118 job processes of this account (job.sh / rsync / sha256sum)"; ps -o pid,pgid,etime,stat,cmd -u "$(id -un)" | grep -E 'job\.sh|rsync|sha256sum' | grep -v grep || echo "none"
echo "=== other users' processes (top 25 by cpu)"; ps -eo user,pid,pcpu,pmem,etime,comm --sort=-pcpu | head -26
echo "=== sandbox dir"
S=/mnt/wd/thsxw/cl123_sbx
SB=/mnt/wd/thsxw/cl123_sbx_b
if [ -e "$S" ]; then
  echo "EXISTS_BEFORE: $S"; ls -la "$S"
  if [ -e "$SB" ]; then echo "EXISTS_BEFORE: $SB too - STOP, no sandbox created"; echo "=== end"; exit 3; fi
  mkdir "$SB" && echo "created $SB"; ls -lad "$SB"
else
  mkdir "$S" && echo "created $S"; ls -lad "$S"
fi
ls -la /mnt/wd/thsxw/
echo "=== end"
