nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date '+%F %T'; uptime
echo "== b01"; tail -n 8 /home/thsxw/cl1341_first_read_b01/probe/console.txt | cut -c1-200; ls /home/thsxw/cl1341_first_read_b01/probe/FINISHED 2>&1 | tail -1
echo "== transfer"; tail -n 5 /home/thsxw/cl1341_transfer_code/receive_r2.log | cut -c1-700; tail -n 4 /home/thsxw/cl1341_transfer_code/receive_r3.log | cut -c1-700; cat /home/thsxw/cl1341_transfer_code/LIMIT; ls /home/thsxw/cl1341_mtr_ledgers_from139_20261223/admin | grep -c ACCEPTED
timeout 9 ls /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/cl1341_ledgers_139_to_241_20261223/markers | tail -3
S="2099191 2099192 2099193"
echo "== S5"; for p in $S; do awk -v p=$p '{print p,$14+$15}' /proc/$p/stat; done > /dev/shm/cl1341_a
awk '$3=="sdb"{print $6,$10,$13}' /proc/diskstats > /dev/shm/cl1341_c; sleep 10
for p in $S; do awk -v p=$p '{print p,$14+$15}' /proc/$p/stat; done | paste -d' ' /dev/shm/cl1341_a - | awk '{print $1,"processor %",($4-$2)/10}'
awk '$3=="sdb"{print $6,$10,$13}' /proc/diskstats | paste -d' ' /dev/shm/cl1341_c - | awk '{print "sdb read MB/s",($4-$1)*512/1e7,"write MB/s",($5-$2)*512/1e7,"busy %",($6-$3)/100}'
ps -eo user,pcpu,comm --sort=-pcpu | head -9
