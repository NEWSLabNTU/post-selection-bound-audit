"""Restricted original supervisor. No CLI, retry path or synthetic authority."""
from pathlib import Path
from types import SimpleNamespace as NS
import fcntl,importlib,json,os,sys,time,subprocess as sp
import numpy as np
from . import bound as b, custody as ct, output, original_release
from .origin import _runtime
from .receipts import PY,EXE,SEEDS,need,sha,wire,digest
from .operator_main import Authority,Origin,record,unit
from .adapter import identity_pin,roster_pin,order_pin
from .pair_store import private,checked,sync,fresh
ROOT=b.ROOT
READS='9787b49800905fb8175a39717609744f3d5a73c9c359151371d6a8a9d9ef7712'
# 241 unitraj Python lacks the binding. Same Linux memfd and seals. ABI receipt #9666.
MFD_CLOEXEC,MFD_ALLOW_SEALING=1,2
F_ADD_SEALS,F_GET_SEALS=1033,1034
F_SEAL_SEAL,F_SEAL_SHRINK,F_SEAL_GROW,F_SEAL_WRITE=1,2,4,8
SEAL=F_SEAL_WRITE|F_SEAL_GROW|F_SEAL_SHRINK|F_SEAL_SEAL
STEPS=(('prelabel',None),*(('seed',s) for s in SEEDS),('pool',None))
def name(i):
    role,s=STEPS[i]
    return unit(s) if s else role

def blank():
    import ctypes
    need(sys.platform=='linux' and os.uname().machine=='x86_64')
    create=ctypes.CDLL(None,use_errno=True).memfd_create
    create.argtypes=(ctypes.c_char_p,ctypes.c_uint)
    create.restype=ctypes.c_int
    fd=create(b'wf-private',MFD_ALLOW_SEALING|MFD_CLOEXEC)
    if fd<0:raise OSError(ctypes.get_errno(),'memfd_create')
    need(fd>2 and not os.get_inheritable(fd) and fcntl.fcntl(fd,F_GET_SEALS)==0)
    return fd
def seal(fd,data):
    need(os.fstat(fd).st_size==0 and len(data)>0)
    with os.fdopen(os.dup(fd),'wb',buffering=0) as dest:
        need(dest.write(data)==len(data))
    need(fcntl.fcntl(fd,F_ADD_SEALS,SEAL)==0)
    need(fcntl.fcntl(fd,F_GET_SEALS)==SEAL)
    return sha(data)
def take(fd,pin):
    need(fcntl.fcntl(fd,F_GET_SEALS)==SEAL)
    n=os.fstat(fd).st_size
    need(0<n<2**30)
    data=os.pread(fd,n,0)
    need(len(data)==n and sha(data)==pin)
    return data

class Streams:
    def __init__(self,fds):
        self.fds=fds
        self.hashes={}
    def send(self,s,orders):
        need(s==SEEDS[len(self.hashes)])
        data=np.asarray([len(x) for x in orders],dtype='<u4').tobytes()+b''.join(x.tobytes() for x in orders)
        self.hashes[str(s)]=seal(self.fds[str(s)],data)
    def finish(self,r,members,result,stages):
        need(len(self.hashes)==3)
        self.hashes['common']=seal(self.fds['common'],wire(dict(population=r.population,universe=r.universe,
            cache=r.cache,build=r.build,stages=stages,traces=sorted(r.traces.items()))))
        return self.hashes
    def load(self,a,pre):
        x=json.loads(take(self.fds['common'],pre['streams']['common']))
        r=NS(universe=tuple(x['universe']),population=tuple(x['population']),cache=tuple(x['cache']),
             traces={tuple(k):v for k,v in x['traces']},build=x['build'],eligibility=None)
        lex={s:i for i,s in enumerate(sorted(r.universe,key=str.encode))}
        store={s:i for i,s in enumerate(r.cache)}
        r.ids,r.source,r.lexical,r.store=map(tuple,zip(*((k,i,lex[k],store[k]) for i,k in enumerate(r.universe) if k in store)))
        a.roster=r
        a.stages=x['stages']
        a.seals={s:pre['members'][str(s)] for s in SEEDS}
        need(len(r.universe)==5867 and len(r.ids)==len(store)==5858 and len(r.traces)==9)
        for s,z in a.seals.items():
            need(z['identity']==identity_pin(r) and z['roster']==roster_pin(r) and z['seed']==s)
            need(z['verified'] is True and z['actions']==3150786 and z['outside']==0)
            need(sha(wire([a.stages[k] for k in r.ids]))==z['stage'])
        if a.role=='seed':
            key=str(a.seed)
            raw=take(self.fds[key],pre['streams'][key])
            lengths=np.frombuffer(raw,dtype='<u4',count=5858)
            need(int(lengths.sum())==148468 and max(lengths)<=31)
            arr=np.frombuffer(raw,dtype='<f8',offset=5858*4).reshape(148468,30,2)
            a.orders=tuple(np.split(arr,np.cumsum(lengths,dtype=np.int64)[:-1]))
            need(order_pin(a.orders)==a.seals[a.seed]['order'])

