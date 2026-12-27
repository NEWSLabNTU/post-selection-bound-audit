nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
taskset -pc 9,10,12,13,14,19,20,23 $$ > /dev/null      # owner 12-24: my cores on 241
date '+%F %T'; uptime; free -g | sed -n 2p; df -BG --output=avail /home /mnt/evo | tail -2 | tr '\n' ' '; echo
H=/home/thsxw/mtr_womd_label_free_4
echo "== chain"; cat $H/chain.txt | cut -c1-300; tmux -L cl1341free4 ls 2>&1 | head -2
echo "== old chains"; tail -n 2 /home/thsxw/mtr_womd_label_free_2/chain.txt /home/thsxw/mtr_womd_label_free_3/chain.txt | sed "s/FINISHED/ended/"
echo "== admin"; [ -d $H/root/admin ] && ls --time-style=+%T -la $H/root/admin | tail -n 14 | cut -c30-140
[ -d $H/root ] && df -BG --output=used /home | tail -1
echo "== transfer"; tail -n 2 /home/thsxw/cl1341_transfer_code/receive_r4.log | cut -c1-300; ls /home/thsxw/cl1341_mtr_ledgers_from139_20261223/admin | grep -c ACCEPTED_0
echo "== brake"; tail -n 1 /home/thsxw/cl1341_transfer_code/govern_r3.log; tail -n 1 $H/govern.log 2>/dev/null
for p in 2099191 2099192 2099193; do ps -o pid=,etime=,time= -p $p || echo "$p has ended"; done
