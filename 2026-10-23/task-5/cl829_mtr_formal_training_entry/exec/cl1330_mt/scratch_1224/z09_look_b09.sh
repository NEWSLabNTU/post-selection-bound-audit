nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date '+%F %T'; uptime
O=/mnt/evo/thsxw/cl1341_first_read_b09/probe
cat $O/console.txt; ls $O; cat $O/watch.txt; cat $O/programs.txt | head -3
echo "== parent.txt"; cat $O/base/watch_night_01/parent.txt | cut -c1-260
echo "== pass"; tail -n 1 /home/thsxw/mtr_womd_label_free_4/chain.txt | cut -c1-200; tail -n 1 /home/thsxw/mtr_womd_label_free_4/govern.log
