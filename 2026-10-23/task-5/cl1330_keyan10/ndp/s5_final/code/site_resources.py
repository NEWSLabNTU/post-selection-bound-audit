"""Only administrative state of this run and named protected jobs. No data, GPU or commands."""
import os,time,subprocess
from types import SimpleNamespace
from pathlib import Path
from site_custody import need,exclusive,pack

G=2**30
def now():return time.time_ns()
def boot():return Path('/proc/sys/kernel/random/boot_id').read_text().strip()
def mem():
    m=Path('/proc/meminfo').read_text().splitlines()
    a=int(next(x for x in m if x.startswith('MemAvailable:')).split()[1])*1024
    root=Path('/sys/fs/cgroup')
    sub,=[x[4:] for x in Path('/proc/self/cgroup').read_text().splitlines() if x.startswith('0::/')]
    p=root/sub
    need(p.resolve(strict=True)==p and (p==root or root in p.parents))
    room=a
    cores=len(os.sched_getaffinity(0))
    while True:
        for f in ('memory.max','memory.high'):
            if (p/f).is_file():
                cap=(p/f).read_text().strip()
                if cap!='max':room=min(room,max(0,int(cap)-int((p/'memory.current').read_text())))
        if (p/'cpu.max').is_file():
            cap,period=(p/'cpu.max').read_text().split()
            if cap!='max':cores=min(cores,int(cap)//int(period))
        if p==root:break
        p=p.parent
    return a,room,cores

def status(pid):
    need(type(pid) is int and pid>1)
    path=Path('/proc')/str(pid)
    def key():
        seq=(path/'stat').read_bytes().rsplit(b')',1)[1].split()
        return int(seq[19]),int(seq[1]),seq[0]
    tick,parent,state=key()
    d=dict(row.split(':',1) for row in (path/'status').read_text().splitlines() if ':' in row)
    need(set(map(int,d['Uid'].split()))=={os.getuid()})
    if state in (b'X',b'Z'):return tick,parent,0,False
    def size(k):
        num,unit=d[k].split()
        need(unit=='kB' and num.isdigit())
        return int(num)*1024
    anon=size('RssAnon')
    need(anon<=size('VmRSS') and size('VmSwap')==0 and key()[:2]==(tick,parent))
    return tick,parent,anon,True

def banks(pid):
    # Only the three historical K6 banks, counted once per physical object.
    out={}
    for f in (Path('/proc')/str(pid)/'fd').iterdir():
        try:
            if os.readlink(f)!='/memfd:k6-rows (deleted)':continue
            st=f.stat()
            need(st.st_uid==os.getuid() and st.st_size==9686609744)
            need(os.readlink(f)=='/memfd:k6-rows (deleted)')
            out['bank:%d:%d'%(st.st_dev,st.st_ino)]=min(st.st_size,512*st.st_blocks)
        except FileNotFoundError:continue
    return tuple(out.items()) if len(out)==3 else ()

def anon_id(pid,tick):return 'anon:%d:%d'%(pid,tick)

def reserved(rows,Reservation):
    result=[]
    for x in rows:
        role,state,env,cap=(x[k] for k in ('role','status','envelope','cap'))
        represented=()
        if state=='running':
            p=x['pid']
            try:
                tick,parent,a,active=status(p)
            except FileNotFoundError:
                # Absence is not a release. Only an explicit exit rule can revoke it.
                need(not (Path('/proc')/str(p)).exists() and x.get('on_exit') in ('release','reserve'))
                active=False
            else:need(tick==x['tick'])
            if not active:
                need(x.get('on_exit') in ('release','reserve'))
                state='released' if x['on_exit']=='release' else 'outstanding'
            else:
                represented=((anon_id(p,tick),a),)
                if role=='K6' and x.get('banks') is True:
                    represented+=banks(p)
                    need(status(p)[0]==tick)
        result.append(Reservation(role,state,env,cap,represented))
    return tuple(result)

class Resources:
    def __init__(self,root,t,policy):
        self.root,self.t,self.policy=root,t,policy
        self.latest=None
        self.seq=0
    def current(self,live):
        from admission import Reservation
        p,t=self.policy,self.t
        need(p['boot']==boot())
        # Three actual one-second intervals, excluding the since-boot summary.
        lines=subprocess.check_output(['/usr/bin/vmstat','1','4'],text=True,timeout=10).splitlines()
        z=[list(map(int,x.split())) for x in lines[-3:]]
        need(len(z)==3 and all(len(v)>=16 for v in z))
        io=all(v[6]==v[7]==0 and v[14]>0 and v[15]<10 for v in z)
        swapped=bool(Path('/proc/swaps').read_text().splitlines()[1:])
        over=Path('/proc/sys/vm/overcommit_memory').read_text().strip()
        claims=reserved(p['reservations'],Reservation)
        workers={}
        for pid in live.values():
            try:tick,ppid,a,active=status(pid)
            except FileNotFoundError:
                # No resident credit until the parent has reaped the child.
                continue
            need(ppid==os.getpid())
            if active:workers[pid]=(anon_id(pid,tick),a)
        available,room,cores=mem()
        stat=os.statvfs(self.root)
        disk=stat.f_bavail*stat.f_frsize
        free=stat.f_favail
        cpus=tuple(c for c in t.cpu_set if c in os.sched_getaffinity(0) and c not in p['protected_cpus'])
        cpus=cpus[:max(0,cores-p['protected_cores'])]
        # The site owner fixes the protected interval and any earlier handover.
        # Capacity comes from the current sample, never from the old 94 + 20 rule.
        stamp=now()
        need(stamp<p['priority_until_ns'])
        idle=min(v[14] for v in z)
        # Existing lanes are already included in live. Limit only unused CPU slots.
        count=min(len(cpus),len(live)+max(0,(len(os.sched_getaffinity(0))*idle)//100-p['idle_margin']))
        cpus=cpus[:count] if not live else self.keep_live(cpus,count,live)
        self.latest=SimpleNamespace(available=available,cgroup_headroom=room,reservations=claims,
            workers=workers,cpus=cpus,priority_clear=True,io_clear=io,no_swap=not swapped and over=='0',
            disk_clear=disk>=p['disk_bytes'] and free>=p['inodes'],sampled_ns=stamp)
        from dataclasses import asdict
        evidence=dict(context=t.context,at_ns=stamp,available=available,cgroup_headroom=room,
            commitments=[asdict(c) for c in claims],workers=workers,cpus=cpus,idle_pct=idle,
            swap_active=swapped,io_clear=io,free_bytes=disk,free_inodes=free)
        self.seq+=1
        with exclusive(self.root/('capacity_%06d.json'%self.seq)) as f:
            f.write(pack(evidence)+b'\n');f.flush();os.fsync(f.fileno())
        return self.latest
    @staticmethod
    def keep_live(cpus,count,live):
        occupied=set()
        for pid in live.values():
            try:a=os.sched_getaffinity(pid)
            except ProcessLookupError:continue
            if len(a)==1:occupied.update(a)
        return tuple(sorted(cpus,key=lambda c:c not in occupied)[:count])
    def verified(self,r,live):
        return r is self.latest and 0<=now()-r.sampled_ns<=10**10 and self.policy['boot']==boot()
