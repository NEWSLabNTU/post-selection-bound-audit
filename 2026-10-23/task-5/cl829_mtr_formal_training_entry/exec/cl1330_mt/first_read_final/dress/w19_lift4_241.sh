date '+%F %T'; uptime
H=/home/thsxw/mtr_womd_label_free_4; B=/mnt/evo/thsxw/cl1341_first_read_b07/probe
tail -n 12 $B/console.txt | cut -c1-100; grep " rc " $B/console.txt | grep -vc " rc 0 "
if [ -e $B/FINISHED ] && [ -e $H/WAIT_CHAIN ] && [ ! -e $H/root ]; then mv $H/WAIT_CHAIN $H/WAIT_CHAIN_lifted; echo lifted; fi
sleep 8; cat $H/chain.txt; for k in 2 3; do tail -n 2 /home/thsxw/mtr_womd_label_free_$k/chain.txt; done
tail -n 2 /home/thsxw/cl1341_transfer_code/receive_r4.log | cut -c1-200; tail -n 4 /home/thsxw/cl1341_transfer_code/govern_r3.log; ls /home/thsxw/cl1341_mtr_ledgers_from139_20261223/admin | grep -c ACCEPTED_0
