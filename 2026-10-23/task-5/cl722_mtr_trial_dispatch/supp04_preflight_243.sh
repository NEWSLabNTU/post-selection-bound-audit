set -euo pipefail
nvidia-smi -L
date -Ins
src=/mnt/disk1/thsxw/cl680_mtr_pilot/a/out/0.h5
stat --format='SUPP04_SOURCE %n %s %i %d' "$src" "${src%/*}/file_list.pkl"
df -B1 --output=source,target,avail "$src"
for path in /mnt/disk1/thsxw/cl680_mtr_pilot /mnt/disk1/thsxw/cl722_direct_route_20261128; do
    if [[ -d "$path" ]]; then stat --format='SUPP04_TASK_ROOT %n %u %a' "$path"; fi
done
CUDA_VISIBLE_DEVICES='' timeout 12s /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -c 'import h5py; print("SUPP04_H5PY", h5py.version.version, "LZF", h5py.h5z.filter_avail(h5py.h5z.FILTER_LZF))'
ip -4 route get 10.2.15.142
