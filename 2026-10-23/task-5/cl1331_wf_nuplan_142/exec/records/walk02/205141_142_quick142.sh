nvidia-smi -L >/dev/null
tmux ls; q=$(pgrep -u thsxw -f 'walk_02/service/phase142.py s2026100' | tail -n 1); ps -o pid,stat,etimes,time,rss,wchan:30 -p $q; tail -n 3 /tmp3/thsxw_wf/wf1206_walk_02/service/ex/chain.*.log; uptime; head -1 /proc/pressure/io; ls /tmp3/thsxw_wf/wf1206_walk_02/s2026100* 2>/dev/null | wc -l; pgrep -u thsxw -af '^cat ' | cut -c1-150
