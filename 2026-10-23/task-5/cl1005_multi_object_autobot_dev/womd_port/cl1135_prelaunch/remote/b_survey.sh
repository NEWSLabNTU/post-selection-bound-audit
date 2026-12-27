nvidia-smi --query-gpu=index,memory.free,memory.used,utilization.gpu --format=csv,noheader
date -Iseconds
W=/home/thsxw/cl131/cl1005_multiobj/womd
ls -la $W; ls -ld $W/formal 2>&1
echo "== deployed reader files"; cd /home/thsxw/cl436_womd_reader/formal_dev35_evo20/deploy/dev35/womdr && sha256sum provider.py arms.py seed_main.py environment.py
echo "== native module"; sha256sum /home/thsxw/cl131/cl196_womd_stage0/window_candidates_stage0_v2.py
echo "== training shards named in CL436 supplement 03"
T=/mnt/evo/thsxw/womd_train/converted_v2
for s in 00008 00020; do ls -ld $T/$s; wc -l $T/$s/raw_identity.jsonl; head -c 600 $T/$s/raw_identity.jsonl; echo; done
df -BG /mnt/evo /home | tail -2; grep MemAvailable /proc/meminfo
tmux -V; ls -la /usr/bin/nvidia-smi /usr/bin/tmux; ls -ld $W/tmp
echo "== tops"; ls /mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch /home/thsxw/cl133/src/MetaDrive
echo "=== end"
