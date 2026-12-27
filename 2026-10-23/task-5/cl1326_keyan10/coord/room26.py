"""241 WF-O only. Original 10 registrar calls before any claim. No product opens."""
from pathlib import Path
import os, resource, socket, stat, subprocess, time
G=2**30
HOME=Path('/home/thsxw')
GPU='GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f'
def need(x):
    if not x:raise RuntimeError('WF-O admission held')
def run(*args):
    return subprocess.check_output(args,timeout=15,stderr=subprocess.DEVNULL,
        stdin=subprocess.DEVNULL,env=dict(PATH='/usr/bin:/bin',LC_ALL='C')).decode().strip()
def card():
    def get(key):
        return run('/usr/bin/nvidia-smi','-i','0','--query-'+key,'--format=csv,noheader,nounits')
    a=[s.strip() for s in get('gpu=index,uuid,name,driver_version,memory.free,utilization.gpu').split(',')]
    need(a[:4]==['0',GPU,'NVIDIA GeForce RTX 5090','610.57.04'])
    rows=get('compute-apps=pid,used_gpu_memory').splitlines()
    active=[list(map(int,x.split(','))) for x in rows]
    return dict(info=a,active=active,at=time.time_ns())
def k6():
    # Only the authenticated original. No mmap credit, no credit for file RSS.
    p=Path('/proc/531296')
    def identity():
        st=(p/'stat').read_bytes().rsplit(b')',1)[1].split()
        need(p.stat().st_uid==1000090 and st[0] not in (b'Z',b'X'))
        need(int(st[1])==531294 and int(st[19])==14688333)
    if not p.exists():
        need(not Path('/proc/531294').exists())
        return dict(active=False,increment=0)
    identity()
    marks={k:int(v.split()[0])*1024 for k,v in (l.split(':',1) for l in (p/'status').read_text().splitlines())
           if k in ('VmRSS','RssAnon','RssShmem','VmSwap')}
    need(0<=marks['RssAnon']<=marks['VmRSS']<=32*G and marks['RssShmem']==marks['VmSwap']==0)
    banks={}
    for f in (p/'fd').iterdir():
        try:
            if os.readlink(f)!='/memfd:k6-rows (deleted)':continue
        except FileNotFoundError:continue
        v=f.stat()
        need(os.readlink(f)=='/memfd:k6-rows (deleted)' and stat.S_ISREG(v.st_mode))
        need(v.st_uid==1000090 and v.st_size==9686609744)
        banks[v.st_dev,v.st_ino]=min(v.st_size,v.st_blocks*512)
    identity()
    need(len(banks)==3)
    credit=sum(banks.values())+marks['RssAnon']
    return dict(active=True,anon=marks['RssAnon'],bank=sum(banks.values()),increment=70*G-credit)
def preflight():
    need(socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==1000090)
    a=card()
    dev,fs,opts=run('/usr/bin/findmnt','-no','SOURCE,FSTYPE,OPTIONS','-T',str(HOME)).split()
    need((dev,fs)==('/dev/sdb1','ext4') and 'rw' in opts.split(',') and 'quota' not in opts)
    v=os.statvfs(HOME)
    need(v.f_bavail*v.f_frsize>=26*G and v.f_favail>=36000 and not v.f_flag & os.ST_RDONLY)
    soft=resource.getrlimit(resource.RLIMIT_NOFILE)[0]
    room=soft-len(os.listdir('/proc/self/fd'))
    need(room>=256 and os.access(HOME,os.W_OK|os.X_OK))
    price=k6()
    mem={k:int(v.split()[0])*1024 for k,v in (l.split(':',1) for l in Path('/proc/meminfo').read_text().splitlines())}
    need(mem['SwapTotal']==0)
    available=mem['MemAvailable']
    base=Path('/sys/fs/cgroup')
    sub,=[s[4:] for s in Path('/proc/self/cgroup').read_text().splitlines() if s.startswith('0::/')]
    cur=base/sub
    need(cur.resolve(strict=True)==cur and (cur==base or base in cur.parents))
    while True:
        for n in ('memory.high','memory.max'):
            if (cur/n).exists():
                x=(cur/n).read_text().strip()
                if x!='max':available=min(available,int(x)-int((cur/'memory.current').read_text()))
        if cur==base:break
        cur=cur.parent
    # E9's WF commitment is the same 24 GiB, charged once. Reserve 4 more
    # for variation in MTR and other work. Keep original resource taps intact.
    other=price['increment']
    need(available>other+28*G)
    b=card()
    need(min(int(x['info'][4]) for x in (a,b))>=12288)
    need(abs(int(a['info'][4])-int(b['info'][4]))<=4096)
    return dict(at=time.time_ns(),gpu=[a,b],free=available,k6=price,fd_room=room,
        disk=v.f_bavail*v.f_frsize,inodes=v.f_favail,
        budget=dict(memory=24*G,other_ram=other,reserve=4*G,disk=10*G,other_disk=16*G,
                    inodes=18000,other_inodes=18000,fd=256,seconds=14400))
