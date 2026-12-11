# CL447 read-only: drivers, in-flight batches, v3e log tail, memory/swap now
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
S=/mnt/disk1/thsxw/cl447_wayformer_h5
date -Iseconds; grep -E "MemAvailable|SwapTotal|SwapFree" /proc/meminfo
ps -eo pid,etime,args | grep "cl447_wayformer_h5/code/wf_driver" | grep -v grep | sed 's#/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -I /mnt/disk1/thsxw/cl447_wayformer_h5/##g' | cut -c1-120
cat $S/runtime/LANES_V3E; ls -d $S/runtime/train-s02-batch-001*/attempt-* | sed 's#.*runtime/##'
N=$(grep -l 'fe16a2bcda27a2' $S/runtime/driver-run-*.stdout.log | head -1)
grep -v heartbeat $N | grep -E 'auto_retry|step|shell_end' | tail -8 | cut -c1-220
