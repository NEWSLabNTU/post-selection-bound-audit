nvidia-smi --query-gpu=index,memory.used,memory.free --format=csv,noheader
# CL739 supplement 09: read-only.  The P33 lines of the r5 test log, and the stderr files of the P33 runs.
R=/home/thsxw/cl131/planted_signal_cl739
date -Iseconds
grep -n "P33" $R/logs/tests_supp09.log | cut -c1-700
for f in $(ls -d $R/tmp_r5/*/p33* 2>/dev/null | grep '\.stderr$'); do echo "--- $f"; tail -c 1500 $f; echo; done
ls -la --time-style=full-iso $R/tmp_r5/*/ 2>/dev/null | grep p33 | cut -c1-200
for d in $(ls -d $R/tmp_r5/*/p33r5_* 2>/dev/null | grep -v stderr); do echo "--- $d"; ls $d | tr '\n' ' '; echo; test -f $d/supp07_readings.json && grep -E '"(status|failed_stage|elapsed_s|watchdog_parent_gone|error)"' $d/supp07_readings.json; done
date -Iseconds
echo === end
