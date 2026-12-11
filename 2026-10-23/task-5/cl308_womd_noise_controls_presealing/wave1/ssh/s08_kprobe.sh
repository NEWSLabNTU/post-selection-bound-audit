nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# CL308: read-only look at the K worker's wait state and disk activity (no change to anything).
P=$(pgrep -u thsxw -f "cl308_cpu.py k" | tail -1); echo "pid $P"
for i in 1 2 3 4 5 6 7 8 9 10; do awk '{print $3}' /proc/$P/stat; cat /proc/$P/wchan; echo; sleep 1; done | paste -sd' '
cat /proc/$P/io
grep -E 'ctxt|voluntary' /proc/$P/status
cat /proc/$P/sched 2>/dev/null | grep -E 'se.sum_exec_runtime|wait_sum|iowait_sum|nr_switches' | head
cat /proc/$P/schedstat
grep -E ' sdb ' /proc/diskstats; sleep 5; grep -E ' sdb ' /proc/diskstats
cat /sys/block/sdb/queue/scheduler
ps -eo pid,user,ni,stat,pcpu,comm --sort=-pcpu | head -8
echo === end
