nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
W=/home/thsxw/cl829_mtr_scoring/site_20261225
ps -o pid,etimes,time,pcpu,stat,args -u thsxw | grep "index_mtr\|index_all\|copy\|rehearse\|make_world" | grep -v grep | cut -c1-200
for p in $(pgrep -u thsxw -f index_mtr_ledger); do echo "$p"; grep read_bytes /proc/$p/io; sleep 5; grep read_bytes /proc/$p/io; grep rchar /proc/$p/io; done
df -h /home | tail -1; lsblk -d -o NAME,ROTA,SIZE,MODEL | head
cat /proc/diskstats | awk '$3 ~ /^(sd[a-z]|nvme[0-9]n1)$/ {print $3,$6*512/1e9,$10*512/1e9,$13}'; sleep 5; cat /proc/diskstats | awk '$3 ~ /^(sd[a-z]|nvme[0-9]n1)$/ {print $3,$6*512/1e9,$10*512/1e9,$13}'
echo C09_END
