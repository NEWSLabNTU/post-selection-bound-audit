nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Is
W=/home/thsxw/cl829_mtr_scoring/site_20261225
tail -n 2 $W/copy.log
ps -o pid,etimes,time,stat,wchan:20,args -u thsxw | grep "copy_led\|index_mtr\|test_keys\|compare_keys\|make_world" | grep -v grep | cut -c1-170
grep "Dirty\|Writeback:" /proc/meminfo
cat /proc/loadavg
a=$(awk '$3=="sdb"{print $6,$10,$13}' /proc/diskstats); sleep 10; b=$(awk '$3=="sdb"{print $6,$10,$13}' /proc/diskstats); echo "sdb $a -> $b"
ls $W/keys/test_01 | head
echo C14_END
