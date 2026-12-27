nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date '+%F %T'; uptime
P=/home/thsxw/cl1341_first_read_b04/probe
grep -c ' rc 0 ' $P/console.txt; tail -n 3 $P/console.txt | cut -c1-120; ls $P/FINISHED 2>&1 | tail -1
cat $P/state25_sealed.txt | tail -n 5 | cut -c1-200
ps -u thsxw -o pid,etimes,time,stat,args | grep 'cl1341_first_read_b0' | grep -v grep | cut -c1-230
echo "== b03"; tail -n 4 /home/thsxw/cl1341_first_read_b03/probe/console.txt | cut -c1-120
