nvidia-smi -L >/dev/null
date '+NOW %F %T'
R=/tmp3/thsxw_wf/wf1206; ls -t $R/service/ex | head -6
p=$(pgrep -u thsxw -f 'wf1206/service/cards.py source' | tail -1); [ -n "$p" ] && ps -o pid,stat,etime,time -p $p && grep read_bytes /proc/$p/io && sleep 10 && grep read_bytes /proc/$p/io
tail -n 3 $(ls -t /tmp3/thsxw_wf/wf1206_walk_02/service/ex/chain.*.log | head -1)
