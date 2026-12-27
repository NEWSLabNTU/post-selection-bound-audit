set -euo pipefail
date -Ins
test "$(hostname)" = newslab-server-241
test "$(id -u)" = 1000090
vmstat 1 4
export CUDA_VISIBLE_DEVICES='' MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
sha256sum "$py"
nice -n 19 ionice -c3 "$py" -IB - <<'PY'
import os,sys,resource,ctypes,shutil,time
from pathlib import Path
UID=1000090
def available30():
    value=int(next(row.split()[1] for row in Path('/proc/meminfo').read_text().splitlines() if row.startswith('MemAvailable:')))*1024
    base=Path('/sys/fs/cgroup')
    sub,=[row[4:] for row in Path('/proc/self/cgroup').read_text().splitlines() if row.startswith('0::/')]
    cur=base/sub
    if cur.resolve(strict=True)!=cur or not (cur==base or base in cur.parents):raise ValueError('cgroup')
    while True:
        for n in ('memory.max','memory.high'):
            if (cur/n).exists():
                x=(cur/n).read_text().strip()
                if x!='max':value=min(value,int(x)-int((cur/'memory.current').read_text()))
        if cur==base:return value
        cur=cur.parent

def credit30(p):
    proc=Path('/proc/3654495')
    try:
        def current():
            z=(proc/'stat').read_bytes().rsplit(b')',1)[1].split()
            return (proc.stat().st_uid==UID and z[0] not in (b'Z',b'X') and int(z[19])==p['k6_tick']
                    and Path('/proc/sys/kernel/random/boot_id').read_text().strip()==p['boot'])
        if not current():return 0
        banks={}
        for f in (proc/'fd').iterdir():
            if os.readlink(f)!='/memfd:k6-rows (deleted)':continue
            v=f.stat()
            if v.st_size!=9686609744 or v.st_uid!=UID or os.readlink(f)!='/memfd:k6-rows (deleted)':return 0
            banks[v.st_dev,v.st_ino]=min(v.st_size,v.st_blocks*512)
        if len(banks)!=3 or not current():return 0
        credit=sum(banks.values())
        if p.get('credit_anon') is not True:return credit
        if p['boot']!='a11acd87-d3ec-4314-b818-3d5377592b66' or p['k6_tick']!=31464776:return 0
        # Anonymous RSS excludes the shmem banks. VmRSS is only a ceiling.
        status={}
        for z in (proc/'status').read_text().splitlines():
            key,_,tail=z.partition(':')
            if key not in ('RssAnon','VmRSS','VmSwap'):continue
            v=tail.split()
            if key in status or len(v)!=2 or v[1]!='kB' or not v[0].isdigit():return 0
            status[key]=int(v[0])*1024
        if status['VmSwap'] or not 0<=status['RssAnon']<=status['VmRSS']<=32*2**30:return 0
        if not current():return 0
        return min(70*2**30,credit+status['RssAnon'])
    except (OSError,KeyError,ValueError):return 0


from hashlib import sha256
print('boot',Path('/proc/sys/kernel/random/boot_id').read_text().strip())
a=available30()
k=credit30(dict(boot='a11acd87-d3ec-4314-b818-3d5377592b66',k6_tick=31464776,credit_anon=True))
print('available',a,'k6credit',k,'after94',a+k-94*2**30)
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
