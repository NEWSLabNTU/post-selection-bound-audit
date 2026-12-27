set -u
date -Iseconds
which bwrap; bwrap --version; cat /proc/sys/kernel/unprivileged_userns_clone 2>/dev/null; cat /proc/sys/user/max_user_namespaces
echo "== cl308 sandbox.sh"; sed -n '1,60p' /home/thsxw/cl131/cl308_womd_noise_w1/code/sandbox.sh
echo "== GPU0 now"; nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader -i 0
nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader -i 0 | while IFS=, read p m; do echo "pid=$p mem=$m $(ps -o user=,args= -p $p 2>/dev/null | cut -c1-110)"; done
ls -l /dev/nvidia* 2>/dev/null | head -12
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
PROT=/mnt/evo/thsxw/womd_eval/formal_v1/converted
DEVS=""; for d in /dev/nvidia0 /dev/nvidiactl /dev/nvidia-uvm /dev/nvidia-uvm-tools /dev/nvidia-caps; do [ -e $d ] && DEVS="$DEVS --dev-bind $d $d"; done
T=/home/thsxw/cl131/cl1005_multiobj/womd_probe; mkdir -p $T
cat > $T/in_sandbox.py <<'PY'
import os, sys
print('converted visible:', os.path.exists('/mnt/evo/thsxw/womd_eval/formal_v1/converted'))
try:
    os.listdir('/mnt/evo/thsxw/womd_eval/formal_v1/converted'); print('LIST OK (bad)')
except OSError as e:
    print('list refused:', type(e).__name__)
print('cache visible:', os.path.exists('/mnt/evo/thsxw/womd_eval/formal_v1/cache/WINDOWS.jsonl'))
import torch
print('cuda', torch.cuda.is_available(), torch.cuda.get_device_name(0) if torch.cuda.is_available() else None)
print('write test', end=' ')
try:
    open('/mnt/evo/thsxw/womd_eval/formal_v1/cache/x', 'w'); print('WRITABLE (bad)')
except OSError as e:
    print('refused', type(e).__name__)
PY
CUDA_VISIBLE_DEVICES=0 nice -n 19 timeout 120 bwrap --die-with-parent --unshare-net --unshare-pid --unshare-ipc \
  --ro-bind /usr /usr --ro-bind /lib /lib --ro-bind /lib64 /lib64 --ro-bind /bin /bin --ro-bind /etc /etc --ro-bind /sys /sys --proc /proc --dev /dev $DEVS \
  --tmpfs /tmp --ro-bind /mnt/evo/thsxw/unitraj_av2_v1/env /mnt/evo/thsxw/unitraj_av2_v1/env \
  --ro-bind /mnt/evo/thsxw/womd_eval/formal_v1/cache /mnt/evo/thsxw/womd_eval/formal_v1/cache \
  --ro-bind $T $T --setenv CUDA_VISIBLE_DEVICES 0 $PY -B $T/in_sandbox.py
echo "sandbox rc=$?"
echo === end
