# CL471 read-only: CL447 progress on 243.
nvidia-smi -L >/dev/null
date -Iseconds
echo "--- 0011 and later rows"
grep -E 'batch-00(09|11|12|1[3-9]|20)' /mnt/disk1/thsxw/cl447_wayformer_h5/runtime/progress.jsonl | cut -c1-200
echo "--- building"
for b in 0013 0014 0015 0016 0017 0018 0019 0020; do d=/mnt/disk1/thsxw/cl447_wayformer_h5/runtime/train-s02-batch-$b; test -d $d && ls -l --time-style=long-iso $d/attempt-*/ | grep -E 'attempt|plan_' ; done
for h in /mnt/disk1/thsxw/cl447_wayformer_h5/h5/train-s02-batch-001[3-9]*/0.h5; do stat -c '%y %s %n' $h; done
pgrep -fa '[w]f_driver' | cut -c1-140
