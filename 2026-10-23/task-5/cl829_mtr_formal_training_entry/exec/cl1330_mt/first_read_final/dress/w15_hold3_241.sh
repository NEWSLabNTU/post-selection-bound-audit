nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date '+%F %T'
H=/home/thsxw/mtr_womd_label_free_3
ls $H/root 2>/dev/null && { echo "the pass has begun, nothing done"; exit 3; }
touch $H/WAIT_CHAIN; sleep 1; ls -la $H | cut -c30-; cat $H/chain.txt
tail -n 1 /home/thsxw/cl1341_transfer_code/receive_r4.log; tail -n 2 /home/thsxw/cl1341_transfer_code/govern_r3.log
