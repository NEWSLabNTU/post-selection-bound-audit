# CL237 step 2a on 243: nvidia-smi, check target absent, mkdir only the new backup dir. No writes elsewhere.
nvidia-smi --query-gpu=index,utilization.gpu,memory.used --format=csv,noheader
B=/mnt/disk1/thsxw/unitraj_av2_v1/backup
D=$B/nuplan_formal_ckpt_2026-11-17
ls -ld /mnt/disk1/thsxw/unitraj_av2_v1 $B 2>&1
df -h /mnt/disk1
if [ -e "$D" ]; then echo "TARGET_EXISTS"; ls -la "$D"; exit 3; fi
mkdir -p "$D/s20261006" "$D/s20261007" "$D/s20261008" && echo CREATED
ls -la "$D"
