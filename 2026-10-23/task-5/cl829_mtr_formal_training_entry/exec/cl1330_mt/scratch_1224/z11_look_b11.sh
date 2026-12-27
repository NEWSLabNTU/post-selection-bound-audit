nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
taskset -pc 9,10,12,13,14,19,20,23 $$ > /dev/null; date '+%F %T'; uptime
O=/mnt/evo/thsxw/cl1341_first_read_b11/probe
cat $O/console.txt; ls $O; cat $O/watch.txt; cat $O/programs.txt | head -3
echo "== parent.txt"; cat $O/base/watch_night_01/parent.txt | cut -c1-260
