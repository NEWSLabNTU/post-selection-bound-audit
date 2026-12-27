# Read-only pre-check on 241 for the NDPNet S5 new number (research 11, 2026-12-22). Writes nothing, starts nothing.
# GPU state first (rule F), then cores, load, memory, disk, the absent new root, metadata of the ten bound inputs
# (stat only; no file is opened), the busiest processes (pid, cpu, elapsed, command name only) and the interpreter.
nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu --format=csv,noheader
echo "NPROC $(nproc)"
echo "LOAD $(cat /proc/loadavg)"
free -g | head -2
df -h /home /mnt/evo | tail -n +2
R=/home/thsxw/cl1330_ndp_s5_E9-S5-125705-p01
if [ -e "$R" ]; then echo "ROOT PRESENT"; else echo "ROOT ABSENT"; fi
D=/home/thsxw/womd_recv_v1/ndpnet
for p in $D/LANDED_CL1169.json \
         /mnt/evo/thsxw/cl1137_reader_real_inputs/inputs/windows.jsonl \
         /mnt/evo/thsxw/cl1137_reader_real_inputs/inputs/indexes/cache/WINDOWS.jsonl \
         /mnt/evo/thsxw/cl1137_reader_real_inputs/k31_a.jsonl \
         $D/ndpnet_20261006.manifest.json $D/ndpnet_20261006.bin \
         $D/ndpnet_20261007.manifest.json $D/ndpnet_20261007.bin \
         $D/ndpnet_20261008.manifest.json $D/ndpnet_20261008.bin; do
  stat -c 'INPUT %n %s %U %a' "$p" 2>&1
done
ps -eo pid,user,psr,pcpu,etime,comm --sort=-pcpu | head -16
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -V
date '+DATE %F %T %z'
