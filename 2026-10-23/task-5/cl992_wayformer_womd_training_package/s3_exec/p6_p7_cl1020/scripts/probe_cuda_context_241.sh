# CL1020-31 1.1: CUDA context of the bound interpreter on 241 GPU1; a few tens of seconds; writes nothing on the server
nvidia-smi
date '+%F %T %z'
G=GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581
F=$(nvidia-smi -i $G --query-gpu=memory.free --format=csv,noheader,nounits)
echo "FREE_BEFORE $F"
if [ "$F" -lt 2000 ]; then echo "STOP free below 2000 MiB"; exit 2; fi
cd /mnt/evo/thsxw/womd_eval/wf_p7_cl1020
export CUDA_DEVICE_ORDER=PCI_BUS_ID CUDA_VISIBLE_DEVICES=$G PYTHONHASHSEED=0 CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONDONTWRITEBYTECODE=1 TMPDIR=/tmp OMP_NUM_THREADS=4
nice -n 5 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -s - $G <<'PY'
import os, subprocess, sys, time
import torch
def read(tag):
    rows = subprocess.run(['nvidia-smi', '-i', sys.argv[1], '--query-compute-apps=pid,used_memory', '--format=csv,noheader,nounits'],
                          stdout=subprocess.PIPE, check=True).stdout.decode().splitlines()
    used = {int(a): int(b) for a, b in (r.split(',') for r in rows if r.strip())}
    reserved = torch.cuda.memory_reserved()
    print('PROBE', tag, 'pid', os.getpid(), 'used_mib', used[os.getpid()], 'reserved_bytes', reserved, 'context_mib', used[os.getpid()] - reserved / 1048576, 'all', used, flush=True)
assert torch.cuda.device_count() == 1
print('DEVICE', torch.cuda.get_device_name(0), 'torch', torch.__version__)
torch.cuda.init(); a = torch.ones(8, 8, device='cuda'); torch.cuda.synchronize(); read('after_init')
b = torch.rand(256, 256, device='cuda'); (b @ b).sum().item(); torch.cuda.synchronize(); read('after_matmul')
c = torch.nn.Conv2d(3, 8, 3).cuda(); c(torch.rand(2, 3, 32, 32, device='cuda')).sum().item(); torch.cuda.synchronize(); read('after_conv')
for i in range(3):
    time.sleep(2); read('repeat_%d' % i)
PY
echo "PROBE_RC $?"
nvidia-smi -i $G --query-gpu=memory.used,memory.free --format=csv,noheader
date '+%F %T %z'
