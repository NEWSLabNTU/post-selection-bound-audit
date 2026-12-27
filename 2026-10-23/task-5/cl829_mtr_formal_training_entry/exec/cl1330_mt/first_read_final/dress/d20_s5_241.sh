nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date '+%F %T'; uptime
for p in 2099191 2099192 2099193; do ps -o pid,stat,wchan:24,psr,etime,time,rss -p $p | tail -1; done
a=$(cat /proc/2099191/schedstat /proc/2099192/schedstat /proc/2099193/schedstat); grep -h read_bytes /proc/2099191/io /proc/2099192/io /proc/2099193/io
iostat -x -d sda sdb nvme1n1 5 2 2>/dev/null | awk '/Device/{n++} n==2' | cut -c1-200
grep -h read_bytes /proc/2099191/io /proc/2099192/io /proc/2099193/io
echo "$a"; cat /proc/2099191/schedstat /proc/2099192/schedstat /proc/2099193/schedstat
tail -6 /home/thsxw/cl1341_transfer_code/govern_r3.log
ps -u thsxw -o pid,etimes,stat,wchan:20,args --sort=etimes | grep -v "ps -u\|grep" | cut -c1-150 | head -30
cat /proc/meminfo | grep -E "MemAvail|Dirty|Writeback:"
