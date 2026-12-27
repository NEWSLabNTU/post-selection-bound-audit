nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date '+%F %T'; uptime
H=/home/thsxw/mtr_womd_label_free_3; K=/home/thsxw/mtr_womd_label_free_2
[ -e /home/thsxw/mtr_womd_first_read_2/code/SUPERSEDED.txt ] || exit 3
[ -e $H/WAIT_CHAIN ] && mv $H/WAIT_CHAIN $H/WAIT_CHAIN_lifted
[ -e $K/WAIT_CHAIN ] && mv $K/WAIT_CHAIN $K/WAIT_CHAIN_lifted_2
cut -c1-120 /mnt/evo/thsxw/cl1341_first_read_b06/probe/console.txt; ls /mnt/evo/thsxw/cl1341_first_read_b06/probe/FINISHED
cat $H/chain.txt; tail -n 1 $K/chain.txt
tail -n 1 /home/thsxw/cl1341_transfer_code/receive_r4.log; tail -n 2 /home/thsxw/cl1341_transfer_code/govern_r3.log
