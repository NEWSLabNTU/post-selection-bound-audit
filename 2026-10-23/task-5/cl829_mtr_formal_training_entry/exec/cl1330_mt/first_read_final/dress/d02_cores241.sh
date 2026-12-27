nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date '+%F %T'; uptime
for p in 2099191 2099192 2099193; do grep Cpus_allowed_list /proc/$p/status; cat /proc/$p/cgroup | tail -1; awk '{print "on cpu",$39,"utime",$14}' /proc/$p/stat; done
echo "== who uses the processor, 5 s"; top -b -d 5 -n 2 | awk '/^top/{n++} n==2' | head -40 | cut -c1-110
echo "== b01"; tail -n 5 /home/thsxw/cl1341_first_read_b01/probe/console.txt | cut -c1-200; ls /home/thsxw/cl1341_first_read_b01/probe/FINISHED 2>&1 | tail -1
for p in 2099191 2099192 2099193; do awk '{print "utime",$14}' /proc/$p/stat; done; date '+%F %T'
tail -n 2 /home/thsxw/cl1341_transfer_code/receive_r2.log | cut -c1-200; cat /home/thsxw/cl1341_transfer_code/LIMIT 2>&1 | tail -1
vmstat 2 3 | tail -3
