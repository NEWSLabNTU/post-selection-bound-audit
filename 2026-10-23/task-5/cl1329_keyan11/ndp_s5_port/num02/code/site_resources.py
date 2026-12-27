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

def status(pid,history=None):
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
    if history is not None:
        history.append(max(size('VmRSS'),size('VmHWM')))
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
                high=[]
                tick,parent,a,active=status(p,high) if role=='a02' else status(p)
            except FileNotFoundError:
                # Absent without a verified handback keeps the full commitment.
                need(not (Path('/proc')/str(p)).exists() and x.get('on_exit')=='reserve')
                active=False
            else:need(tick==x['tick'])
            if not active:
                need(x.get('on_exit')=='reserve')
                state='outstanding'
            else:
                represented=((anon_id(p,tick),a),)
                # The timing job has its own immutable 20 GiB check. Forecast
                # only growth back to its observed high water on the same PID.
                if role=='a02':
                    need(len(high)==1 and high[0]>=a>0)
                    cap=high[0]
                if role=='K6' and x.get('banks') is True:
                    represented+=banks(p)
                    need(status(p)[0]==tick)
        result.append(Reservation(role,state,env,cap,represented))
    return tuple(result)


# Administrative notices only. The issuer verifies the original receipts on PC.
# A fresh per-role capability is committed in the ticket, disclosed only on handback.
from site_custody import parse,sha,token
import re,stat
ORIGIN={
    'K6':('DenseTNT-CL1329-E9-a03','1013d44cafa6e16bf7f63d37e69963d5c9036cdb5d7c46f1b8a77d69fed26600',3654495,31464776),
    'a02':('NDPNet-CL1330-S5-cal.1.P0.0.0-a02','6be9c75ba6d106844fc32fe442f080c70c1236b73587219e97b9bfcf937d8175',457032,40006568)}
def binding(d):
    return tuple(d[k] for k in ('source_attempt','source_pin','pid','tick'))

def _notice(raw,t,row,host,grant_sha,clock,live):
    d=parse(raw)
    need(type(d) is dict and raw==pack(d)+b'\n' and set(d)=={
        'attempt','context','boot','grant_sha','role','source_attempt','source_pin','pid','tick',
        'handoff_sha','issued_ns','secret'}|({'detach_sha'} if live else {'exit_sha','rc'}))
    role=row['role']
    need(role in ('K6','T1','a02') and row['status'] in ('outstanding','running'))
    need((d['attempt'],d['context'],d['boot'],d['grant_sha'],d['role'])==
         (t.attempt,token(t.context),host,token(grant_sha),role))
    need(type(d['issued_ns']) is int and 0<d['issued_ns']<=clock<t.end_ns)
    need(sha(bytes.fromhex(token(d['secret'])))==token(row['live_pin' if live else 'release_pin']))
    need(type(d['pid']) is int and d['pid']>1)
    if live:need(role=='T1' and row['status']=='outstanding')
    else:need(type(d['rc']) is int and d['rc']==0)
    need(token(d['handoff_sha'])!=token(d['detach_sha' if live else 'exit_sha']))
    if role=='T1':
        need(re.fullmatch(r'DenseTNT-CL1330-T1-[A-Za-z0-9_.-]+',d['source_attempt']))
        token(d['source_pin'])
        if row['status']=='running':need(binding(row)==binding(d))
    else:
        need(row['status']=='running' and binding(d)==ORIGIN[role])
    if row['status']=='running':need((row['pid'],row['tick'])==(d['pid'],d['tick']))
    if d['tick'] is None:need(not live and role=='T1' and row['status']=='outstanding')
    else:need(type(d['tick']) is int and d['tick']>0)
    return d

def validate_release(raw,t,row,boot,grant_sha,now_ns):
    return _notice(raw,t,row,boot,grant_sha,now_ns,False)
def validate_live(raw,t,row,boot,grant_sha,now_ns):
    return _notice(raw,t,row,boot,grant_sha,now_ns,True)

