# CL447 supplement 13 step 1: read-only host survey of 241 (sizes and names only for dev; nothing is opened there)
nvidia-smi
date -Iseconds; id
echo "=== cpu"; lscpu | grep -v -i "vulnerab"; uptime; free -b
echo "=== kernel"; uname -rm; cat /proc/sys/kernel/apparmor_restrict_unprivileged_userns /proc/sys/user/max_user_namespaces 2>/dev/null; cat /sys/kernel/security/lsm; echo; cat /proc/pressure/io /proc/pressure/cpu
echo "=== disks"; df -B1 --output=source,target,size,avail,pcent / /home /mnt/evo; lsblk -d -o NAME,ROTA,SIZE,MODEL | grep -v loop
echo "=== numpy"
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
cd /; CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 $PY -I -B - <<'IN'
import sys, json, numpy, h5py
from numpy._core import _multiarray_umath as m
print(sys.version.split()[0], numpy.__version__, h5py.__version__)
print('baseline', m.__cpu_baseline__)
print('dispatch_on', [f for f in m.__cpu_dispatch__ if m.__cpu_features__.get(f)])
print('dispatch_off', [f for f in m.__cpu_dispatch__ if not m.__cpu_features__.get(f)])
try:
    from numpy.lib.introspect import opt_func_info
    print('opt_func_info', json.dumps(opt_func_info(func_name='.*sort.*')))
except Exception as e:
    print('opt_func_info n/a', repr(e))
IN
echo "=== dev scenes and AutoBot dev H5 (stat and du only)"
D=/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133
S=$D/data/scenarionet/task_D_dev_anchors_2026-10-23_v1
du -sb $S; find $S -maxdepth 1 -type f -name '*.pkl' | wc -l
stat -c '%s %n' $D/h5_b1/0.h5 $D/code/task_CL75_h5_serial_v4/inputs/dev_scene_manifest.json
echo "=== names containing wayformer"
timeout 60 find /mnt/evo/thsxw /home/thsxw -maxdepth 5 \( -iname '*confirm*' -o -iname '*seal*' -o -iname '*truth*' -o -iname '*womd*' -o -iname '*waymo*' -o -name env -o -name .cache -o -name node_modules -o -name .git \) -prune -o -iname '*wayformer*' -printf '%y %p\n' 2>/dev/null
echo "find rc=$?"
echo "=== task paths"; ls -ld /mnt/disk1 /mnt/evo /home/thsxw/cl133/src /home/thsxw/cl447_s13 /mnt/evo/thsxw/cl447_s13 2>&1
which zstd unshare systemd-run; unshare --user --map-root-user --mount -- true; echo "userns rc=$?"
