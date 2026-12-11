nvidia-smi --query-gpu=index,memory.used,memory.free --format=csv,noheader
# CL739 supplement 08: read-only.  Process tree under the r4 unittest run (no signals sent).
R=/home/thsxw/cl131/planted_signal_cl739
date -Iseconds
P=$(ps -eo pid,args | grep "tests.test_cl739_supp08_r[2]" | awk '{print $1}' | head -1)
echo "unittest pid=$P"
ps -eo pid,ppid,stat,etime,pcpu,wchan:20,args --forest | awk -v p=$P 'BEGIN{keep[p]=1} {if (keep[$2]||$1==p){keep[$1]=1; print}}' | cut -c1-220
ls -la --time-style=full-iso $R/tmp 2>/dev/null | tail -5
tail -c 600 $R/logs/tests_supp08.log
echo
date -Iseconds
echo === end
