nvidia-smi --query-gpu=index,utilization.gpu --format=csv,noheader
# CL477 read-only: what limits k_w2 (worker state, CPU share, iowait, sdb activity).
date -Ins; cat /proc/loadavg
WP=""; for p in $(pgrep -u thsxw -f "python -I -B /home/thsxw/cl131/cl308_womd_noise_w1/code/cl308_cpu.py k"); do case "$(cat /proc/$p/comm)" in python*) WP=$p;; esac; done
echo "worker $WP $(ps -o stat=,ni=,pcpu=,time= -p $WP) $(ionice -p $WP)"
u0=$(awk '{print $14+$15}' /proc/$WP/stat); d0=$(grep -E ' sdb ' /proc/diskstats)
vmstat 2 5 | tail -n 4
sleep 12
u1=$(awk '{print $14+$15}' /proc/$WP/stat); d1=$(grep -E ' sdb ' /proc/diskstats)
echo "cpu ticks over ~22 s: $((u1-u0))"; echo "$d0"; echo "$d1"
ps -eo pid,user,stat,pcpu,args --sort=-pcpu | head -8 | cut -c1-140
echo === end
