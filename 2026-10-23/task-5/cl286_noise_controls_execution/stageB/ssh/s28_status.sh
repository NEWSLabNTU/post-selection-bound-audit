# CL286 s28: read-only status snapshot.
W=/home/thsxw/cl131/cl286_noise_controls_execution; G=$W/stageB/gates
date -Ins; cat $G/stage.rc
nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
ps -eo pid,etime,args | grep -E "cl286_gpu.py pos" | grep -v grep | grep -v time | sed 's/.*--seed/--seed/' | cut -c1-80
ls -t /home/thsxw/womd_training/cl213/restart_v2/womd-s20261008-v2/runtime/womd-s20261008-v2/checkpoints | head -3
df -B1 /home /mnt/evo | tail -2
echo === end
