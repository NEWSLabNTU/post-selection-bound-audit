"""Importable S5 E9 host interface. No issuer, CLI, auto-start, retry or timing ticket."""
import ast,ctypes,functools,json,os,re,sys,time,socket,stat
from pathlib import Path
from dataclasses import dataclass,asdict
from site_custody import (SOURCE,ENTRY,SEEDS,need,token,checked,sha,parse,pack,inputs,
                          inventory,Sink,exclusive)
import site_resources

PY='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
PY_SHA='181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8'

def first_pin(code,context):
    """Read code and pinned metadata only. Match main.identity, not admission.identity."""
    def ident(x):return sha(json.dumps(x,sort_keys=True,ensure_ascii=False,allow_nan=False).encode())
    def assign(file,key):
        mod=ast.parse((Path(code)/'retained107'/file).read_bytes())
        v,=[n.value for n in mod.body if isinstance(n,ast.Assign) and
            any(isinstance(t,ast.Name) and t.id==key for t in n.targets)]
        return v
    grid=ast.literal_eval(assign('schedule.py','PLAN'))
    spec=assign('engine.py','SPEC')
    need(isinstance(spec,ast.Call) and spec.func.id=='dict' and not spec.args)
    plan={k.arg:(grid if isinstance(k.value,ast.Name) and k.value.id=='PLAN'
                 else ast.literal_eval(k.value)) for k in spec.keywords}
    plan['group']=[1,'P0',0,0]
    p=parse(checked(Path(code)/'s5_source_pins.json',SOURCE))
    cfg=dict(p['support'],model='NDPNet',scope='E9',review_only=False,
             source=SOURCE,clearance=token(context),ledgers=p['ledgers'],
             code=parse((Path(code)/'code.json').read_bytes()),training_status=p['training_status'],
             plant=plan,scientific_approval=ident(plan),positive_control=ident(plan))
    return ident(cfg)

def policy(t,p):
    need(type(t.worker_bytes) is int and t.worker_bytes>0 and 0<t.end_ns<=p['priority_until_ns'])
    need(len(t.cpu_set)==len(set(t.cpu_set)) and set(t.cpu_set).isdisjoint(p['protected_cpus']))
    need(all(type(n) is int and n>=0 for n in (*t.cpu_set,*p['protected_cpus'],
                                               p['protected_cores'],p['idle_margin'])))
    need(p['disk_bytes']>0 and p['inodes']>0)
    rows=p['reservations']
    roles=[r['role'] for r in rows]
    need(len(set(roles))==len(rows) and {'K6','T1','WF','a02'}<=set(roles))
    for r in rows:
        need(r['status'] in ('released','outstanding','running') and r['envelope'])
        need(type(r['cap']) is int and (r['cap']>0 or (r['status']=='released' and r['cap']==0)))
        if r['status']=='running':
            need(r['pid']>1 and r['tick']>0 and r.get('on_exit') in (None,'reserve','release'))

def platform_guard(root):
    import resource
    need(root.resolve(strict=True)==root and root.parent==Path('/home/thsxw'))
    need(Path(__file__).resolve()==root/'code/site_entry.py')
    need(os.getuid()==os.geteuid()==1000090 and socket.gethostname()=='newslab-server-241')
    need(sys.flags.isolated and sys.dont_write_bytecode and os.environ.get('CUDA_VISIBLE_DEVICES')=='')
    need(sys.executable==PY and sha(Path(PY).read_bytes())==PY_SHA)
    need(os.uname().machine=='x86_64' and sys.platform=='linux')
    os.umask(0o077)
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    c=ctypes.CDLL(None)
    need(c.prctl(4,0,0,0,0)==0 and c.syscall(444,0,0,1)>=4)
    os.nice(19-os.nice(0))
    need(os.nice(0)==19 and c.syscall(251,1,0,3<<13)==0 and c.syscall(252,1,0)>>13==3)
    for d in (root,root/'admin',root/'restricted'):
        st=d.stat()
        need(d.resolve(strict=True)==d and d.is_dir() and st.st_uid==os.getuid() and st.st_mode&0o077==0)

