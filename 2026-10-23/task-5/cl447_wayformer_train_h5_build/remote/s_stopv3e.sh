# CL447: v3e driver starts no new batch after 0011 (own control file)
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
S=/mnt/disk1/thsxw/cl447_wayformer_h5
date -Iseconds > $S/runtime/STOP_V3E; cat $S/runtime/STOP_V3E
