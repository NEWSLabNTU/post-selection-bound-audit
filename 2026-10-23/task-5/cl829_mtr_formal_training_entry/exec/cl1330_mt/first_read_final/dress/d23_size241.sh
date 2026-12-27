nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date '+%F %T'; cut -c1-20 /proc/loadavg; df -h /home /mnt/evo /dev/shm | cat
timeout 40 du -sh /home/thsxw/cl1341_first_read_b05/probe /home/thsxw/cl1341_first_read_b05/probe/base
tail -n +16 /home/thsxw/cl1341_first_read_b05/probe/console.txt | cut -c1-100
grep -h "FAIL" -A2 /home/thsxw/cl1341_first_read_b05/probe/*.txt | cut -c1-200 | head
ls -d /mnt/evo/thsxw/cl1341* ; tail -n 1 /home/thsxw/cl1341_transfer_code/govern_r3.log; tail -n 1 /home/thsxw/cl1341_transfer_code/receive_r4.log
cat /proc/2099191/schedstat; sleep 5; cat /proc/2099191/schedstat
