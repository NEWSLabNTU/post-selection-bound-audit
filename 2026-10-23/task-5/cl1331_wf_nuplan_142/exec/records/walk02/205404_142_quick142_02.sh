nvidia-smi -L >/dev/null
q=$(pgrep -u thsxw -f 'walk_02/service/phase142.py s2026100' | tail -n 1)
ps -o pid,stat,etimes,time,rss,wchan:30 -p $q
cat /tmp3/thsxw_wf/wf1206_walk_02/service/ex/warm.txt
c=$(pgrep -u thsxw -x cat | tail -n 1); a=$(grep rchar /proc/$c/io | cut -d' ' -f2); sleep 5; b=$(grep rchar /proc/$c/io | cut -d' ' -f2); echo "warm MB/s $(( (b-a)/5000000 )) read so far $((b/1000000)) MB"
tail -n 2 /tmp3/thsxw_wf/wf1206_walk_02/service/ex/chain.*.log; head -1 /proc/pressure/io