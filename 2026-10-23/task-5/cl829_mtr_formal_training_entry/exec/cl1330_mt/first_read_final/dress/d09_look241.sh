nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date '+%F %T'; uptime; free -g | sed -n 2p
echo "== governor"; tail -n 14 /home/thsxw/cl1341_transfer_code/govern.log | cut -c1-120; cat /home/thsxw/cl1341_transfer_code/LIMIT
echo "== transfer"; tail -n 3 /home/thsxw/cl1341_transfer_code/receive_r3.log | cut -c1-520; ls /home/thsxw/cl1341_mtr_ledgers_from139_20261223/admin | grep -c ACCEPTED
df -h --output=source,size,avail,pcent,target /home /mnt/evo / | cat
ls -ld /mnt/evo/thsxw | cut -c1-60
awk '$3=="sdb"{print $6,$10,$13}' /proc/diskstats > /dev/shm/cl1341_c; sleep 6
awk '$3=="sdb"{print $6,$10,$13}' /proc/diskstats | paste -d' ' /dev/shm/cl1341_c - | awk '{print "sdb read MB/s",($4-$1)*512/6e6,"write MB/s",($5-$2)*512/6e6,"busy %",($6-$3)/60}'
