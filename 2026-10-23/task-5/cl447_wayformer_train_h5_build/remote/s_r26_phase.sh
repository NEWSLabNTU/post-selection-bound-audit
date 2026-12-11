# CL447 read-only: phase evidence of 0011 attempts and 0012 (product mtimes); cgroup of our driver and sampler; memory pressure peaks
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
S=/mnt/disk1/thsxw/cl447_wayformer_h5
date -Iseconds
for p in train-s02-batch-0011-wayformer-full train-s02-batch-0011-wayformer-full-a2 train-s02-batch-0011-wayformer-full-a3 train-s02-batch-0012-wayformer-full; do echo "## $p"; ls -la --time-style=+%F_%T $S/h5/$p | tail -n +4 | cut -c1-170; done
echo "## cgroups of our long-running processes"
for p in $(pgrep -f "cl447_wayformer_h5/code/(wf_driver|memwatch)"); do echo "$p $(cat /proc/$p/cgroup)"; done
echo "## user-service pressure: top samples"
awk '/^=== /{t=$2} /^some avg10=/{split($2,a,"="); print a[2], t}' $S/runtime/memwatch/memwatch-2026-11-22.log | sort -rn | head -6
echo "## sampler coverage"
grep "^=== " $S/runtime/memwatch/memwatch-2026-11-22.log | sed -n '1p;$p'
