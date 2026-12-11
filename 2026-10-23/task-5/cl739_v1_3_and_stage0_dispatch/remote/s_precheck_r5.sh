nvidia-smi --query-gpu=index,memory.used,memory.free --format=csv,noheader
# CL739 supplement 09 r3 step 1, read-only: interpreter version; are the r4 test processes still there; r5 paths absent.
R=/home/thsxw/cl131/planted_signal_cl739
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
date -Iseconds; uptime
echo "PY=$PY"; $PY -I -B -c 'import sys; print(sys.version)'
for p in 857328 818866 818868; do if [ -d /proc/$p ]; then echo "pid $p PRESENT: $(tr '\0' ' ' < /proc/$p/cmdline | cut -c1-120)"; else echo "pid $p absent"; fi; done
for d in code_r5 code_r5.tar tools_r5 tmp_r5 runs/s09_r5_G runs/s09_r5_P run_r5.sh run_r5.pid logs/run_r5.status logs/tests_supp09.log; do test -e $R/$d && echo "EXISTS $d" || echo "absent $d"; done
date -Iseconds
echo === end
