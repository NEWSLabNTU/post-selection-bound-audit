nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date '+%F %T'; uptime
O=/mnt/evo/thsxw/cl1341_first_read_b10/probe
cat $O/console.txt; ls $O; cat $O/watch.txt
echo "== parent.txt"; cut -c1-260 $O/base/watch_night_01/parent.txt
echo "== pass"; tail -n 1 /home/thsxw/mtr_womd_label_free_4/chain.txt | cut -c1-200; tail -n 2 /home/thsxw/mtr_womd_label_free_4/govern.log
for p in 344395 344446 344611; do echo "pid $p $(ps -o etime=,time= -p $p) $(grep -E '^(rchar|read_bytes)' /proc/$p/io | tr '\n' ' ')"; done
for f in /home/thsxw/cl1341_mtr_ledgers_from139_20261223/admin/ACCEPTED_0*.json; do echo "$(basename $f) $(grep -o '"bytes":[0-9]*' $f | head -1)"; done
