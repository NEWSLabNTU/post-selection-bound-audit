date -Is
nvidia-smi -i 1 --query-compute-apps=pid,used_memory --format=csv
ps -u thsxw -o pid,ppid,etime,time,stat,pcpu,rss,comm --sort=-pcpu | head -12
vmstat 1 2
