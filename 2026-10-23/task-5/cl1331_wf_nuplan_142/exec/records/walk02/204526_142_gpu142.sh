nvidia-smi -L >/dev/null
for i in 1 2 3 4 5 6; do LC_ALL=C nvidia-smi -q -i 0 | grep -A5 '        FB Memory' | grep Used; ps -u thsxw -o pid,etimes,time,rss,args | grep 's2026100\|send_s' | grep -v grep | cut -c1-140; ls /tmp3/thsxw_wf/wf1206_walk_02/s2026100* 2>/dev/null | wc -l; sleep 6; done; tail -n 5 /tmp3/thsxw_wf/wf1206_walk_02/service/ex/chain.*.log
