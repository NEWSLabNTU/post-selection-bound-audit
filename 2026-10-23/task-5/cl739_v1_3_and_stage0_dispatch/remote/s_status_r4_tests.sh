nvidia-smi --query-gpu=index,memory.used,memory.free --format=csv,noheader
# CL739 supplement 08: read-only.  Progress of the r4 unittest run (test names and results only).
R=/home/thsxw/cl131/planted_signal_cl739
date -Iseconds; uptime
ps -o pid,stat,etime,pcpu,args --ppid $(cat $R/run_r4.pid) | cut -c1-160
ps -eo pid,stat,etime,pcpu,args | grep "tests.test_cl739_supp08_r[2]" | cut -c1-160
grep -E " \.\.\. |^Ran|^OK|^FAILED|^ERROR|^FAIL" $R/logs/tests_supp08.log | cut -c1-160
date -Iseconds
echo === end
