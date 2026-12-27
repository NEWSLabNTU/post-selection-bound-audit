nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date '+%F %T'; uptime; free -g | sed -n 2p; df -BG --output=avail /home /mnt/evo | tail -2 | tr '\n' ' '; echo
H=/home/thsxw/mtr_womd_label_free_2
echo "== chain"; cat $H/chain.txt | cut -c1-300; tmux -L cl1341free2 ls 2>&1 | head -2
echo "== known"; cat $H/known.txt | cut -c1-300
echo "== admin"; A=$(ls -d $H/run*/admin $H/*/admin 2>/dev/null | sort -u | head -1); [ -n "$A" ] && ls --time-style=+%T -la $A | tail -n 14 | cut -c30-140
echo "== transfer"; tail -n 2 /home/thsxw/cl1341_transfer_code/receive_r4.log | cut -c1-300; ls /home/thsxw/cl1341_mtr_ledgers_from139_20261223/admin | grep -c ACCEPTED_0
echo "== brake"; tail -n 1 /home/thsxw/cl1341_transfer_code/govern_r3.log; tail -n 1 $H/govern.log 2>/dev/null
for p in 2099191 2099192 2099193; do ps -o pid=,etime=,time= -p $p || echo "$p has ended"; done
