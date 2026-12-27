nvidia-smi -L >/dev/null
q=$(pgrep -u thsxw -f 'walk_02/service/phase142.py s2026100' | tail -n 1)
ps -o pid,stat,etimes,time,rss,wchan:30 -p $q
tail -n 4 /tmp3/thsxw_wf/wf1206_walk_02/service/ex/warm.txt
tail -n 1 /tmp3/thsxw_wf/wf1206_walk_02/service/ex/chain.*.log; ls /tmp3/thsxw_wf/wf1206_walk_02/s2026100* 2>/dev/null | wc -l
head -1 /proc/pressure/io; nvidia-smi --query-gpu=index,memory.used --format=csv,noheader