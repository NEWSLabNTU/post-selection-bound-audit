# CL447: wait, read-only, until 0014 has a line in progress.jsonl (at most 270 s)
nvidia-smi -L
P=/mnt/disk1/thsxw/cl447_wayformer_h5/runtime/progress.jsonl
for i in $(seq 1 27); do grep -q '"train-s02-batch-0014"' $P && break; sleep 10; done
date -Iseconds
grep '"train-s02-batch-0014"' $P
true
