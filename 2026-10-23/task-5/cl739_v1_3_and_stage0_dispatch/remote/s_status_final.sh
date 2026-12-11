nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
# CL739 supplement 09: read-only status.  Does not open any supp07_readings.json.
R=/home/thsxw/cl131/planted_signal_cl739
date -Iseconds; uptime
cat $R/logs/run_final.status
grep -E " \.\.\. |^Ran|^OK|^FAILED|^CHECK" $R/logs/tests_supp11.log 2>/dev/null | grep -oE "^test_[a-z0-9_]+ \([A-Za-z0-9_.]+\)|^CHECK [A-Za-z0-9_.]+|(PASS|FAIL)$|^Ran.*|^OK.*|^FAILED.*|ok$|skipped.*|ERROR$" | tr '\n' ' ' | fold -w 200; echo
for f in s11_final_P s11_final_G; do test -f $R/logs/$f.stderr && echo "$f: $(tail -1 $R/logs/$f.stderr | cut -c1-200)"; done
ps -eo pid,stat,etime,pcpu,args | grep -E "code_fina[l]|s07_watchdo[g]|run_fina[l]" | cut -c1-160
date -Iseconds
echo === end
