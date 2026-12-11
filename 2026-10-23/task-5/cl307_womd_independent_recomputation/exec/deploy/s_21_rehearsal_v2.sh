nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Ins
T=/home/thsxw/cl131/cl307_womd_recompute; PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python; W=/home/thsxw/cl131/cl307_womd_recompute/rehearsal/work_v2
test -e $W && { echo "STOP: $W exists"; exit 3; }
mkdir $W
export XDG_RUNTIME_DIR=/run/user/$(id -u)
U=cl307-rehearsal-v2-$(date +%s)
systemd-run --user --unit=$U --collect -p MemoryMax=12000000000 -p MemorySwapMax=0 -p TasksMax=512 -p LimitCORE=0 -p Nice=19 -p IOSchedulingClass=idle -p CPUAffinity=12-23 -p RuntimeMaxSec=86400 -p StandardOutput=file:$W/STAND-IN_sup_stdout.txt -p StandardError=file:$W/STAND-IN_sup_stderr.txt --working-directory=$W $PY -I -B /home/thsxw/cl131/cl307_womd_recompute/code_v2/cl307/cl307_sup.py /home/thsxw/cl131/cl307_womd_recompute/rehearsal/sup_rehearsal_v2.json
echo "unit $U"; echo $U > $W/STAND-IN_unit_name.txt
sleep 20; ls $W; tail -n 20 $W/artifacts/STAND-IN_supervisor.log 2>/dev/null | cut -c1-300
date -Ins
