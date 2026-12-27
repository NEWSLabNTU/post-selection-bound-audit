set -euo pipefail
test "$(hostname)" = newslab-server-241
test "$(id -u)" = 1000090
date -Ins
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1
nice -n 19 ionice -c3 /usr/bin/python3 -IB -u - <<'PY'
from pathlib import Path
import base64,json,time,hashlib,os,subprocess
G=2**30
root=Path('/home/thsxw')
s=root/'cl1330_ndp_s5_E9-S5-125705-a01'
def emit(label,**kw):print(label,json.dumps(kw,sort_keys=True))
def sha(b):return hashlib.sha256(b).hexdigest()
def get(p):
    assert p.resolve(strict=True)==p and p.is_file()
    return p.read_bytes()
def clocks():
    rows=[l.split() for l in Path('/proc/stat').read_text().splitlines() if l.startswith('cpu')]
    return {int(x[0][3:]):list(map(int,x[1:9])) for x in rows if x[0][3:].isdigit()}
boot=Path('/proc/sys/kernel/random/boot_id').read_text().strip()
assert boot=='a11acd87-d3ec-4314-b818-3d5377592b66'
assert all(p.resolve(strict=True)==p for p in (s,))
orig=clocks()
vm=subprocess.check_output(['/usr/bin/vmstat','1','4'],text=True,timeout=12)
end=clocks()
allowed=sorted(os.sched_getaffinity(0))
idle={k:round((end[k][3]-orig[k][3])/max(1,sum(end[k])-sum(orig[k])),3) for k in allowed}
emit('cpu',boot=boot,allowed=allowed,load=os.getloadavg(),idle=idle,idle_equiv=sum(idle.values()))
print(vm)
for path in (root,Path('/mnt/evo')):
    st=os.statvfs(path)
    emit('disk',path=str(path),bytes=st.f_bavail*st.f_frsize,inodes=st.f_favail)
import fcntl
for target,pin in [(s,'675fae1a05745577963c82565d634a4daf966d55d3a83017ede4cb7d257c1c55'),(Path(str(s)+'-r2'),'de46e9324348f7bb39a4c863dec31dc817d433e9e753a749228be8aaa6af1b22'),(Path(str(s)+'-r3'),'b6dfe63e19d39df5188bdaae8eda574161beca047d452a36bcf27663c323e604')]:
    assert target.resolve(strict=True)==target
    fd=os.open(target,os.O_DIRECTORY|os.O_NOFOLLOW)
    try:
        fcntl.flock(fd,fcntl.LOCK_EX|fcntl.LOCK_NB)
        assert set(os.listdir(target))=={'admin','restricted','code'}
        assert not any((target/'admin').iterdir()) and not any((target/'restricted').iterdir())
        data=get(target/'code/FILES.json')
        assert sha(data)==pin and len(json.loads(data))==98
        emit('S5_root',root=str(target),unlocked=True,unused=True,grant=False,package=pin)
    finally:os.close(fd)
def proc(label,pid,tick,ppid):
    p=Path('/proc')/str(pid)
    def identity():
        v=(p/'stat').read_bytes().rsplit(b')',1)[1].split()
        assert int(v[19])==tick and int(v[1])==ppid and v[0] not in (b'X',b'Z')
    try:
        identity()
        banks={}
        if label=='K6':
            for f in (p/'fd').iterdir():
                try:
                    if os.readlink(f)!='/memfd:k6-rows (deleted)':continue
                    st=f.stat()
                    assert st.st_uid==1000090 and st.st_size==9686609744 and os.readlink(f)=='/memfd:k6-rows (deleted)'
                    banks['%s:%s'%(st.st_dev,st.st_ino)]=min(st.st_blocks*512,st.st_size)
                except FileNotFoundError:continue
            assert len(banks)==3
        d=dict(l.split(':',1) for l in (p/'status').read_text().splitlines() if ':' in l)
        assert set(map(int,d['Uid'].split()))=={1000090}
        sizes={k:int(d[k].split()[0])*1024 for k in ('VmRSS','VmHWM','RssAnon','VmSwap') if d[k].split()[1]=='kB'}
        assert 0<=sizes['RssAnon']<=sizes['VmRSS'] and sizes['VmSwap']==0
        cpus=sorted(os.sched_getaffinity(pid))
        cg=(p/'cgroup').read_text()
        identity()
        emit(label,at_ns=time.time_ns(),pid=pid,tick=tick,ppid=ppid,cpus=cpus,banks=banks,threads=int(d['Threads']),**sizes)
        return sizes['RssAnon']+sum(banks.values()),cg
    except (OSError,AssertionError,KeyError) as e:
        emit(label,pid=pid,identity_or_credit_unconfirmed=type(e).__name__)
        return 0,None
k,kcg=proc('K6',3654495,31464776,3654470)
b,acg=proc('a02',457032,40006568,457030)
mem={k:int(v.split()[0])*1024 for k,v in (l.split(':',1) for l in Path('/proc/meminfo').read_text().splitlines())}
def room(cg):
    if cg is None:return None
    base=Path('/sys/fs/cgroup')
    sub,=[v[4:] for v in cg.splitlines() if v.startswith('0::/')]
    p=base/sub
    assert p.resolve(strict=True)==p and (p==base or base in p.parents)
    free=mem['MemAvailable']
    cpu=len(allowed)
    while True:
        for name in ('memory.max','memory.high','cpu.max'):
            if not (p/name).exists():continue
            v=(p/name).read_text().split()
            if v[0]=='max':continue
            if name=='cpu.max':cpu=min(cpu,int(v[0])/int(v[1]))
            else:free=min(free,int(v[0])-int((p/'memory.current').read_text()))
        if p==base:return free,cpu
        p=p.parent
own=room(Path('/proc/self/cgroup').read_text())
emit('memory',at_ns=time.time_ns(),available=mem['MemAvailable'],own=own,K6=room(kcg),a02=room(acg),
     K6credit=k,a02credit=b,swap_total=mem['SwapTotal'],swap_active=len(Path('/proc/swaps').read_text().splitlines())-1,
     overcommit=Path('/proc/sys/vm/overcommit_memory').read_text().strip())
PY
date -Ins
