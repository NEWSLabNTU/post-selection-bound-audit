nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date '+%F %T'; uptime
H=/home/thsxw/mtr_womd_label_free_2
[ -e $H/WAIT_CHAIN ] && mv $H/WAIT_CHAIN $H/WAIT_CHAIN_lifted
cat $H/chain.txt; tail -n 14 /home/thsxw/cl1341_first_read_b04/probe/console.txt | cut -c1-110
tail -n 4 /home/thsxw/cl1341_transfer_code/govern_r3.log
tail -n 2 /home/thsxw/cl1341_transfer_code/receive_r4.log
