"""Original restricted 241 process, E9 only. No truth, signing, replay or automatic release.
Call only on the authentic owner event with preverified original modules and custody.
The durable root belongs to this approved synthetic use. No group leaves that domain."""
import os, json, time, hashlib, dataclasses, resource, stat, math, socket
from contextlib import contextmanager
from pathlib import Path

def need(v):
    if not v: raise ValueError('HOLD E9')
def filehash(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def canon(x):
    if dataclasses.is_dataclass(x):return canon(dataclasses.asdict(x))
    if isinstance(x,dict):return {'pairs':[[canon(k),canon(v)] for k,v in x.items()]}
    if isinstance(x,(list,tuple)):return [canon(v) for v in x]
    if type(x) in (bool,str,int) or x is None:return x
    if type(x) is float:
        need(math.isfinite(x))
        return x
    if type(x).__module__.split('.')[0]=='numpy' and x.ndim==0:return canon(x.item())
    raise ValueError('unexpected non-aggregate')
def digest(o):
    return hashlib.sha256(json.dumps(o,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()

class Execution:
    scope='E9'
    def __init__(self,series,main,decision,reading,authority,fd):
        self.pid=os.getpid()
        self.series,self.main,self.d,self.reader=series,main,decision,reading
        self.cfg=decision['configuration']
        self.a=authority
        self.keys=tuple(series.groups())
        self.seeds=tuple(main.SEEDS)
        self.steps=[];self.opened=[];self.done=[]
        self.first=None;self.record=None;self.final=None
        self.fd=fd
        st=os.fstat(fd)
        need(stat.S_ISDIR(st.st_mode) and st.st_uid==os.geteuid()==1000090 and stat.S_IMODE(st.st_mode)==0o700)
        need([st.st_dev,st.st_ino]==authority.private_identity and not os.listdir(fd))
        need(socket.gethostname()=='newslab-server-241' and os.environ['CUDA_VISIBLE_DEVICES']=='')
        need(resource.getrlimit(resource.RLIMIT_CORE)[0]==0)
        need(self.seeds==(20261006,20261007,20261008) and decision['attempt']==reading['attempt'])
        need(0<decision['expires_ns']<=authority.until_ns)
        need(self.owner(digest(decision),self.cfg,self.pid))
        need(self.room(self.cfg,self.pid,0))
        self.write('start',dict(attempt=decision['attempt'],pid=self.pid,decision=digest(decision),
             grant=authority.receipt,configuration=self.cfg,expires=decision['expires_ns']))
    def write(self,name,record):
        need(os.getpid()==self.pid and time.time_ns()<self.d['expires_ns'])
        b=json.dumps(record,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
        f=os.open(name,os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW|os.O_RDWR,0o600,dir_fd=self.fd)
        try:
            need(os.write(f,b)==len(b));os.fsync(f);os.fsync(self.fd)
            need(os.fstat(f).st_nlink==1 and os.pread(f,len(b)+1,0)==b)
        finally:os.close(f)
        return hashlib.sha256(b).hexdigest()
    def owner(self,tag,cfg,pid):
        # Original receipt authenticated outside the reader. A decision dict
        # alone never grants use. No discretionary decisions based on outcomes.
        a=self.a
        return (a.approved is True and a.pid==pid==self.pid==os.getpid()
                and a.decision==tag==digest(self.d) and a.configuration==self.cfg==cfg
                and a.reader==self.d['reader'] and a.receipt==self.d['authority']
                and a.grid==self.series.PLAN and a.mode==self.d['mode']
                and a.scope==self.reader['scope']=='E9' and time.time_ns()<self.d['expires_ns'])
    def room(self,cfg,pid,n):
        need(self.owner(self.a.decision,cfg,pid) and type(n) is int and -1<=n<=107)
        # Effective ram includes cgroups, affinity, concurrent allocations,
        # anonymous row cache and prior commitments in the origin snapshot.
        r=self.a.resources(pid,n)
        v=os.fstatvfs(self.fd)
        soft=resource.getrlimit(resource.RLIMIT_NOFILE)[0]
        left=soft-len(os.listdir('/proc/self/fd')) if soft!=-1 else math.inf
        need(self.a.until_ns>=self.d['expires_ns'] and r['valid_until']>=self.d['expires_ns'])
        need(set(os.sched_getaffinity(0))==set(self.a.cpus))
        need(all(type(r[k]) is int and r[k]>=0 for k in ('ram','disk','inodes','fds')))
        return all(min(r[k],actual)>=self.a.required[k]>0 for k,actual in
                   [('ram',r['ram']),('disk',v.f_frsize*v.f_bavail),('inodes',v.f_favail),('fds',left)])
    def released(self,p,c):
        return p==self.cfg==self.main.identity(c) and c['model']=='DenseTNT' and c['scope']=='E9'
    def verify(self,p,c):
        return self.released(p,c) and all(self.reader[k]==self.a.evidence[k] for k in ('B5','activation','ruling'))
    def verify_e9_modules_and_oracle(self,p,oracle,grid):
        need(p==self.cfg and grid==self.series.PLAN and oracle is self.a.coverage)
        root=Path(self.series.__file__).parent
        files={f.name:filehash(f) for f in root.iterdir() if f.suffix in ('.py','.tsv')}
        need(files==self.a.series_pins and files['GROUPS_CL1318.tsv']==grid)
        return filehash(self.main.__file__)==self.a.main and self.a.oracle_verified is True
    @contextmanager
    def reserve(self,p,s,scope):
        need(p==self.cfg and scope=='E9' and s==self.seeds[len(self.opened)])
        token=self.write('reserve-'+str(s),dict(pin=p,seed=s,scope=scope))
        self.opened.append((s,token))
        yield
        need(self.done==list(self.seeds))
    def restricted_group_receipt(self,p,k,z):
        need(p==self.cfg and len(self.opened)==3 and k==self.keys[len(self.steps)])
        need(set(z)=={'cells','passing','choices','moves'})
        if self.steps:need(self.record is not None and self.choice=='full107')
        value=digest(canon(z))
        hx=self.write('group-%03d'%len(self.steps),dict(group=k,pin=p,value=value))
        self.steps.append(value)
        if len(self.steps)==1:self.first=hx
        return True
    def accepted_pin(self,p,k,pid):
        need((p,k,pid)==(self.cfg,self.keys[0],self.pid) and len(self.steps)==1)
        return self.first
    def commit_once(self,attempt,x):
        need(self.record is None and attempt==self.reader['attempt'] and len(self.steps)==1)
        need(x['first']==self.first and x['decision']==self.a.decision and x['pid']==self.pid)
        self.choice=x['choice']
        self.record=self.write('budget',x)
        return self.record
    def confirmed(self,attempt,h):
        return attempt==self.reader['attempt'] and h==self.record and self.choice=='full107'
    def accept_restricted_summary(self,p,t,x):
        need(self.record and self.final is None and p==self.cfg and x['release'] is False)
        if self.choice=='stop':need(len(self.steps)==1 and x==dict(timing_only=True,release=False))
        else:
            need(len(self.steps)==107 and tuple(x['groups'])==self.keys)
            need([digest(canon(v)) for v in x['groups'].values()]==self.steps)
        self.final=self.write('restricted',dict(first_seconds=t,budget=self.record,summary=canon(x)))
        return True
    def seed_receipt(self,p,s,keys):
        need(self.final and p==self.cfg and keys==self.keys[:len(self.steps)])
        need(s==self.seeds[len(self.done)])
        return dict(seed=s,pin=p,reserve=self.opened[len(self.done)][1],summary=self.final)
    def accept(self,s,r):
        need(self.seed_receipt(self.cfg,s,self.keys[:len(self.steps)])==r)
        self.write('close-'+str(s),r);self.done.append(s)

def run(budget,series,reg,source,receiver,reading,observed,offers,leg_fds,cfg,main,decision,authority,fd):
    need(filehash(budget.__file__)=='8c6a56524f609135bdb94e5271ba74dfdf5ba18622bc4815ef3a311a73c7a83f')
    need(filehash(series.__file__)==budget.SERIES and main.identity(cfg)==reading['configuration'])
    ctx=Execution(series,main,decision,reading,authority,fd)
    result=budget.run241(series,reg,source,receiver,reading,observed,offers,leg_fds,
                         cfg,ctx,main,authority.coverage,decision,ctx.owner,ctx,ctx.room)
    need(ctx.done==list(ctx.seeds))
    ctx.write('returned',dict(receipt=result,release=False))
    return result
