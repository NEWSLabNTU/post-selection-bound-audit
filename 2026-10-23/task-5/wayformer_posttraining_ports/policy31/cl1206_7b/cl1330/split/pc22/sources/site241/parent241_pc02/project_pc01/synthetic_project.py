"""PC only. All Linux calls, receipts and research modules are virtual stand-ins."""
from pathlib import Path,PurePosixPath
from types import ModuleType,SimpleNamespace as NS
import hashlib,sys,io,time,stat
D=Path(__file__).resolve().parent
H=lambda b:hashlib.sha256(b).hexdigest()
def check(v):
    if not v:raise AssertionError('fixture error')
def load(path,pin):
    raw=path.read_bytes()
    check(H(raw)==pin)
    x=ModuleType(path.stem)
    exec(compile(raw,str(path),'exec'),vars(x))
    return x
check(sys.flags.isolated and sys.flags.no_site and sys.dont_write_bytecode and not sys.flags.optimize)
noop=lambda *a:None
sys.modules['fcntl']=NS(LOCK_EX=1,LOCK_NB=2,flock=noop)
sys.modules['resource']=NS(setrlimit=noop,RLIMIT_CORE=0)
PP='87597fc745970242936e89b4e2509f5614a32887ee5777175d652e248d4dc6ac'
MP='b01b6ede4c1d2bee688dbdd99134999a75bd3e7885552ef0d4bf13d94fae25ca'
A0='b4ddf7520d5e1427bcc016de0a8710e0d227b0f2a80dfef0fa2c4eedfbf9f6f5'
p=load(D/'project_parent.py',PP)
s=load(D/'meter_project.py',MP)
m=load(D.parent/'r2/parent241.py',A0)
split=load(D.parents[4]/'split.py','7f2121a5217c4adacd0ff6788b01dd2a6c918db0da06f6feaa38a25b0a9552f3')
sys.modules['split']=split
pack=m.pack
pin=lambda name:H(('mock '+name).encode())
files={}
class Stream(io.BytesIO):
    def fileno(self):return 9
    def flush(self):files[trace]=self.getvalue()
class V(PurePosixPath):
    def iterdir(self):return iter([z for z in files if z.parent==self]+([p.PKG] if self==p.LIB else []))
    def open(self,*args,**kw):
        check(self==trace and self not in files)
        return Stream()
    def read_bytes(self):return files[self]
    def resolve(self,strict=True):return self
    def lstat(self):return NS(st_mode=stat.S_IFREG,st_uid=1000090,st_nlink=1)
    def stat(self):return NS(st_dev=2065,st_size=len(files.get(self,b'')),st_blocks=8)
R=m.ROOT=p.R=s.R=V('/fake')
A=m.A=p.A=s.A=R/'authority'
p.LIB=R/'project_lib'
p.PKG=p.LIB/'cl131'
p.TMP=R/'project_tmp'
trace=p.record('s05').with_suffix('.jsonl')
s.Path=V
s.__file__=str(R/'meter_project.py')
p.PAIR=pin('inv')
p.THREE={n:pin(n) for n in p.THREE}
m.ITEM=pin('item')
m.ACCEPTED=pin('own')
f=NS(ACCEPT=m.ACCEPTED,INSTALL=pin('ins'),PARENT=A0,site=lambda:m,
     before=lambda a,b,h:a==b'mock own' and b==b'mock ins' and h==p.PAIR)
p.first=lambda:f
m.accepted=lambda x:m.check(x,m.ACCEPTED)
m.check_root=m.directory=noop
m.available=lambda g:{'free':10**12}
class Null(io.BytesIO):
    def fileno(self):return 10
p.open=lambda *a,**kw:Null()
def store(path,x):
    check(path not in files)
    files[path]=pack(x)
    return H(files[path])
def read(path,h=None):
    if path not in files:raise FileNotFoundError('virtual missing')
    return files[path] if h is None else m.check(files[path],h)
m.read=read
m.put=store
m.absent=lambda k:m.need(k not in files)
fake=NS(environ={k:str(p.TMP) for k in ('HOME','TMPDIR','XDG_CACHE_HOME','MPLCONFIGDIR','NUMBA_CACHE_DIR')},
        umask=noop,open=lambda *a:8,close=noop,O_DIRECTORY=1,O_RDONLY=2,O_NOFOLLOW=4,
        fsync=noop,fstat=lambda n:NS(st_size=len(files[trace]),st_blocks=8),devnull='virtual',dup2=noop,
        statvfs=lambda x:NS(f_frsize=4096,f_bavail=10**7,f_favail=10**6),waitstatus_to_exitcode=lambda x:x,
        path=NS(lexists=lambda name:name in files))
