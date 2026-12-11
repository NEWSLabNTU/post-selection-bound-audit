nvidia-smi --query-gpu=index,memory.used,memory.free --format=csv,noheader
# CL739 supplement 11, read-only before deploy: prerequisites present, new paths absent.
R=/home/thsxw/cl131/planted_signal_cl739
date -Iseconds; uptime
for d in code_r2 code_r4 code_r5b runs/s09_r5b_P/supp07_readings.json runs/s09_r5b_G/supp07_readings.json runs/s07_r2_P/DONE.json runs/s07_r2_G/DONE.json; do test -e $R/$d && echo "present $d" || echo "MISSING $d"; done
for d in code_final code_final.tar tools_final tmp_final runs/s11_final_P runs/s11_final_G run_final.sh run_final.pid logs/run_final.status logs/tests_supp11.log; do test -e $R/$d && echo "EXISTS $d" || echo "absent $d"; done
df -B1 --output=avail /home/thsxw/cl131 | tail -1
date -Iseconds
echo === end