def isolate(files):
    """Same ABI and environment boundary as S5. No directory grants for research files."""
    c=ctypes.CDLL(None,use_errno=True)
    attr=(ctypes.c_uint64*2)((1<<15)-1,3)
    fd=c.syscall(444,ctypes.byref(attr),ctypes.sizeof(attr),0)
    need(fd>=0)
    def allow(path,bits):
        f=os.open(path,os.O_PATH|os.O_CLOEXEC)
        try:
            rule=(ctypes.c_uint32*3)(bits,0,f)
            need(c.syscall(445,fd,1,ctypes.byref(rule),0)==0)
        finally:os.close(f)
    try:
        for file in files:
            need(file.resolve(strict=True)==file and file.is_file())
            allow(file,4)
        allow(Path(sys.prefix)/'lib',12)
        allow(Path('/proc/self/status'),4)
        need(c.prctl(38,1,0,0,0)==0 and c.syscall(446,fd,0)==0)
    finally:os.close(fd)
    def audit(name,args):
        if name in ('socket.connect','socket.bind','os.fork','os.exec','subprocess.Popen','os.system',
                    'os.posix_spawn','os.forkpty'):raise PermissionError('S5 isolation')
    sys.addaudithook(audit)

def check_handles():
    # Spawn needs its private pipes, socketpair and resource tracker. No inherited data handles.
    for name in os.listdir('/proc/self/fd'):
        n=int(name)
        try:st=os.fstat(n)
        except OSError as exc:
            if exc.errno==9:continue
            raise
        # multiprocessing may reopen stdin on an extra descriptor.
        if n<3 or stat.S_ISCHR(st.st_mode):need(os.path.samefile('/proc/self/fd/'+name,os.devnull))
        else:need(stat.S_ISFIFO(st.st_mode) or stat.S_ISSOCK(st.st_mode))

@dataclass(frozen=True)
class Binding:
    root:Path
    grant:str
    package:str
    def release(self):
        r=parse(checked(self.root/'grant.json',self.grant))
        need(set(r)=={'root','ticket','scope'} and r['root']==str(self.root/'admin'))
        scope=r['scope']
        need(scope['package_sha256']==self.package and token(scope['owner_sha256']))
        attempt=r['ticket']['attempt']
        need(re.fullmatch(r'E9-[a-zA-Z0-9_.-]+',attempt) and self.root.name=='cl1330_ndp_s5_'+attempt)
        need(sha(pack(scope))==r['ticket']['context'])
        return r
    def verify(self,r):return self.release()==r
    def unused(self,attempt,context,root):
        r=self.release()
        return (r['ticket']['attempt']==attempt and r['ticket']['context']==context and
                root==self.root/'admin' and not any(root.iterdir()) and not any((self.root/'restricted').iterdir()))
    def files(self,scope):
        m=inventory(self.root/'code',self.package,scope['pins'])
        need(len(m)==98)
        return m
    def verify_package(self,scope):
        self.files(scope)
        return True
    def verify_worker(self,t,j,cpu):
        platform_guard(self.root)
        with open(os.devnull,'r+b',buffering=0) as f:
            need(f.fileno()>2)
            for n in (0,1,2):os.dup2(f.fileno(),n)
        r=self.release()
        need(r['ticket']==parse(pack(asdict(t))) and cpu in t.cpu_set and 0<=j<20)
        need(site_resources.boot()==r['scope']['resources']['boot'] and cpu in os.sched_getaffinity(0))
        os.sched_setaffinity(0,{cpu})
        return Bundle(self,t,j,cpu,self.files(r['scope']))

