set -u
# Read-only: who uses the CPUs of 241 now (research 11). Process table only.
date +%FT%T%z; nproc; uptime
ps -eo user:14,pid,psr,etimes,pcpu,rss,comm --sort=-pcpu | head -22
echo == ours
ps -u thsxw -o pid,etimes,pcpu,rss,args --sort=-pcpu | cut -c1-190 | head -14
nvidia-smi --query-gpu=index,utilization.gpu,memory.used --format=csv,noheader
