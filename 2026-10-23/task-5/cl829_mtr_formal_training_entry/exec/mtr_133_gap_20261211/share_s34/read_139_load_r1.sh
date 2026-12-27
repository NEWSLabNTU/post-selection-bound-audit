# reading only, on 139: which processes hold the card and how much processor time is in use, and the progress of K. Ends at once.
echo "READ_START $(date -Iseconds)"
nvidia-smi --query-gpu=memory.used,memory.free,utilization.gpu --format=csv,noheader
nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader | while IFS=, read -r p m; do echo "CARD $p $(ps -o user=,etimes=,time=,comm= -p $p) $m"; done
echo "LOAD $(cat /proc/loadavg) cpus $(nproc)"
ps -eo user,pid,ni,pcpu,etimes,comm --sort=-pcpu | head -n 14 | cut -c1-120
K=/mnt/wd/thsxw/thsxw_mtr_womd06_139_zero_20261214/pkg; tail -n 2 $K/k.log | cut -c1-300; grep -c 'K_PART' $K/k.log
tail -n 2 /mnt/wd/thsxw/thsxw_mtr_womd_share_pkg_20261212/queue.log | cut -c1-240
for d in /mnt/wd/thsxw /var/tmp; do :; done; P=$(ls -td /mnt/wd/thsxw/*/reg_0p1m/seg_0750_1500 /var/tmp/thsxw_mtr_womd*/*/reg_0p1m/seg_0750_1500 2>/dev/null | head -n 1); [ -n "$P" ] && { echo "SEG $P"; ls -t $P | head -n 3; tail -n 1 $P/*PROGRESS* 2>/dev/null | cut -c1-240; }
echo "READ_END $(date -Iseconds)"
