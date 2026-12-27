nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date '+%F %T'; uptime
echo "== processes waiting for a disk or running, by user and name"
ps -eLo stat,user,comm --no-headers | awk '$1 ~ /^[DR]/{print substr($1,1,1),$2,$3}' | sort | uniq -c | sort -rn | head -15
S="2099191 2099192 2099193"
for p in $S; do awk -v p=$p '{print p,$14+$15}' /proc/$p/stat; done > /dev/shm/cl1341_a
awk '$3 ~ /^(sd[a-z]|nvme[0-9]n[0-9])$/{print $3,$6,$10,$13}' /proc/diskstats > /dev/shm/cl1341_c; sleep 15
for p in $S; do awk -v p=$p '{print p,$14+$15}' /proc/$p/stat; done | paste -d' ' /dev/shm/cl1341_a - | awk '{print $1,"processor %",($4-$2)/15}'
awk '$3 ~ /^(sd[a-z]|nvme[0-9]n[0-9])$/{print $3,$6,$10,$13}' /proc/diskstats | paste -d' ' /dev/shm/cl1341_c - | awk '{print $1,"read MB/s",($6-$2)*512/1.5e7,"write MB/s",($7-$3)*512/1.5e7,"busy %",($8-$4)/150}'
ps -eo user,pid,pcpu,etimes,comm --sort=-pcpu | head -14
tail -n 2 /home/thsxw/cl1341_transfer_code/receive_r3.log | cut -c1-600
free -g | head -2
