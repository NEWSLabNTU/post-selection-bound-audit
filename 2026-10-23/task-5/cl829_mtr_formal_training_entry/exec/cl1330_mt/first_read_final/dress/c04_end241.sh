nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
taskset -pc 9,10,12,13,14,19,20,23 $$ > /dev/null
date '+%F %T'
# the transfer is over since 02:22: its brake, started by this session, is asked to end by its own file; nothing is signalled
H=/home/thsxw/cl1341_transfer_code; [ -f $H/govern241_r3.py ] && : > $H/STOP_GOVERN
sleep 14
for d in /proc/[0-9]*; do p=${d#/proc/}; [ "$p" = "$$" ] && continue; c=$(tr '\0' ' ' < $d/cmdline 2>/dev/null); w=$(readlink $d/cwd 2>/dev/null)
  case "$c $w" in *cl1341*|*mtr_womd_label_free*|*mtr_womd_first_read*) echo "still there: $p $(echo "$c" | cut -c1-160)";; esac; done
echo "looked"; tail -n 1 $H/govern_r3.log | cut -c1-160
ls -d /home/thsxw/mtr_womd_* /home/thsxw/cl1341* /mnt/evo/thsxw/cl1341* /mnt/evo/thsxw/mtr_womd_* 2>/dev/null
ls /home/thsxw/mtr_womd_label_free/ 2>/dev/null | head -20; tail -n 3 /home/thsxw/mtr_womd_label_free/chain.txt 2>/dev/null | cut -c1-200
df -BG --output=target,avail /home /mnt/evo
