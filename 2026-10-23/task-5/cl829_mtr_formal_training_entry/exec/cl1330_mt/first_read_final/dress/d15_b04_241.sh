nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date '+%F %T'; uptime; free -g | sed -n 2p; vmstat 1 4 | tail -3
ps -eo user,pid,pcpu,ni,etimes,time,psr,stat,args --sort=-pcpu | head -30 | cut -c1-210
ls -la --time-style=+%T /home/thsxw/cl1341_first_read_b04/probe | cut -c20-120
tail -n 8 /home/thsxw/cl1341_first_read_b04/probe/console.txt | cut -c1-140