def read_notice(root,name):
    p=root/name
    st=p.lstat()
    need(stat.S_ISREG(st.st_mode) and st.st_uid==os.getuid() and st.st_nlink==1)
    need(stat.S_IMODE(st.st_mode)==0o400 and 0<st.st_size<=4096)
    with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW),'rb') as f:
        need(os.fstat(f.fileno())==st)
        data=f.read(4097)
        end=os.fstat(f.fileno())
        need(len(data)==st.st_size and end==p.lstat() and st.st_mtime_ns==end.st_mtime_ns)
    return data

def gone(pid):
    try:os.stat('/proc/'+str(pid))
    except FileNotFoundError:return True
    return False

def current_claims(root,t,p,remembered,clock):
    grant=(root.parent/'grant.json').read_bytes()
    obj=parse(grant)
    need(grant==pack(obj)+b'\n' and obj['root']==str(root))
    need(sha(pack(obj['scope']))==t.context==obj['ticket']['context'])
    need(obj['scope']['resources']==p and obj['ticket']['attempt']==t.attempt)
    from dataclasses import asdict
    need(pack(obj['ticket'])==pack(asdict(t)))
    tag=sha(grant)
    rows={r['role']:dict(r) for r in p['reservations']}
    need(len(rows)==len(p['reservations']))
    accepted={}
    def observe(row,live=False):
        name=('live_T1' if live else 'release_'+row['role'])+'.json'
        try:
            raw=read_notice(root,name)
            d=_notice(raw,t,row,p['boot'],tag,clock,live)
            need(obj['scope']['issued_ns']<=d['issued_ns'])
            need(name not in remembered or remembered[name]==sha(raw))
            return name,sha(raw),d
        except (OSError,ValueError,KeyError,TypeError,OverflowError):
            # Missing or untrusted notices never release a reservation.
            need(name not in remembered)
            return name,None,None
    for role in ('K6','a02','T1'):
        r=rows[role]
        if r['status']=='released':continue
        match=None
        if role=='T1':
            if rows['K6']['status']!='released':continue
            if r['status']=='outstanding':
                key,h,match=observe(r,True)
                if match:accepted[key]=h
        name,h,d=observe(r)
        if d and match:need(binding(d)==binding(match))
        if d and (name in remembered or gone(d['pid'])):
            accepted[name]=h
            # No credit for the departed task. The fresh available sample already reflects it.
            r.update(status='released',cap=0)
        elif match:
            # Outstanding 70 GiB remains protected. reserved() rechecks the same identity.
            r.update(status='running',pid=match['pid'],tick=match['tick'],on_exit='reserve')
    need(remembered.items()<=accepted.items())
    remembered.update(accepted)
    active=[x['pid'] for x in rows.values() if x['status']=='running']
    need(len(active)==len(set(active)))
    return list(rows.values())

class Resources:
    def __init__(self,root,t,policy):
        self.root,self.t,self.policy=root,t,policy
        self.latest=None
        self.seq=0
        self.received={}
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
        rows=current_claims(self.root,t,p,self.received,now())
        claims=reserved(rows,Reservation)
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
        # Limit new work to j1 until the authenticated handover. A
        # missing PID without evidence remains outstanding.
        dense={z.role:z.status for z in claims}
        self.only_first=(dense['K6']!='released' or dense['T1']=='outstanding')
        self.latest=SimpleNamespace(available=available,cgroup_headroom=room,reservations=claims,
            workers=workers,cpus=cpus,priority_clear=True,io_clear=io,no_swap=not swapped and over=='0',
            disk_clear=disk>=p['disk_bytes'] and free>=p['inodes'],sampled_ns=stamp)
        from dataclasses import asdict
        evidence=dict(context=t.context,only_first=self.only_first,returns=dict(self.received),at_ns=stamp,available=available,cgroup_headroom=room,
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
