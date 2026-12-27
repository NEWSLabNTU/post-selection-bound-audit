date '+%F %T'; uptime
H=/home/thsxw/mtr_womd_label_free_4
tail -n +4 $H/chain.txt; ls -la --time-style=+%T $H $H/root/admin 2>/dev/null | cut -c30-110; tail -n 5 $H/govern.log; cat $H/PACE
for k in 2 3; do tail -n 1 /home/thsxw/mtr_womd_label_free_$k/chain.txt; ls -d /home/thsxw/mtr_womd_label_free_$k/root 2>&1 | tail -1; done
tail -n 5 /home/thsxw/cl1341_transfer_code/receive_r4.log | cut -c1-200; tail -n 3 /home/thsxw/cl1341_transfer_code/govern_r3.log; ls /home/thsxw/cl1341_mtr_ledgers_from139_20261223/admin | grep -c ACCEPTED_0
ps -eo pid,etime,pcpu,rss,args | grep "[m]tr_womd_first_read_4" | cut -c1-150