fake.environ['TMUX']=str(A/'project01.sock')+',1,0'
s.os=p.os=fake
def scan():
    return dict(dict.fromkeys(s.METRICS,0),mono_ns=time.monotonic_ns(),churn=0,
                free=10**12,free_inodes=10**6,fs_free=10**12,fs_inodes=10**6)
s.scan=scan
def measure(stream,first,delay,fn):
    s.emit(stream,dict(s.quantify(scan(),first,fake.fstat(9)),event='sample'))
    return fn()
s.measure=measure
sys.modules['vf']=NS(base=lambda a:(m,m.accepted(a)))
def prior(stage,n,g,other,bad):
    code=stage.upper()
    loop=dict(issue='WF7B241_'+code+'_A01',phase=stage,inventory=p.PAIR,accepted=m.ACCEPTED,grant=pin(code),
              status='EXIT_ZERO',rc=0,permit=pin(stage+'permit'),done=pin(stage+'done'),
              spent=pin('spent'),access=pin('access'),pending=pin('pending'))
    h=store(m.record(stage,'exit'),loop)
    z=dict(types=True,visualization=True) if stage=='build' else {
       'pass':True,'comparison_sha256':g['accepted_comparison'],'coverage_sha256':pin('cities'),
       'windows':4817,'bits_checked':144510 if bad!='bits' else 144509}
    y=dict(status='COMPLETE',wait_rc=0,issue=loop['issue'],checked=z,ended_ns=1,exit_sha256=h,
           **{k:loop[k] for k in ('spent','pending','done','access')})
    old=dict(permit=loop['permit'],grant_sha256=loop['grant'])
    if stage=='compare':
        old.update({k:v for k,v in g.items() if k.startswith('build_') or k=='joint_seal_sha256'})
    submit=store(A/(stage+'01.order'),old)
    if stage=='build':p.BUILD_ORDER=submit
    y['order']=submit
    receipt=H(pack(y))
    files[A/(stage+'01.exit')]=pack(y)
    files[A/(stage+'01.ready')]=pack(dict(exit=receipt,order=submit))
    y['receipt_sha256']=receipt
    a=dict(order=submit,begin=dict(n=n,rc=0),ready=dict(n=n+1,rc=0),
           terminal=dict(n=n+2,rc=0,stdout=H(pack(y)+b'\n')),receipt=y,truth_join=False)
    a[('compare' if stage=='build' else 'project')+'_permit']=False
    raw=pack(a)
    files[other]=raw
    for k,v in dict(accepted_sha256=H(raw),order=submit,exit_sha256=h,receipt_sha256=receipt,
                    done_sha256=loop['done']).items():g[stage+'_'+k]=v
    return raw