def environment(plan,launch):
    _runtime()
    need(sys.executable==PY and sys.version_info[:3]==(3,10,22) and np.__version__=='2.2.6')
    need(sha(Path(PY).read_bytes())==EXE and os.nice(0)==19 and os.path.samefile('/proc/self/fd/0',os.devnull))
    need(plan['reads']==READS and plan['positive_pass'] is True)
    base=Path(plan['code_root'])
    private(base)
    need(base.parent==b.HOME and base!=ROOT and Path.cwd()==base)
    code=plan['code']
    for k,h in code.items():
        p=base/k
        need(p.is_relative_to(base) and str(p.relative_to(base))==k and '..' not in p.parts)
        b.read(p,h)
    for obj in (launch,output,sys.modules[__name__]):
        need(sha(Path(obj.__file__).read_bytes())==code[Path(obj.__file__).relative_to(base).as_posix()])
    need(set(plan['evidence'])==(ct.COMMON|ct.MAIN)-{'all_three_prelabel','census','seed_access'})
    need(all(digest(v) for v in plan['evidence'].values()))
    need(plan['evidence']['transfer_exit']==b.TRANSFER and plan['evidence']['owner_transfer']==b.OWNER)
    need(len(plan['p7'])==len(set(plan['p7']))==39 and all(digest(v) for v in plan['p7']))
    before=wire(plan)
    need(launch.authenticate(plan) is True and wire(plan)==before)

def validated(i,link,plan_pin,previous):
    root=ROOT/name(i)
    private(root)
    x=json.loads(b.read(root/'exit.json',link,True))
    w=json.loads(b.read(root/'wait.json',x['wait'],True))
    c=json.loads(b.read(root/'commit.json',x['commit'],True))
    start=json.loads(b.read(root/'start.json',c['start'],True))
    need(start['index']==i and start['previous']==previous and start['plan']==plan_pin)
    need(start['parent']==w['parent']==c['parent'] and start['at']<=c['at']<=w['at'])
    need(w['pid']==c['pid']==x['pid'] and w['rc']==x['rc']==0 and w['start']==c['start'])
    need((c['role'],c['seed'])==STEPS[i] and c['plan']==plan_pin and c['previous']==previous)
    stage=root if i==0 else root/'private'
    private(stage)
    for n,h in c['files'].items():
        need(n==Path(n).name)
        checked(stage/n,h)
    if c['role']=='seed':
        need({'ADMIN_PRIVATE.json','REDUCED.bin','NATIVE_PRIVATE.json'}<=set(c['files']))
        ticket=json.loads(b.read(root/'prelog.json',c['reservation'],True))
        need(ticket['pid']==c['pid'] and ticket['seed']==c['seed'] and ticket['committed'] is True)
        need(ticket['unit']==name(i) and ticket['all_prelabel_before_access'] is True)
        txn=json.loads(b.read(root/'transaction.json',ticket['transaction'],True))
        need(txn['intent']['plan']==plan_pin and txn['intent']['previous']==previous)
        checked(root/'intent.json',txn['evidence']['seed_access'])
        checked(ct.BASE/('main_%d.claim'%c['seed']),ticket['claim'])
        checked(ct.BASE/('main_%d.done'%c['seed']),c['files']['ADMIN_PRIVATE.json'])
        checked(root/'qualification.json',c['qualification'])
    return NS(**c,rc=w['rc'],verified=True,root=stage)

