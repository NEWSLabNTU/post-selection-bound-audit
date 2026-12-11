# CL447: ask our driver to start no new batch (control file in our own runtime dir); in-flight batches finish normally
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
S=/mnt/disk1/thsxw/cl447_wayformer_h5
date -Iseconds > $S/runtime/STOP; cat $S/runtime/STOP
L=$(ls -t $S/runtime/driver-run-*.stdout.log | head -1)
grep '"shell_start"' $L | tail -4 | cut -c1-200
