# CL447 read-only: v3c driver end and batch 0011 state
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
S=/mnt/disk1/thsxw/cl447_wayformer_h5
N=$(grep -l '6192a02cb3e9c64e' $S/runtime/driver-run-*.stdout.log | head -1); echo $N
grep -v heartbeat $N | tail -8 | cut -c1-300
cat $(ls $S/runtime/driver-run-*.stderr.log | xargs ls -t | head -3) | tail -20
ls -la $S/runtime/train-s02-batch-0011/* ; ls -la $S/h5/train-s02-batch-0011-wayformer-full 2>&1 | head
pgrep -af "train-s02-batch-0011" | cut -c1-200
