# Read-only look at 118 before the synthetic timing.
date -Is; hostname; uname -rm
grep -m1 '^model name' /proc/cpuinfo; nproc
grep -E '^(MemTotal|MemAvailable|SwapFree|Shmem):' /proc/meminfo
cat /proc/loadavg
df -B1 --output=source,avail,target /home /tmp /dev/shm 2>/dev/null
ps -eo user:12,pid,pcpu,rss,etimes,comm --sort=-pcpu | head -n 12
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader 2>/dev/null || true
for p in /usr/bin/python3 /home/thsxw/miniconda3/bin/python /home/thsxw/miniforge3/bin/python; do
  if test -x "$p"; then "$p" -c "import sys;print(sys.executable,sys.version.split()[0])"; "$p" -c "import numpy;print('numpy',numpy.__version__)" 2>&1 | tail -n 1; fi
done
ls -d /home/thsxw/*/envs/* /home/thsxw/*/*/envs/* 2>/dev/null | head -n 20
command -v gcc cc tmux || true
gcc --version 2>/dev/null | head -n 1
ls -d /home/thsxw/k11_k6sim 2>/dev/null || echo "k11_k6sim absent"
date -Is