class Bundle:
    def __init__(self,b,t,j,cpu,files):
        self.binding,self.context,self.t,self.j,self.cpu=b,t.context,t,j,cpu
        self.code=code=b.root/'code'
        self.files=files
        self.opened=False
        self.source_sha=SOURCE
        self.source_bytes=checked(code/'s5_source_pins.json',SOURCE)
        self.reader_code=parse(checked(code/'code.json',files['code.json']))
        need(parse((code/ENTRY/'ledger_refs.json').read_bytes())==parse(self.source_bytes)['ledgers'])
        import torch,torch._dynamo
        torch.set_num_threads(1)
        torch.set_num_interop_threads(1)
        sys.path[:0]=[str(code),str(code/ENTRY)]
        import main,adapter_r3,policies,projected
        import k6_projection_r2,k6_directed_pc,paper1309,paper_routes23,paper29,tables29
        from retained107 import engine,binding5,independent5,s5_controls_pc
        for m in (main,adapter_r3,policies,projected,k6_projection_r2,k6_directed_pc,
                  paper1309,paper_routes23,paper29,tables29,engine,binding5,independent5,s5_controls_pc):
            need(Path(m.__file__).resolve().relative_to(code).as_posix() in files)
        need(main.code()==self.reader_code)
        self.main,self.boundary,self.engine=main,adapter_r3,engine
        policies.core.Config=functools.partial(policies.core.Config,threads=1)
        kernel=main.r.fit.__globals__['cl298_core']
        need(kernel is main.r.cl298_core is sys.modules['cl298_core'])
        need(kernel.score_ext.__globals__ is kernel.rss_check.__globals__ is vars(kernel))
        need(kernel.score_ext.__globals__['rss_check'] is kernel.rss_check and kernel.RSS_LIMIT_GB==12)
        kernel.RSS_LIMIT_GB=t.worker_bytes/2**30
        need(kernel.rss_check.__globals__['RSS_LIMIT_GB']*2**30==t.worker_bytes)
        projected.PJ.wording()
        check_handles()
    def single_thread_cpu_only(self):
        import torch
        return (os.sched_getaffinity(0)=={self.cpu} and torch.get_num_threads()==torch.get_num_interop_threads()==1
                and not torch.cuda.is_initialized() and len(os.listdir('/proc/self/task'))==1)
    def peak_bytes(self):
        import resource
        return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss*1024
    def isolate_exactly(self,paths):
        need(not self.opened and paths==inputs(self.source_bytes) and self.single_thread_cpu_only())
        root=self.binding.root
        used=root/'admin'/('used.json' if self.j==1 else 'b%02d.used.json'%self.j)
        u=parse(used.read_bytes())
        need((u['attempt'],u['context'],u['bucket'],u['cpu'],u['pid'])==
             (self.t.attempt,self.context,self.j,self.cpu,os.getpid()))
        if self.j==1:need(u['ticket']==parse(pack(asdict(self.t))))
        check_handles()
        self.log=exclusive(root/'admin'/('b%02d.stages.jsonl'%self.j))
        if self.j==0:
            self.sink=Sink(root/'restricted/E9.json',self.context,self.t.attempt,self.binding.package)
        isolate([self.code/p for p in (*self.files,'FILES.json')]+list(paths))
        self.opened=True
        need(self.main.code()==self.reader_code and self.main.r.cl298_core.rss_gb() is not None)
        return True
    def mark(self,j,g,stage,seed):
        need(self.opened and j==self.j==g[0] and seed in SEEDS and stage in ('fit_F0-29','fit_F0-36-weight6','policies'))
        rec=dict(at_ns=time.time_ns(),pid=os.getpid(),context=self.context,bucket=j,group=g,
                 stage=stage,seed=seed,cpu_ns=time.process_time_ns(),peak_bytes=self.peak_bytes())
        self.log.write(pack(rec)+b'\n')
        self.log.flush()
        os.fsync(self.log.fileno())
    def stage_private(self,rows,summary,proof):
        need(self.opened and self.j==0)
        return self.sink.receive(rows,summary,proof,self.engine.groups())

def run(root,grant_sha256,package_sha256):
    """Called only by the externally verified launch path with a fresh integrated grant."""
    import fcntl
    root=Path(root)
    platform_guard(root)
    b=Binding(root,token(grant_sha256),token(package_sha256))
    fd=os.open(root,os.O_DIRECTORY|os.O_CLOEXEC)
    try:
        fcntl.flock(fd,fcntl.LOCK_EX|fcntl.LOCK_NB)
        r=b.release()
        s=r['scope']
        b.verify_package(s)
        from parent import run as schedule,Ticket
        from admission import Admission
        from bridge import Provider
        t=Ticket(**dict(r['ticket'],cpu_set=tuple(r['ticket']['cpu_set'])))
        policy(t,s['resources'])
        need(t.first_pin==first_pin(root/'code',t.context))
        site=Admission(b,site_resources.Resources(root/'admin',t,s['resources']),r)
        return schedule(t,root/'admin',site,Provider(b))
    finally:os.close(fd)
