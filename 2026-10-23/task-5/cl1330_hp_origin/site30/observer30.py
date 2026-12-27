"""Original 241 parent, operated only by the authenticated Q6 custodian."""
import datetime,os,re,stat,sys,threading,subprocess,json,ctypes
from pathlib import Path
from types import SimpleNamespace as NS
import authority30 as A,relay30 as wire,ordinary_site
from custody30.channel import C,H,need,birth
from dispatch30 import W,OUT,SITE,PY,put,stamp,actual,environment,ns,MOUNT

def drop():
    lib=ctypes.CDLL(None)
    need(lib.prctl(38,1,0,0,0)==0)
    need(lib.prctl(47,4,0,0,0)==0)
    header=(ctypes.c_uint32*2)(0x20080522,0)
    caps=(ctypes.c_uint32*6)()
    need(lib.capset(header,caps)==0)
    unprivileged()

def unprivileged():
    data=dict(row.split(':',1) for row in Path('/proc/self/status').read_text().splitlines() if ':' in row)
    need(all(int(data[k],16)==0 for k in ('CapEff','CapAmb','CapPrm','CapInh')))
    need(int(data['NoNewPrivs'])==1 and os.getuid()==os.geteuid()==1000090)

def gpu(query):
    return subprocess.check_output(['/usr/bin/nvidia-smi',query,'--format=csv,noheader,nounits','-i','0'],
        timeout=12,stderr=subprocess.DEVNULL).decode().strip()
def snapshot():
    mem=Path('/proc/meminfo').read_text()
    available=int(re.search('^MemAvailable: +([0-9]+) kB',mem,re.M)[1])
    f,u=map(int,gpu('--query-gpu=memory.free,memory.used').split(','))
    rows=['sample '+stamp(),'gpu0 free_mib=%d used_mib=%d'%(f,u)]
    jobs=gpu('--query-compute-apps=pid,used_memory')
    if not jobs:rows.append('processes: none, reading ok')
    for row in jobs.splitlines():
        pid,m=map(int,row.split(','))
        # Avoid reading other users' identities. Preserve only an actual kernel numeric UID locally.
        uid=Path('/proc/%d'%pid).stat().st_uid
        rows.append('pid=%d user=%d used_mib=%d'%(pid,uid,m))
    disks=[]
    for d in ('/mnt/evo',str(W)):
        v=os.statvfs(d)
        disks.append(v.f_bavail*v.f_frsize)
        rows.append('disk %s %d'%(d,disks[-1]))
    rows.append('ram_available_kb %d'%available)
    return ('\n'.join(rows)+'\n').encode(),f,available*1024,disks
def gate(p):
    need(datetime.datetime.now().astimezone()<datetime.datetime.fromisoformat(p['valid_until']))
    need(len(os.sched_getaffinity(0))>=p['cpu_min'])
    snap,gpu_free,ram,(evo,home)=snapshot()
    need(gpu_free>=p['gpu_mib'] and min(evo,p['effective_evo'])>=p['evo_bytes']
         and min(home,p['effective_home'])>=p['home_bytes'])
    root=Path('/sys/fs/cgroup')
    lines=[r[4:] for r in Path('/proc/self/cgroup').read_text().splitlines() if r.startswith('0::/')]
    need(len(lines)==1 and '..' not in Path(lines[0]).parts)
    d=root/lines[0]
    while d!=root:
        for name in ('memory.max','memory.high'):
            if (d/name).exists():
                v=(d/name).read_text().strip()
                if v!='max':ram=min(ram,int(v)-int((d/'memory.current').read_text()))
        d=d.parent
    need(ram>=p['ram_bytes'])
    return snap,('gates passed %s gpu0_free_mib=%d evo_bytes=%d home_bytes=%d net_ram=%d schedule=%s\n'%(
        stamp(),gpu_free,evo,home,ram,H(C(p)))).encode()

def event_time():
    p=Path(A.ROOT)/'run/EVENTS.jsonl'
    try:
        with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK),'rb') as f:
            z=os.fstat(f.fileno())
            need(stat.S_ISREG(z.st_mode))
            f.seek(max(0,z.st_size-16384))
            lines=f.read(16384).splitlines()
    except FileNotFoundError:return 'none'
    if not lines:return 'none'
    m=re.search(rb'"time": "([0-9T:+-]{24})"',lines[-1])
    return m[1].decode() if m else 'none'

