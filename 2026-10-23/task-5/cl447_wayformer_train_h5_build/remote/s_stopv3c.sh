# CL447: v3c starts no new batch (own control file); list started batches
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
S=/mnt/disk1/thsxw/cl447_wayformer_h5
date -Iseconds > $S/runtime/STOP_V3C; cat $S/runtime/STOP_V3C
ls -d $S/runtime/train-s02-batch-* | sed 's#.*/##'
grep -o '"batch": "[^"]*"[^}]*"status": "[A-Z]*"' $S/runtime/progress.jsonl | tail -2 | cut -c1-120