def child(fd,pin):
    cfg=json.loads(take(fd,pin))
    plan=cfg['plan']
    i=cfg['index']
    role,s=STEPS[i]
    launch=importlib.import_module(cfg['launch'])
    environment(plan,launch)
    private(ROOT)
    root=ROOT/name(i)
    private(root)
    start=json.loads(b.read(root/'start.json',cfg['start'],True))
    need(start['parent']==os.getppid()==cfg['ppid'] and start['plan']==sha(wire(plan)))
    need(start['index']==i==len(cfg['links']) and start['argv']==sha(wire(sys.argv[:2])) and sys.argv[2]==pin)
    previous=start['plan']
    certs={}
    for j,link in enumerate(cfg['links']):
        if j==0 or role=='pool':
            cert=validated(j,link,start['plan'],previous)
            need(cert.parent==os.getppid())
            if j==0:pre=cert
            else:certs[cert.seed]=cert
        else:
            # Only administrative wait chain here. No other seed's private reduction.
            z=json.loads(b.read(ROOT/name(j)/'exit.json',link,True))
            need(z['rc']==0 and z['pid']>0)
        previous=link
    need(start['previous']==previous)
    class Joined(Authority,output.Output):pass
    a=Origin()
    auth=Joined()
    auth.original=a
    a.auth=auth
    a.role,a.seed,a.root,a.pid=role,s,root,os.getpid()
    a.plan,a.plan_pin,a.previous=plan,start['plan'],previous
    a.members,a.files={},{}
    a.transport=Streams(cfg['fds'])
    a.m=launch.modules()
    a.job=job=NS(role=role)
    if role!='pool':
        base=b.sources(plan)
        a.modules,a.receipts=base[:2]
        need({str(k):v['F_seal'] for k,v in a.modules.binding.PINS.items()}==
             original_release.AUTHORITY.grant['full_actions'])
        job.inputs=base
    if i:
        a.stage=fresh(root,'private')
        a.pre=cfg['links'][0]
        data=json.loads(b.read(pre.root/'seals.json',pre.files['seals.json'],True))
        a.transport.load(a,data)
        a.idx=np.random.Generator(np.random.PCG64(20261115)).integers(0,5858,(20000,5858),dtype=np.int64)
        a.idx.setflags(write=False)
        if role=='seed':
            job.scan_metadata=b.metadata()
            job.inputs=base+(s,a.roster,a.orders,ct.bindings()['models'][str(s)],a.idx,tuple(a.seals[s]['cuts']),tuple(plan['tolerance']))
        else:
            a.exits=certs
            need(tuple(certs)==SEEDS and len({z.pid for z in certs.values()})==3)
            job.inputs=(a.roster,a.idx,plan['eps'])
    output.execute(auth,a.m,job)
    extra={}
    if role=='prelabel':
        need(len(a.sealed)==4 and len(a.files)==4)
    elif role=='seed':
        need(a.ticket.unopened.state=='exhausted' and a._wf_scan_state=='confirmed')
        need(auth.reduction16==a.files['REDUCED.bin'] and auth.adm16==a.files['ADMIN_PRIVATE.json'])
        sync(ct.BASE)
        extra=dict(draw=auth.draw16,reservation=a.ticket.digest,qualification=a.qualification)
    else:
        need(not a.pending and set(a.files)=={'THRESHOLD_PRIVATE.json','CENSUS.json','NATIVE_DESCRIPTIVE.json',
                                             'CORE_PRIVATE.json','SUPPLEMENT_PRIVATE.json'})
    need(os.getppid()==cfg['ppid'])
    import resource
    extra['hwm_kib_at_commit']=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    record(root,'commit.json',dict(start=cfg['start'],pid=a.pid,parent=cfg['ppid'],role=role,seed=s,
        plan=a.plan_pin,previous=previous,at=time.time_ns(),files=a.files,**extra))

