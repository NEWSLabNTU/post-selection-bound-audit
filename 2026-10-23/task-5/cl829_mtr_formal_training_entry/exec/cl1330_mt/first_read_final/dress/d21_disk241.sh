nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date '+%F %T'
for i in 1 2 3 4; do ps -eo user:12,stat,comm --no-headers | awk '$2 ~ /^D/ {n[$1" "$3]++} END {for (k in n) printf "%s x%d; ", k, n[k]; print ""}'; sleep 1; done
ps -eo user:12,comm,etimes,args --no-headers --sort=etimes | grep -E " (tar|rsync|cp|dd|docker|git|unzip|find|mv|rm|dpkg|apt|snapd|updatedb|fstrim|rustc|cargo|cmake|ninja|cc1plus) " | awk '{print $1,$2}' | sort | uniq -c | sort -rn | head -12
tail -3 /home/thsxw/cl1341_transfer_code/receive_r4.log
ls -la --time-style=+%T /home/thsxw/cl1341_mtr_ledgers_from139_20261223 | tail -5
cat /home/thsxw/cl1341_transfer_code/LIMIT 2>/dev/null
grep -E " sdb " /proc/diskstats; sleep 10; grep -E " sdb " /proc/diskstats; date +%T
tail -2 /home/thsxw/cl1341_transfer_code/govern_r3.log