def run(bad):
    files.clear()
    events=[]
    files[R/'s05_241.py']=('from vf import base\nPARENT='+repr(A0)).encode()
    s.SOFT=H(files[R/'s05_241.py'])
    files[A/'item13.md']=b'mock item'
    files[A/'build01.own']=b'mock own'
    files[A/'build01.install']=b'mock ins'
    files[R/'meter_project.py']=b'mock meter'
    files[R/'project_parent.py']=b'mock parent'
    for n in p.THREE:files[p.PKG/n]=('mock '+n).encode()
    cfg=dict(root=str(R),state='BOUND',sources={'phase.py':p.PHASE},models={},input_roots=[],
             selected_csv={},writer_static=dict(limit_bytes=s.CAP))
    p.PAIR=store(R/'inventory.json',{'241':cfg})
    budget=dict(stage='project',limit_bytes=s.CAP,interval_ms=10000,dev=2065,added_bytes=10**9,
                added_inodes=4832 if bad=='inodes' else 5000,unreflected_bytes=0,unreflected_inodes=0)
    g=dict(phase='project',truth_join=False,attempt=1,owner='fixture',signed_at='fixture',
        item13_sha256=m.ITEM,accepted_comparison=pin('comparison'),required_free_bytes=10**9,required_inodes=5000)
    permit=dict(g,scope='Wayformer-nuPlan-7b',inventory_sha256=p.PAIR)
    g.update(issue=p.ISSUE,root=str(R),inventory=p.PAIR,accepted=f.ACCEPT,installation=f.INSTALL,parent_sha256=A0,
             entry_sha256=m.TRUST,project_only_sha256=p.ARCHIVE,analysis=m.ANALYSIS,analysis_seal_sha256=m.SEAL,
             analysis_sealed_ns=m.SEALED_NS,joint_seal_sha256=p.JOINT,custody_chain_sha256=f.ACCEPT,
             exclusive_continuity=True,precheck_before_authorization=True,s05_limit_bytes=s.CAP,
             project_parent_sha256=pin('parent'),finish=pin('parent'),meter_sha256=pin('meter'),
             s05_sha256=H(pack(budget)),review_sha256=pin('review'),grant_sha256=pin('grant'),
             not_before_ns=2,expires_ns=10**20,models={},input_roots=[],selected_csv={})
    prior('build',10448,g,A/'compare01.build',bad)
    ac=prior('compare',20000,g,A/'project01.compare',bad)
    permit['prior']={'build':g['build_done_sha256'],'compare':g['compare_done_sha256']}
    if bad=='prior':permit['prior'].pop('compare')
    if bad=='permit':permit['accepted_comparison']=pin('wrong')
    g['permit']=store(A/'project.json',permit)
    g['log_sha256']=H(ac)
    if bad=='missing':ac=b''
    if bad=='library':files[p.PKG/'common.py']+=b' '
    if bad=='extra':files[p.PKG/'extra.py']=b' '
    if bad=='clock':g['expires_ns']=1
    if bad=='joint':g['joint_seal_sha256']=pin('other')
    if bad=='ref':g['build_done_sha256']=pin('other')
    if bad=='truth':g['truth_join']=True
    if bad=='hold':files[A/'compare01.hold']=b''
    if bad=='stop':files[R/'build.stop.json']=b''
    raw=pack(g)
    signed=H(raw)
    check(p.before(ac,raw,signed))
    if bad=='reused':files[p.record('spent')]=b''
    if bad=='cache':files[R/'cache']=b''
    if bad=='late':files[A/'project01.compare']+=b' '
    def phase_run(stage,inv,permit_h):
        check(events==['preload'] and stage=='project' and inv==p.PAIR and permit_h==g['permit'])
        events.append('phase')
        phase.STARTED=True
        acc=dict(phase=stage,inventory=inv,permit=permit_h)
        store(R/'project.access.json',acc)
        store(R/'project.done.json',dict(acc,item13=m.ITEM,status='PASS',private=proj))
        if bad=='phase':raise ValueError('fixture')
    def preload(buf):
        check(p.record('spent') in files and set(buf)==set(p.THREE))
        events.append('preload')
    p.preload=preload
    keys=[{'key':i} for i in range(4817)]
    common=split.phase_hash([x['key'] for x in keys])
    idx=dict(windows=keys,bindings=dict(window_manifest_sha256=common,projection_sha256=pin('projection')))
    proj=dict(windows=4817,actions=55000,common=dict(sha256=common),batch=dict(sha256=pin('batch')),
          cache_sha256=pin('cache'),preflight=dict(sha256=pin('preflight')),
          comparison=dict(sha256=pin('bad') if bad=='drift' else g['accepted_comparison']))
    phase=NS(STARTED=False,ROOT=R,run=phase_run,new=store,Context=lambda *args:NS(bound=lambda x:dict(sha256=pin('batch'))),
        check_chain=lambda *args:dict(compare=dict(comparison=dict(sha256=g['accepted_comparison']))))
    sys.modules['wfledger.history']=NS(load_cache_index=lambda *args:idx)
    sys.modules['forward142']=NS(recheck_projection=lambda ctx,d:d['project'])
    m.module=lambda name,h:{'meter_project.py':s,'project_parent.py':p,'code/phase.py':phase,
                   'trust241.py':NS(tree=lambda *args:{'code/phase.py':p.PHASE},packages=noop)}[name]
    def fork():
        p.worker(m,g,cfg,permit,H(files[p.record('submit')]),p.dependencies(m))
        return 9
    fake.fork=fork
    fake.waitpid=lambda *args:(9,2 if bad=='rc' else 0)
    result=s.run_metered('project',accepted_bytes=b'mock own',budget=budget,authenticated_order=raw,verified_sha256=signed)
    check(events==['preload','phase'])
    if bad=='summary':files[p.record('s05_close')]+=b' '
    if bad=='trace':files[trace]+=b' '
    if bad=='pending':del files[p.record('pending')]
    if bad=='exit':result['parent']['rc']=1
    if bad=='alter':result['parent']['project_pin']['windows']=0
    if bad=='metrics':result['samples']=1
    result=p.after('project',result,raw,signed)
    check(result=={'pass':True,'project_pin':split.project_pin(proj,idx),'batch_sha256':pin('batch')})
run(None)
cases='inodes prior permit missing library extra clock joint ref truth hold stop reused cache late phase drift rc summary trace pending exit alter metrics'.split()
for case in cases:
    try:run(case)
    except (ValueError,FileNotFoundError):continue
    raise AssertionError(case)
print('PC synthetic only',PP,MP)
print('One accepted, rejected',len(cases),cases)
print('Actual control validation, meter limits/statistics, parent transitions, project_pin.')
print('Virtual FS, clock window, pins, software, preload, fork/wait, phase, recheck and sampling. No SSH or research files.')
