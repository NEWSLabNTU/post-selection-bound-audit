nvidia-smi --query-gpu=index,memory.used,memory.free --format=csv,noheader
# CL739 read-only: did the timed-out #3134 create anything?
R=/home/thsxw/cl131/planted_signal_cl739
date -Iseconds
for d in code_r4 code_r4.tar tools_r4 runs/s08_r4_G runs/s08_r4_P runs/kill_r4 run_r4.sh inputs/driver_kill_r4.json logs/run_r4.status; do test -e $R/$d && echo "EXISTS $d" || echo "absent $d"; done
echo === end
