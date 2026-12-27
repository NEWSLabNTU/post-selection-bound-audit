set -euo pipefail
date -Ins
test "$(hostname)" = newslab-server-241
test "$(id -u)" = 1000090
export CUDA_VISIBLE_DEVICES='' MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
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



import subprocess
def gpu(q):
    return subprocess.check_output(['/usr/bin/nvidia-smi','-i','0',q,'--format=csv,noheader,nounits'],text=True,timeout=10).strip()
print('GPU0 total_free_MiB_util_pct',gpu('--query-gpu=memory.total,memory.free,utilization.gpu'))
own=0
for n in gpu('--query-compute-apps=pid').splitlines():
    try: own+=int((Path('/proc')/str(int(n))).stat().st_uid==UID)
    except (FileNotFoundError,PermissionError,ValueError):own=None;break
print('GPU0 uid_compute_count',own)
allowed=os.sched_getaffinity(0)
limit=len(allowed)
cg=Path('/sys/fs/cgroup')
p=cg/next(x[4:] for x in Path('/proc/self/cgroup').read_text().splitlines() if x.startswith('0::/'))
while p!=cg and cg in p.parents:
 if (p/'cpu.max').exists():
  q,d=(p/'cpu.max').read_text().split()
  if q!='max':limit=min(limit,int(q)/int(d))
 p=p.parent
def cpu():
 return {int(x[0][3:]):list(map(int,x[1:9])) for x in map(str.split,Path('/proc/stat').read_text().splitlines()) if x and x[0].startswith('cpu') and x[0][3:].isdigit() and int(x[0][3:]) in allowed}
before=cpu()
print(subprocess.check_output(['/usr/bin/vmstat','1','4'],text=True))
after=cpu()
idle=sum((after[i][3]-before[i][3])/max(1,sum(after[i])-sum(before[i])) for i in allowed)
print('allowed',sorted(allowed),'cpu_ceiling',limit,'idle_equiv',round(idle,2),'load',os.getloadavg())
for pid,label in [(3654495,'K6'),(457032,'a02')]:
 proc=Path('/proc')/str(pid)
 try:
  if proc.stat().st_uid!=UID:continue
  z=(proc/'stat').read_bytes().rsplit(b')',1)[1].split()
  if z[0] in (b'Z',b'X') or (pid==3654495 and int(z[19])!=31464776) or (pid==457032 and int(z[1])!=457030):continue
  print(label,'cpu',sorted(os.sched_getaffinity(pid)),[x for x in (proc/'status').read_text().splitlines() if x.partition(':')[0] in ('VmRSS','RssAnon','VmSwap')])
 except (FileNotFoundError,ProcessLookupError,PermissionError):print(label,'unavailable')
a=available30()
k=credit30(dict(boot='a11acd87-d3ec-4314-b818-3d5377592b66',k6_tick=31464776,credit_anon=True))
print('ram_effective',a,'K6credit',k,'after94_20',a+k-114*2**30)
print('swap_active',len(Path('/proc/swaps').read_text().splitlines())-1)
for p in ('/home/thsxw','/mnt/evo'):
 v=os.statvfs(p)
 print(p,'available_bytes',v.f_bavail*v.f_frsize,'inodes',v.f_favail)
PY
