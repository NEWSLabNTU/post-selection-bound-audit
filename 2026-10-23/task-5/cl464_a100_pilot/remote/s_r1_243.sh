# CL464 read-only on 243.
nvidia-smi -L
export MSYS_NO_PATHCONV=1
S=/mnt/disk1/thsxw/cl447_wayformer_h5
I=/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch
date -Iseconds; uptime
echo "=== CL447 progress"; tail -5 $S/runtime/progress.jsonl | cut -c1-300
echo "=== 0001 receipts"; ls -la $S/runtime/train-s02-batch-0001/*/ 2>&1 | head -30
echo "=== products"; ls -la $S/h5/ | head -30
echo "=== isolation copy"; ls -la $I; du -sb $I; find $I -type f | wc -l
find $I -maxdepth 3 -type d | head -40
echo "=== repos"; ls -la /mnt/disk1/thsxw/unitraj_av2_v1/repos/; du -sb /mnt/disk1/thsxw/unitraj_av2_v1/repos/ScenarioNet /mnt/disk1/thsxw/unitraj_av2_v1/repos/MetaDrive 2>&1
for d in ScenarioNet MetaDrive; do echo "-- $d files: $(find /mnt/disk1/thsxw/unitraj_av2_v1/repos/$d -type f | wc -l), git: $(git -C /mnt/disk1/thsxw/unitraj_av2_v1/repos/$d rev-parse HEAD 2>&1)"; done
