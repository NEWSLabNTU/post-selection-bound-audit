nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date '+%F %T'
H=/home/thsxw/mtr_womd_label_free_2
grep -c "eight accepted" $H/chain.txt || touch $H/WAIT_CHAIN
ls -la $H/WAIT_CHAIN; tail -2 $H/chain.txt
