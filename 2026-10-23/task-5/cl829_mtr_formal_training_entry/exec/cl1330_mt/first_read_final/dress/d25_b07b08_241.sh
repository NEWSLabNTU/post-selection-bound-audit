nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date '+%F %T'; uptime
A=/mnt/evo/thsxw/cl1341_first_read_b07/probe; B=/mnt/evo/thsxw/cl1341_first_read_b08/probe
for x in $A $B; do echo "== $x"; cut -c1-150 $x/console.txt; ls $x/FINISHED 2>/dev/null; grep -H "FAIL" -A2 $x/*.txt | cut -c1-260 | head; done
echo "== chains"; cat /home/thsxw/mtr_womd_label_free_3/chain.txt; tail -n 2 /home/thsxw/mtr_womd_label_free_2/chain.txt
tail -n 1 /home/thsxw/cl1341_transfer_code/receive_r4.log; tail -n 2 /home/thsxw/cl1341_transfer_code/govern_r3.log
