set -euo pipefail
date -Ins
uname -rm
export CUDA_VISIBLE_DEVICES='' MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
sha256sum "$py"
nice -n 19 ionice -c3 "$py" -IB - <<'PY'
import os,sys,resource,ctypes,shutil,time
from pathlib import Path
print('py',sys.version,sys.executable)
print('cpus',sorted(os.sched_getaffinity(0)),'load',os.getloadavg(),'fd',resource.getrlimit(7))
v=os.statvfs('/home/thsxw')
print('home',v.f_bavail*v.f_frsize,v.f_favail)
for p in ('/home/thsxw/cl1330_ndp_s5','/home/thsxw/cl1330_ndp_s5/cal.1.P0.0.0.used'):
 print('exists',p,os.path.lexists(p))
mem=dict((k,int(v.split()[0])*1024) for k,v in (l.split(':',1) for l in Path('/proc/meminfo').read_text().splitlines()))
print('mem',*(mem[k] for k in ('MemTotal','MemAvailable','SwapTotal')),'overcommit',Path('/proc/sys/vm/overcommit_memory').read_text().strip())
base=Path('/sys/fs/cgroup')
for l in Path('/proc/self/cgroup').read_text().splitlines():
 if l.startswith('0::'):
  cur=base/l[3:].lstrip('/')
  while cur==base or base in cur.parents:
   print('cg',cur.name,[(k,(cur/k).read_text().strip()) for k in ('memory.high','memory.max','memory.current','cpu.max') if (cur/k).is_file()])
   cur=cur.parent
print('Landlock ABI',ctypes.CDLL(None).syscall(444,0,0,1))
import importlib.metadata as md
for k in ['numpy','torch','scipy']:
 try:print(k,md.version(k))
 except md.PackageNotFoundError: print(k,'absent')
print('tools',[(c,shutil.which(c)) for c in ['setsid','ionice','nohup']])
PY
