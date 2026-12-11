nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
# CL739 supplement 08: read-only status.  Does not open any supp07_readings.json.
R=/home/thsxw/cl131/planted_signal_cl739
date -Iseconds; uptime
cat $R/logs/run_r4.status
grep -E "^Ran|^OK|^FAILED" $R/logs/tests_supp08.log 2>/dev/null
for f in s08_r4_P s08_r4_G; do test -f $R/logs/$f.stderr && echo "$f: $(tail -1 $R/logs/$f.stderr | cut -c1-200)"; done
date -Iseconds
echo === end
