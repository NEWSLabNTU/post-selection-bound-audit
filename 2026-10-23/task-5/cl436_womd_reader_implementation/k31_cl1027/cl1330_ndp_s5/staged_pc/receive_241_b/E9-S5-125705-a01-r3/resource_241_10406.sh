set -euo pipefail
test "$(hostname)" = newslab-server-241
test "$(id -u)" = 1000090
export PYTHONDONTWRITEBYTECODE=1
date -Ins
nice -n 19 ionice -c3 /usr/bin/python3 -IB -u - <<'PC_ADMIN'
from pathlib import Path
import os,sys,subprocess,json,time
def emit(k,**data):print(k,json.dumps(data,sort_keys=True))
def smi(*opts):
    return subprocess.check_output(['/usr/bin/nvidia-smi',*opts,'--format=csv,noheader,nounits'],text=True,stderr=subprocess.DEVNULL,timeout=12).splitlines()
def boot():return Path('/proc/sys/kernel/random/boot_id').read_text().strip()
original='a11acd87-d3ec-4314-b818-3d5377592b66'
assert boot()==original
try:
    cards=smi('--query-gpu=index,name,memory.total,memory.used,memory.free,utilization.gpu')
    for row in cards:
        idx,model,total,used,free,util=map(str.strip,row.split(','))
        count=0
        try:
            for item in smi('-i',idx,'--query-compute-apps=pid'):
                if not item.strip():continue
                count+=int((Path('/proc')/str(int(item))).stat().st_uid==os.getuid())
        except (ValueError,OSError,subprocess.SubprocessError):count=None
        emit('GPU',idx=idx,model=model,total_MiB=total,used_MiB=used,free_MiB=free,util_pct=util,uid_compute=count)
except (ValueError,OSError,subprocess.SubprocessError):print('GPU unavailable')
jobs={'T1':(2704514,2704511,44988465),'j1':(502502,502437,43314870),'j2':(2767138,502437,45038056),'j3':(2767142,502437,45038882),'a02':(457032,457030,40006568)}
def sample(k):
    pid,ppid,tick=jobs[k]
    path=Path('/proc')/str(pid)
    try:
        if path.stat().st_uid!=os.getuid():return None
        a=(path/'stat').read_bytes().rsplit(b')',1)[1].split()
        if int(a[19])!=tick or int(a[1])!=ppid or a[0] in (b'Z',b'X'):return None
        return (int(a[11])+int(a[12]),int(a[36]),a[0].decode())
    except (ValueError,OSError,IndexError):return None
def cpu():return list(map(int,Path('/proc/stat').read_text().splitlines()[0].split()[1:9]))
begin=cpu()
start={k:sample(k) for k in jobs}
t0=time.monotonic_ns()
time.sleep(3)
finish={k:sample(k) for k in jobs}
elapsed=time.monotonic_ns()-t0
delta=[b-a for a,b in zip(begin,cpu())]
assert boot()==original
for k,(pid,ppid,tick) in jobs.items():
    try:
        if not (start[k] and finish[k]):raise ValueError()
        total,psr,state=finish[k]
        sizes={}
        for line in (Path('/proc')/str(pid)/'status').read_text().splitlines():
            key,_,s=line.partition(':')
            if key in ('VmHWM','VmRSS','RssAnon','VmSwap'):
                n,unit=s.split()
                if unit!='kB':raise ValueError()
                sizes[key]=int(n)*1024
        if not sample(k) or len(sizes)!=4:raise ValueError()
        emit(k,pid=pid,tick=tick,state=state,cpu=psr,ticks=total,delta=total-start[k][0],**sizes)
    except (ValueError,OSError):emit(k,identity_or_activity='unconfirmed')
mem={r.split(':')[0]:int(r.split()[1])*1024 for r in Path('/proc/meminfo').read_text().splitlines() if r.split(':')[0] in ('MemTotal','MemAvailable','SwapTotal','SwapFree')}
room=mem['MemAvailable']
cores=len(os.sched_getaffinity(0))
limit=cores
cg=Path('/sys/fs/cgroup')
p=cg/next(x[4:] for x in Path('/proc/self/cgroup').read_text().splitlines() if x.startswith('0::/'))
assert p.resolve(strict=True)==p and (cg==p or cg in p.parents)
while True:
    for f in ('memory.max','memory.high','cpu.max'):
        if (p/f).is_file():
            v=(p/f).read_text().split()
            if v[0]!='max':
                if f=='cpu.max':limit=min(limit,int(v[0])/int(v[1]))
                else:room=min(room,int(v[0])-int((p/'memory.current').read_text()))
    if p==cg:break
    p=p.parent
emit('host',boot=original,sample_ns=elapsed,hz=os.sysconf('SC_CLK_TCK'),logical=os.cpu_count(),allowed=cores,ceiling=limit,load=os.getloadavg(),idle_pct=100*delta[3]/sum(delta),iowait_pct=100*delta[4]/sum(delta),effective_bytes=room,swap_devices=len(Path('/proc/swaps').read_text().splitlines())-1,**mem)
for path in ('/home','/mnt/evo'):
    v=os.statvfs(path)
    emit('disk',path=path,available_bytes=v.f_bavail*v.f_frsize,inodes=v.f_favail)
PC_ADMIN
date -Ins
