nvidia-smi -L >/dev/null
q=$(pgrep -u thsxw -f 'walk_02/service/phase142.py s2026100' | tail -n 1)
ps -o pid,stat,etimes,time,rss -p $q; a=$(awk '{print $14+$15}' /proc/$q/stat); v=$(awk '/^volun/{print $2}' /proc/$q/status); sleep 10
b=$(awk '{print $14+$15}' /proc/$q/stat); w=$(awk '/^volun/{print $2}' /proc/$q/status); echo "cores $(( (b-a)/10 ))% switches/s $(( (w-v)/10 ))"
uptime; nvidia-smi -i 0 -q -d MEMORY,UTILIZATION | grep -E 'Used|Gpu' | head; ls /tmp3/thsxw_wf/wf1206_walk_02 | grep s2026
top -b -n 1 | sed -n '7,18p'