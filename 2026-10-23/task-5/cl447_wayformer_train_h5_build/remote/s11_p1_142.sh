# CL447 supplement 11 step 1 (read-only): writer environment probe in a private namespace (tmpfs HOME); nothing persistent is written
nvidia-smi
date -Iseconds; uname -srm
export PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES="" OMP_NUM_THREADS=1
read -r -d '' PROBE <<'PYEOF'

import sys,os,platform,hashlib,json,types,importlib.metadata as M
from pathlib import Path
root=Path(sys.argv[1]); sys.path.insert(0,str(root))
sha=lambda p: hashlib.sha256(open(p,'rb').read()).hexdigest()
out={'machine':platform.machine(),'python':sys.version,'libc':platform.libc_ver()}
out['dists']=sorted('%s==%s'%(d.metadata['Name'],d.version) for d in M.distributions())
for rel in ('datasets/base_dataset.py','datasets/wayformer_dataset.py','datasets/autobot_dataset.py','datasets/common_utils.py','datasets/types.py','utils/visualization.py','configs/method/wayformer.yaml'):
    p=root/'unitraj'/rel; out['src:'+rel]=sha(p) if p.exists() else None
for name,path in (('unitraj',root/'unitraj'),('unitraj.datasets',root/'unitraj/datasets')):
    m=types.ModuleType(name); m.__path__=[str(path)]; m.__package__=name; sys.modules[name]=m
try:
    from unitraj.datasets.wayformer_dataset import WayformerDataset
    import omegaconf; out['import']='ok'
except BaseException as e: out['import']='%s: %s'%(type(e).__name__,e)
for k in ('metadrive.scenario.scenario_description','scenarionet.common_utils'):
    m=sys.modules.get(k); out['mod:'+k]=sha(m.__file__) if m else None
try:
    import numpy as np
    from numpy._core import _multiarray_umath as U
    out['np_baseline']=U.__cpu_baseline__
    out['np_dispatch_active']=[f for f in U.__cpu_dispatch__ if U.__cpu_features__.get(f)]
    b=np.show_config(mode='dicts')['Build Dependencies']['blas']; out['blas']=[b.get('name'),b.get('version'),b.get('openblas configuration')]
    import torch; out['torch_cpu']=[torch.__version__,torch.backends.cpu.get_cpu_capability()]
except BaseException as e: out['numeric']='%s: %s'%(type(e).__name__,e)
print('PROBE '+json.dumps(out,sort_keys=True))

PYEOF
export PROBE
timeout 240 unshare --user --map-root-user --mount -- bash -c 'mount -t tmpfs none /tmp && cd /tmp && HOME=/tmp MPLCONFIGDIR=/tmp TMPDIR=/tmp exec /home/thsxw/cl464/venv310/bin/python -B -c "$PROBE" /home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch'
echo "probe rc=$?"
echo "=== sandbox pieces"
unshare --user --map-root-user --mount --pid --fork --mount-proc -- true; echo "unshare rc=$?"
timeout 30 unshare --user --map-root-user --mount -- bash -c 'mount -t tmpfs none /mnt && mkdir -p /mnt/disk1/x && test -d /mnt/disk1/x'; echo "private /mnt rc=$? (host has /mnt/disk1: $(test -e /mnt/disk1 && echo yes || echo no))"
timeout 30 systemd-run --user --scope -p MemoryMax=1G -p MemorySwapMax=0 -- true; echo "user scope rc=$?"
cat /sys/kernel/security/lsm; echo; stat -f -c 'cgroup fs %T' /sys/fs/cgroup
cat /sys/fs/cgroup/user.slice/user-$(id -u).slice/user@$(id -u).service/cgroup.controllers
ps -eo args | grep "[s]ystemd-oomd"
loginctl show-user thsxw -p Linger
echo "=== resources"
nproc; uptime; free -b; df -B1 /tmp3 /home/thsxw; cat /proc/pressure/io /proc/pressure/memory
lsblk -d -o NAME,ROTA,SIZE,MODEL | grep -v loop
echo "=== our CL471 processes"
ps -u $(id -u) -o pid,ni,etime,pcpu,rss,args --sort=-pcpu | head -20 | cut -c1-220
echo "=== our dirs (top level)"
ls -la /tmp3/thsxw_wf; ls /tmp3/thsxw_wf/repack 2>/dev/null
ls -la /home/thsxw/cl464 /home/thsxw/cl464/src
command -v zstd flock ionice setsid
date -Iseconds
