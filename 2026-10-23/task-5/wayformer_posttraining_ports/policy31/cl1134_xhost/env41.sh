nvidia-smi --query-gpu=index,name,memory.free --format=csv
date -Is
export CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1
df -PB1 /mnt/disk1/thsxw
for p in /mnt/disk1/thsxw/unitraj_av2_v1/env /mnt/disk1/thsxw/unitraj_av2_v1/repos/UniTraj; do
 if test -d "$p"; then
 echo "$p"; realpath "$p"; ls -A "$p" | head -40
 if [[ "$p" == */env ]]; then find "$p" -maxdepth 6 -name python -path '*/bin/python' -print; fi
 else echo "absent $p"; fi
done
date -Is
