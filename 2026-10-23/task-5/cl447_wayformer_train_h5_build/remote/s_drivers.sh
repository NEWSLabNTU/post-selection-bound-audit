# CL447 read-only: which drivers run, with config
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Iseconds
ps -eo pid,etime,args | grep "cl447_wayformer_h5/code/wf_" | grep -v grep | sed 's#/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -I /mnt/disk1/thsxw/cl447_wayformer_h5/##g' | cut -c1-170
S=/mnt/disk1/thsxw/cl447_wayformer_h5; N=$(ls -t $S/runtime/driver-run-*.stdout.log | head -1); echo $N; tail -3 $N | cut -c1-200
