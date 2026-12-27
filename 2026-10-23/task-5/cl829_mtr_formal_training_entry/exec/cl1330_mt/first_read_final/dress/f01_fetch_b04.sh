nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date '+%F %T'
P=/home/thsxw/cl1341_first_read_b04/probe; H=/home/thsxw/mtr_womd_label_free_2
echo "== console of the 60-window run"; cat $P/console.txt; echo "cases $(grep -c ' rc ' $P/console.txt) of them rc 0: $(grep -c ' rc 0 ' $P/console.txt)"
echo "== known"; cat $H/known.txt
echo "== chain"; cat $H/chain.txt
