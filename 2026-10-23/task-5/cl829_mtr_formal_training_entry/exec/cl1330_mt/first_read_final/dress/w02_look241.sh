nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date '+%F %T'; uptime; free -g | sed -n 2p
echo "== b02"; cat /home/thsxw/cl1341_first_read_b04/probe/console.txt | cut -c1-150; ls /home/thsxw/cl1341_first_read_b04/probe/FINISHED 2>&1 | tail -1
cd /home/thsxw/cl1341_first_read_b04/probe; for f in *.txt; do [ $f = console.txt ] || grep -q "^FAIL\|^WRONG\|Traceback" $f && { echo "== $f"; grep -A2 "^FAIL\|^WRONG" $f | cut -c1-400 | head -12; tail -4 $f | cut -c1-500; }; done
echo "== known"; cat /home/thsxw/mtr_womd_label_free_1/diag.txt | cut -c1-900
echo "== governor"; tail -n 5 /home/thsxw/cl1341_transfer_code/govern_r3.log | cut -c1-120
echo "== transfer"; tail -n 1 /home/thsxw/cl1341_transfer_code/receive_r3.log | cut -c1-200; cat /home/thsxw/cl1341_transfer_code/receive_r4.log | tail -n 3 | cut -c1-400
