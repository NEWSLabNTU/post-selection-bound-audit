nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date '+%F %T'; uptime; tail -n 4 /home/thsxw/cl1341_first_read_b01/probe/console.txt | cut -c1-200; ls /home/thsxw/cl1341_first_read_b01/probe/FINISHED 2>&1 | tail -1
S="2099191 2099192 2099193"
rate() { for p in $S; do awk -v p=$p '{print p,$14+$15,$42}' /proc/$p/stat; done > /dev/shm/cl1341_a; sleep 10; for p in $S; do awk -v p=$p '{print p,$14+$15,$42}' /proc/$p/stat; done | paste -d' ' /dev/shm/cl1341_a - | awk '{print $1,"processor %",($5-$2)/10,"waits for the disk %",($6-$3)/10}'; }
for p in $S; do cat /proc/$p/wchan; echo; grep -a "read_bytes\|write_bytes" /proc/$p/io | tr '\n' ' '; echo; done
rate
echo "== readers and writers, 10 s"
for p in $(ps -u thsxw -o pid=); do [ -r /proc/$p/io ] && echo "$p $(awk '/^read_bytes/{r=$2}/^write_bytes/{w=$2}END{print r,w}' /proc/$p/io)"; done 2>/dev/null > /dev/shm/cl1341_b; sleep 10
while read p r w; do [ -r /proc/$p/io ] && awk -v p=$p -v r=$r -v w=$w '/^read_bytes/{R=$2}/^write_bytes/{W=$2}END{if(R-r+W-w>5e6)print p,"reads MB/s",(R-r)/1e7,"writes MB/s",(W-w)/1e7}' /proc/$p/io; done < /dev/shm/cl1341_b 2>/dev/null
echo "== disks"; awk '$3 ~ /^(nvme[0-9]+n[0-9]+|sd[a-z]+)$/{print $3,$6,$10,$13}' /proc/diskstats > /dev/shm/cl1341_c; sleep 5; awk '$3 ~ /^(nvme[0-9]+n[0-9]+|sd[a-z]+)$/{print $3,$6,$10,$13}' /proc/diskstats | paste -d' ' /dev/shm/cl1341_c - | awk '{print $1,"read MB/s",($6-$2)*512/5e6,"write MB/s",($7-$3)*512/5e6,"busy %",($8-$4)/50}'
df --output=source,target /home /mnt/evo | tail -2
ps -eo user,pcpu,comm --sort=-pcpu | head -12
tail -n 3 /home/thsxw/cl1341_transfer_code/receive_r2.log | cut -c1-200; date '+%F %T'