class Proof:
    def __init__(self,t,state,keys,accepted,pipe,paths):
        self.t,self.p,self.keys,self.accepted,self.pipe=t,state['p'],keys,accepted,pipe
        self.state,self.paths=state,paths
        self.ev=Path(t.ev)
        self.used=False
        self.done=threading.Event()
        self.failed=False
        self.first=True
        self.ack=False
        self.o=H(C(state['reply']['order']))
        self.anchor=H(C(state['reply']))
    def original_environment(self):return environment()
    def public_keys(self):return self.keys
    def taipei_today_and_acceptance(self):return datetime.date.today(),self.accepted
    def attest_isolated_namespace(self,p):
        unprivileged()
        return (p==self.t.plan and ns()==self.state['ns'] and actual(self.paths)
             and H(MOUNT.read_bytes())==self.p['mount_sha'] and self.ack and not self.done.is_set())
    def current_order(self,t):
        return (self.used and t is self.t and H(C(self.state['reply']))==self.anchor and not self.done.is_set()
           and t.plan.run==self.state['reply']['order']['run'] and self.ev.is_dir())
    def authorize_single_launch(self,t,h):
        need(t is self.t and not self.used and h==self.state['offer']['config_sha'])
        self.used=True
        need(self.ev.parent==Path(A.FORMAL+'_launch') and self.ev.parent.resolve()==self.ev.parent)
        for root in (Path(A.FORMAL),self.ev.parent,W/'tmp'):
            root.mkdir(mode=0o700,exist_ok=True)
            need(root.resolve(strict=True)==root and root.stat().st_uid==os.getuid())
        self.ev.mkdir(mode=0o700)
        put(self.ev/'RUN.json',C(t.run_fields))
        put(self.ev/'CALL.txt',('caller dispatch30.py '+self.o+' '+stamp()+'\n').encode())
        put(self.ev/'CLAIM',(self.anchor+'\n').encode())
        return self.current_order(t)
    def private_console(self,t):
        need(self.current_order(t))
        return open(self.ev/'console.log','xb')
    def check_capacity_and_exclusion(self,t):
        need(self.current_order(t))
        for p in (A.ROOT,A.FORMAL+'/ACCESS_LOG_HO7B_MULTI.jsonl',A.FORMAL+'_launch/CLOSED_'+H(t.start.encode())):
            need(not os.path.lexists(p))
        snap,receipt=gate(self.p)
        put(self.ev/'GATE.txt',receipt)
        put(self.ev/'BEFORE.txt',snap)
        return True
    def desktop_admission(self,*args):
        t=self.t
        need(self.first and self.current_order(t))
        self.first=False
        need(args==(A.QUOTA,t.identity,t.independent_run,A.BUNDLE,H(t.before),H(t.after),H(t.start.encode())))
        return NS(**self.state['reply']['admission'])
    def sample(self,f):
        f.write(snapshot()[0]+b'last_event '+event_time().encode()+b'\n')
        f.flush()
    def during(self,f):
        with f:
            while not self.done.wait(30):
                try:self.sample(f)
                except Exception:
                    self.failed=True
                    f.write(('sample '+stamp()+'\nSAMPLE FAILED\nlast_event unknown\n').encode())
                    f.flush()
    def observe_before_release(self,b,cmd):
        need(not self.first and not self.ack and self.current_order(self.t))
        need(actual(self.paths) and ns()==self.state['ns'])
        child=Path('/proc')/str(b.pid)
        parent=int((child/'stat').read_text().rsplit(')',1)[1].split()[1])
        proc=Path('/proc')/str(parent)
        tick=birth(parent)
        need(int((proc/'stat').read_text().rsplit(')',1)[1].split()[1])==os.getpid())
        for d in (child,proc):
            need([os.readlink(d/'ns'/k) for k in ('user','mnt','net')]==ns())
            need((d/'exe').samefile(PY) and (d/'cwd').samefile(SITE/'ac2'))
            need((d/'cmdline').read_bytes()==b'\0'.join(map(os.fsencode,cmd))+b'\0')
        comm=(child/'comm').read_text().strip()
        need(re.fullmatch('python[.0-9]*',comm))
        put(self.ev/'PID',('%d\n'%b.pid).encode())
        put(self.ev/'PROCESS.txt',('pid=%d ppid=%d comm=%s exe=%s cmd=%s\n'%(
            b.pid,parent,comm,os.readlink(child/'exe'),' '.join(cmd))).encode())
        parked=dict(fields=wire.binding_fields(b),supervisor=[os.getpid(),birth(os.getpid())],
            launcher=[parent,tick],mount_sha=self.p['mount_sha'],order_sha=self.o)
        need(self.pipe.ask('parked',parked)==[b.fingerprint()])
        need(birth(parent)==tick and birth(b.pid)==b.birth)
        self.b=b
        f=open(self.ev/'DURING.txt','xb')
        self.sample(f)
        self.thread=threading.Thread(target=self.during,args=(f,),daemon=True)
        self.thread.start()
        self.ack=True
        return True
    def bound_policy(self,b):
        need(self.b==b and self.ack)
        return self
    def record_original_exit(self,b,status,rc):
        need(self.b==b and self.ack and not self.done.is_set() and os.waitstatus_to_exitcode(status)==rc)
        self.done.set()
        self.status=status
        put(self.ev/'EXIT',('rc=%d signal=%s ended=%s\n'%(rc if rc>=0 else 128-rc,str(-rc) if rc<0 else 'none',stamp())).encode())
        self.thread.join()
        put(self.ev/'AFTER.txt',snapshot()[0])
        return True
    def separate_collection(self,b,status):
        need(self.done.is_set() and b==self.b and self.status==status)
        self.result=ordinary_site.after(self.t,b,status)
        return 0
