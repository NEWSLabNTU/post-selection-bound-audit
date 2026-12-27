nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date '+%F %T'; uptime
P=/home/thsxw/cl1341_first_read_b05/probe
cut -c1-150 $P/console.txt
grep -h "FAIL" -A2 $P/*.txt | cut -c1-300 | head
tail -1 /home/thsxw/cl1341_transfer_code/receive_r4.log; tail -1 /home/thsxw/cl1341_transfer_code/govern_r3.log
