nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
# CL739 supplement 07: read-only status.  Does not open any supp07_readings.json or readout file.
R=/home/thsxw/cl131/planted_signal_cl739
date -Iseconds; uptime
cat $R/logs/run_r3.status
tail -8 $R/runs/chain_r3/driver/progress.log 2>/dev/null
grep -E "^Ran|^OK|^FAILED" $R/logs/tests_supp07.log 2>/dev/null
for f in s07_r2_G s07_r2_P s07_r3_persist_G s07_r3_persist_P s07_r3_cF_G s07_r3_cF_P; do test -f $R/logs/$f.stderr && echo "$f: $(tail -1 $R/logs/$f.stderr)"; done
date -Iseconds
echo === end