BOOT="""import sys,os,json,hashlib,fcntl,importlib,importlib.util,types
try:
 fd=int(sys.argv[1])
 data=os.pread(fd,os.fstat(fd).st_size,0)
 if hashlib.sha256(data).hexdigest()!=sys.argv[2]:raise ValueError()
 d=json.loads(data)
 if d['ppid']!=os.getppid() or d['plan']['code_root']!=os.getcwd():raise ValueError()
 package=d['launch'].split('.')[0]
 key=package+'/original_release.py'
 raw=open(key,'rb').read()
 if hashlib.sha256(raw).hexdigest()!=d['plan']['code'][key]:raise ValueError()
 name=package+'.original_release'
 auth=types.ModuleType(name)
 auth.__file__=os.path.abspath(key)
 sys.modules[name]=auth
 exec(compile(raw,auth.__file__,'exec'),vars(auth))
 g=auth.install(d['authority'],d['ppid'],d['outer'])
 if g['plan']!=d['plan'] or package!=g['package']:raise ValueError()
 sys.path.insert(0,os.getcwd())
 importlib.import_module(d['supervisor']).child(fd,sys.argv[2])
except BaseException:os._exit(41)
"""

def supervise(plan,launch):
    environment(plan,launch)
    need(not os.path.lexists(ROOT))
    for s in SEEDS:
        for suffix in ('claim','done'):need(not os.path.lexists(ct.BASE/('main_%d.%s'%(s,suffix))))
    ROOT.mkdir(mode=0o700)
    private(ROOT)
    sync(ROOT.parent)
    previous=plan_pin=sha(wire(plan))
    links=[]
    pids=set()
    env=dict(HOME=str(b.HOME),PATH='/usr/bin:/bin',LC_ALL='C.UTF-8',CUDA_VISIBLE_DEVICES='',
             OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',NUMEXPR_NUM_THREADS='1')
    fds={k:blank() for k in ['common',*map(str,SEEDS)]}
    try:
        for i,(role,s) in enumerate(STEPS):
            root=fresh(ROOT,name(i))
            chosen=fds if not i else {k:v for k,v in fds.items() if k in ('common',str(s))}
            fd=blank()
            try:
                start=record(root,'start.json',dict(index=i,parent=os.getpid(),plan=plan_pin,
                    previous=previous,at=time.time_ns(),argv=sha(wire(['-c',str(fd)])),boot=sha(BOOT.encode())))
                pin=seal(fd,wire(dict(index=i,launch=launch.__name__,supervisor=__name__,plan=plan,
                    authority=original_release.AUTHORITY.pin,outer=original_release.AUTHORITY.outer,
                    ppid=os.getpid(),start=start,links=links,fds=chosen)))
                cmd=[PY,'-I','-B','-c',BOOT,str(fd),pin]
                record(root,'command.json',dict(argv=cmd,at=time.time_ns()))
                p=sp.Popen(cmd,env=env,pass_fds=(fd,*chosen.values()),close_fds=True,
                           stdin=sp.DEVNULL,stdout=sp.DEVNULL,stderr=sp.DEVNULL)
                rc=p.wait()
                wait=record(root,'wait.json',dict(pid=p.pid,parent=os.getpid(),at=time.time_ns(),rc=rc,start=start))
                need(rc==0 and p.pid not in pids)
                pids.add(p.pid)
                commit=sha((root/'commit.json').read_bytes())
                link=record(root,'exit.json',dict(pid=p.pid,rc=rc,wait=wait,commit=commit))
                cert=validated(i,link,plan_pin,previous)
                need(cert.pid==p.pid and cert.parent==os.getpid() and cert.start==start)
                if not i:
                    seals=json.loads(b.read(root/'seals.json',cert.files['seals.json'],True))
                    need(set(seals['streams'])==set(fds))
                    for k,v in fds.items():take(v,seals['streams'][k])
                links.append(link)
                previous=link
            finally:os.close(fd)
        return record(ROOT,'internal.json',dict(plan=plan_pin,exits=links,at=time.time_ns(),downstream_release=False))
    except BaseException:
        record(ROOT,'HOLD.json',dict(plan=plan_pin,completed=links,at=time.time_ns()))
        raise
    finally:
        for fd in fds.values():os.close(fd)
