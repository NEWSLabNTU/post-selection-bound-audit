nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
set -u
R=/mnt/disk1/thsxw/cl680_mtr_pilot
echo "CLOCK $(date -Iseconds) LOADAVG $(cat /proc/loadavg)"
echo '== my processes (p1_keys / p5_count / mtr_build)'
ps -u "$(id -un)" -o pid,ppid,etimes,ni,stat,pcpu,rss,args | grep -E 'p1_keys|p5_count|mtr_build' | grep -v grep | cut -c1-220
echo '== task dir top'
ls -la "$R" "$R/a"
ls -la "$R/a/p5" 2>&1 | head -20
