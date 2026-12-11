# CL447: v5d driver starts no new batch (own control file)
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
S=/mnt/disk1/thsxw/cl447_wayformer_h5
date -Iseconds > $S/runtime/STOP_V3D; cat $S/runtime/STOP_V3D; ls -d $S/runtime/train-s02-batch-001* | sed 's#.*/##'
