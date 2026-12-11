# CL447 supplement 13 step 1: light read-only survey of 243 (names and df only; no du, no file content)
nvidia-smi
date -Iseconds
lscpu | grep -i "model name\|^Flags" | sed -E 's/^Flags.*(avx512f).*/Flags: has avx512f/'
uptime; df -B1 /mnt/disk1 | tail -1
P=/mnt/disk1/thsxw/unitraj_av2_v1
ls /mnt/disk1/thsxw/cl447_wayformer_h5/h5
timeout 40 find $P/data/h5 -maxdepth 1 -iname '*wayformer*'
test -d $P/data/scenarionet/task_D_dev_anchors_2026-10-23_v1 && echo "dev scenes dir exists"
