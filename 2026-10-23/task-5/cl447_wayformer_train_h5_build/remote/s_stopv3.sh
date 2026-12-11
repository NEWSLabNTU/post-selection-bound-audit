# CL447: v3 driver starts no new batch (its own control file); in-flight 0007-0009 continue
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
S=/mnt/disk1/thsxw/cl447_wayformer_h5
date -Iseconds > $S/runtime/STOP_V3; cat $S/runtime/STOP_V3; ls $S/runtime | grep train-s02 | tail -5
