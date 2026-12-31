"""Original-custody P12 DenseTNT B. No signing or service fallback. No real outcome input."""
from hashlib import sha256
import json
from pathlib import Path
import os
import stat
import sys
import time
import re

D=Path(__file__).resolve().parent
BASE=D.parent
M=BASE/'joint_n'/'fit_r3'
B=BASE/'ready_n'
PROGRAM=D/'launch_dense.py'
CONTROL=D/'CONTROL.json'
SLOT=D/'once'
U=1<<30
CPUS=(10,11,12,13,14,15)
PROFILE='64502af06a3b99bc44bfc726d2e38f93b2d64acf41fdb40c604d70f615da294c'
PENDING=32*U
HOST=8*U
HEAP=6*U
DRAW=7*U
SLACK=2*U
WALL=86400*10**9
FLOOR=16029416030
INPUT_LIMIT=PENDING-SLACK-HEAP-DRAW-FLOOR
THREADS=('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS',
         'NUMEXPR_NUM_THREADS','BLIS_NUM_THREADS','VECLIB_MAXIMUM_THREADS')
SEEDS=('20261006','20261007','20261008')
ROLES=('native','cache','features')+tuple(s+'.'+tail for s in SEEDS for tail in ('manifest','index','stream'))
REQUIRED=(5858,3247,30,'registered-before-filter','all-simulated-valid')
BATCH='ccfdb0a3f9a2d74725bbde7d53de4e6b7e9b36803faa1e973281b6503f885e34'
METER='c352e1d4fc09af52ebdb8d0cc63f96442936a566370cc381e90d427207485f4c'
BASIS='5c086cc87c44bd2f3565d2e72f42168cce188c3df219d601d607f4b884015664'
SOURCE='185b2606d8b8a170a5731f3463d69a58c84a0700e3a94e263124ad4dc61026c4'
FIRST='DenseTNT-CL1330-T1-a01'
OP='P12-DenseTNT-B-F0-29'
sha=lambda b:sha256(b).hexdigest()

def demand(test,key):
    if not test: raise ValueError(key)

def positive(v,zero=False):
    return type(v) is int and v>=int(not zero)

def pin(v):
    return type(v) is str and re.fullmatch('[a-f0-9]{64}',v) is not None and v!='0'*64

def raw(value):
    return json.dumps(value,sort_keys=True,allow_nan=False,separators=(',',':')).encode('ascii')

def strict(b):
    v=json.loads(b)
    demand(type(v) is dict and raw(v)==b,'canonical')
    return v

def proposal(r,b,c):
    """Built inside read. c is the checked original closure, never a product.
    Proof selection is fixed by the independently released software and recipe.
    """
    a=r.contract()
    demand((a.TAG,a.NWIN,a.LIVE,a.SEEDS,tuple(a.FIXED),b.TRACE)==
           (FIRST,REQUIRED[0],REQUIRED[1],SEEDS,ROLES,SOURCE),'registered')
    expected=r.core.member_pins(c,a)
    proofs={**b.PROOF,**r.core.b4_sources(c,a)}
    demand(tuple(proofs)==ROLES and all(pin(v) for v in proofs.values()),'origin')
    v=dict(operation=OP,first=FIRST,close=a.CLOSE_IDENT,isolation='no-label-no-provider',
           schemas={k:n.split() for k,n in b.SCHEMA.items()},view=b.recipe(r,a),
           members={k:dict(disposition='independent-unlabelled',content=expected[k],
                           proof=proofs[k]) for k in ROLES})
    r.core.scope(c,a,v)
    b.source_check(r,a,v)
    return v,tuple((k,expected[k],proofs[k]) for k in ROLES)

def capacity(c):
    """Available and spare CPU/tasks are the scheduler's lower bounds prior to this allocation.
    Only non-reflected bytes are additional. A still-held peer has its own distinct row.
    """
    keys='available commitments cores tasks threads scratch quota free_bytes inodes free_inodes allocated_bytes wall_ns'
    demand(type(c) is dict and set(c)==set(keys.split()),'resources')
    demand(all(positive(c[k]) for k in c if k!='commitments'),'measurement')
    demand(c['allocated_bytes']==PENDING and c['wall_ns']==WALL,'budget')
    demand(c['cores']==len(CPUS)*1000000 and c['tasks']==c['threads']==16,'cpu-tasks')
    demand(c['free_inodes']>=c['inodes']>=8 and min(c['quota'],c['free_bytes'])>=c['scratch']>=1048576,'disk')
    seen=set()
    growth=0
    demand(type(c['commitments']) is list,'growth')
    for triple in c['commitments']:
        demand(type(triple) is list and len(triple)==3,'growth')
        tag,upper,charged=triple
        demand(pin(tag) and tag not in seen and positive(upper) and positive(charged,True),'growth')
        growth+=max(0,upper-charged)
        seen.add(tag)
    demand(c['available']>=PENDING+HOST+growth,'memory')
    return growth

def validate(o,digest,now,program,python):
    demand(type(o) is dict and pin(digest) and sha(raw(o))==digest,'outer-pin')
    fields='task method axis source batch meter basis grant generation entry interpreter cpu admitted_ns expires_ns resources'
    demand(set(o)==set(fields.split()) and o['task']==OP and o['method']=='P12/same-batch/29N/1','task')
    demand(o['axis']==list(REQUIRED) and all(type(n) is int for n in o['axis'][:3]),'axis')
    demand((o['source'],o['batch'],o['meter'],o['basis'],o['entry'],o['interpreter'])==
           (SOURCE,BATCH,METER,BASIS,program,python) and all(pin(o[k]) for k in
           ('entry','interpreter','grant','generation')),'binding')
    demand(positive(o['cpu'],True) and o['cpu']==CPUS[0] and positive(o['admitted_ns']) and positive(o['expires_ns']) and
           o['admitted_ns']<=now and now+WALL<=o['expires_ns'],'time')
    return capacity(o['resources'])

def room(o,scope,sizes,affinity):
    c=o['resources']
    demand(tuple(k for k,v in sizes)==ROLES and all(positive(v) for k,v in sizes),'member-sizes')
    demand(all(v==9676711982 for k,v in sizes if k.endswith('.stream')),'wire')
    extra=sum(v for k,v in sizes if not k.endswith('.stream'))
    demand(extra<=INPUT_LIMIT,'working-set')
    return dict(scope=scope,cpus=CPUS,active_cpus=affinity,available=c['available'],
        growth=capacity(c),margin=HOST+SLACK,process_cap=PENDING-SLACK,
        heap_and_stack=HEAP,fit_and_draws=DRAW,scratch=c['scratch'],quota=c['quota'],
        free_bytes=c['free_bytes'],inodes=c['inodes'],free_inodes=c['free_inodes'],
        wall_ns=WALL,expires_ns=o['expires_ns'],generation=o['generation'],verified=True)

def protected(p,folder=False):
    st=p.lstat()
    demand(p.is_absolute() and p.resolve(strict=True)==p and st.st_uid==os.geteuid() and
           ((stat.S_ISDIR(st.st_mode) and stat.S_IMODE(st.st_mode)==0o700) if folder else
            (stat.S_ISREG(st.st_mode) and st.st_nlink==1 and stat.S_IMODE(st.st_mode)==0o600 and
             0<st.st_size<=1048576)),'private')
    return st

def get(p):
    before=protected(p)
    fd=os.open(p,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK)
    with os.fdopen(fd,'rb') as f:
        demand(os.path.samestat(before,os.fstat(fd)),'identity')
        b=f.read(1048577)
        demand(len(b)==before.st_size and os.path.samestat(before,protected(p)),'identity')
    return strict(b)

def put(name,v):
    protected(SLOT,True)
    b=raw(v)
    demand(0<len(b)<1048576,'marker')
    fd=os.open(SLOT/name,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600)
    with os.fdopen(fd,'wb') as f:
        demand(f.write(b)==len(b),'write')
        f.flush()
        os.fsync(fd)
    return True

def load():
    for p,h in ((B/'batch_n.py',BATCH),(M/'meter_r3.py',METER),(M/'basis.json',BASIS)):
        demand(p.resolve()==p and sha(p.read_bytes())==h,'loader')
    sys.path[:0]=[str(B),str(M)]
    import batch_n, meter_r3
    demand(Path(batch_n.__file__).resolve()==B/'batch_n.py' and
           Path(meter_r3.__file__).resolve()==M/'meter_r3.py','modules')
    return batch_n,meter_r3

def ticket(digest):
    import pwd,socket,resource
    demand(sys.platform=='linux' and __debug__ and sys.flags.isolated and sys.dont_write_bytecode
        and socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==1000090
        and pwd.getpwuid(os.getuid()).pw_name=='thsxw' and resource.getrlimit(resource.RLIMIT_CORE)[0]==0,
        'original-holder')
    demand(all(os.environ.get(n)=='1' for n in THREADS) and os.environ.get('CUDA_VISIBLE_DEVICES')==''
           and os.environ.get('NVIDIA_VISIBLE_DEVICES')=='void','cpu')
    protected(D,True)
    o=get(CONTROL)
    validate(o,digest,time.time_ns(),sha(PROGRAM.read_bytes()),sha(Path(sys.executable).read_bytes()))
    demand(set(CPUS)<=os.sched_getaffinity(0),'affinity')
    os.sched_setaffinity(0,set(CPUS))
    demand(os.sched_getaffinity(0)==set(CPUS),'affinity')
    v=os.statvfs(D)
    demand(v.f_bavail*v.f_frsize>=o['resources']['scratch'] and
           v.f_favail>=o['resources']['inodes'],'current-disk')
    return o

class Trace:
    """Independent CPython audit events in the only worker after software loading.
    Data open by the two original functions only. Audit does not attest native libraries.
    """
    def __init__(self,r):
        self.r=r
        self.events=[]
        self.bad=False
        self.done=False
    def accept(self,code,loc,path,flags,proc=False,api=os):
        if type(path) is int:
            return # wrapping an already open descriptor
        if path==os.devnull: return
        demand(type(path) in (str,bytes),'path')
        name=os.fsdecode(path)
        readable=not (flags & (api.O_WRONLY|api.O_RDWR|api.O_CREAT|api.O_TRUNC|api.O_APPEND))
        if proc and readable and re.fullmatch(r'/proc/(?:self|[0-9]+)/(?:stat|statm|status)|/proc/stat',name):
            return
        if code is put.__code__:
            demand(name in (str(SLOT/'opened'),str(SLOT/'returned'),str(SLOT/'failed')) and
                   flags&api.O_EXCL and flags&api.O_CREAT,'marker-role')
            return
        demand(not self.done and readable and flags&api.O_NOFOLLOW,'open-mode')
        if code is self.r.a.admin_bytes.__code__:
            demand(not self.events and loc['role']=='close' and name==str(self.r.a.CLOSE),'close-role')
            self.events.append('close')
            return
        demand(code is self.r._fetch.__code__ and 1<=len(self.events)<=len(ROLES),'unlisted')
        k=ROLES[len(self.events)-1]
        p=self.r.a.FIXED[k]
        demand(loc['role']==k and loc['p']==p,'role-order')
        if flags&api.O_DIRECTORY:
            demand(name in p.parts[:-1],'directory')
            return
        demand(name==p.name,'role-file')
        self.events.append(k)
    def hook(self,event,args):
        try:
            if event=='dense.guard.ready': self.active=True
            if event=='open':
                frame=sys._getframe(1)
                name=frame.f_globals.get('__name__','')
                # psutil uses a python file wrapper in its own modules.
                self.accept(frame.f_code,frame.f_locals,args[0],args[2],name.startswith('psutil.'))
            elif event in ('os.listdir','os.scandir'):
                demand(os.fsdecode(args[0]) in ('/proc','/proc/'),'enumeration')
            elif event in ('os.system','os.fork','os.forkpty','os.posix_spawn','os.exec','subprocess.Popen',
                           'socket.__new__','socket.connect','os.remove','os.rename','os.rmdir','os.mkdir',
                           'os.kill','ctypes.dlopen','os.chmod','os.chown'):
                raise ValueError('not-admitted')
        except BaseException:
            self.bad=True
            raise
    def closed(self):
        return not self.bad and self.events==['close',*ROLES]

class Keeper:
    def __init__(self,o,b,parent):
        self.o,self.b,self.parent=o,b,parent
        self.lease=sha(raw(o))
        self.complete=False
        self.failure_seen=False
        self.observer=None
        self.bound=None
    def attach_observer(self):
        demand(self.observer is None,'guard-once')
        self.r=sys.modules['read_joint']
        self.observer=Trace(self.r)
        sys.addaudithook(self.observer.hook)
        sys.audit('dense.guard.ready')
        demand(getattr(self.observer,'active',False) is True,'hook')
        return True
    def live(self):
        return (os.getppid()==self.parent['pid'] and self.parent['lease']==self.lease and
                self.parent['generation']==self.o['generation'] and
                time.time_ns()<self.o['expires_ns'] and time.monotonic_ns()-self.parent['start']<WALL and
                os.sched_getaffinity(0)==set(CPUS))
    def admit(self,tag,close,roles):
        r=self.r
        demand(len(self.jobs)==len(CPUS) and all(j.poll() is None for j in self.jobs),'team-alive')
        demand(self.bound is None and self.live() and self.observer.events==[] and
               (tag,close,roles)==(FIRST,r.a.CLOSE_IDENT,ROLES),'admission')
        # The exact B4 selector and public static proof identities are authorized by
        # the reviewed launch and batch digests. No product contributes to approval.
        blob=r.a.admin_bytes('close')
        c=r.a.close_record(blob)
        scope,self.expected=proposal(r,self.b,c)
        document=raw(scope)
        self.bound=sha(document)
        return blob,document,self.bound
    def current(self,h):
        return self.live() and h==self.bound and pin(h) and not self.observer.bad
    def confirm(self,h,triples):
        return self.current(h) and triples==self.expected and self.observer.events==['close']
    def room(self,h,sizes):
        demand(self.current(h),'live')
        self.sizes=sizes
        return room(self.o,h,sizes,tuple(sorted(os.sched_getaffinity(0))))
    def locked(self,g,h):
        return g==self.o['generation'] and self.current(h)
    def reconcile(self,h,seen):
        demand(self.current(h) and self.observer.closed() and not self.observer.done and
               tuple((k,v[5]) for k,v in seen)==self.sizes,'independent-open-audit')
        self.observer.done=True
        # These administrative records carry no file names or per-window IDs.
        return put('opened',dict(lease=self.lease,roles=12,administrative=1,provider=0,
                                 extras=sum(v for k,v in self.sizes if not k.endswith('.stream'))))
    def failed(self,phase='read'):
        # The inner reader has priority over the surrounding workload handler.
        if self.failure_seen:return
        self.failure_seen=True
        category='unknown'
        try:
            error=sys.exc_info()[1]
            category=_error_group(error)
            if phase=='workload' and category=='unknown':
                for kind,tag in _WORK_ERRORS:
                    if isinstance(error,kind):
                        category=tag
                        break
                if (category=='value' and type(error) is ValueError and
                        len(error.args)==1 and type(error.args[0]) is str):
                    category=_FIT_CODES.get(error.args[0],category)
            tb=sys.exc_info()[2] if phase=='read' else None
            while tb is not None:
                code=tb.tb_frame.f_code
                if code is self.r.a.metadata.__code__:phase='metadata'
                elif code is self.r.budget_joint.usable.__code__ or code is room.__code__:phase='budget'
                elif code is self.r._fetch.__code__:phase='fetch'
                elif code is self.b.derive.__code__:phase='axis'
                elif code is self.r.core.assemble.__code__:phase='assembly'
                elif code is self.r.core.shared_axis.__code__:phase='shared-axis'
                elif code is self.r.core.header.__code__:phase='headers'
                elif code is self.r.core.product.__code__:phase='product'
                elif code is self.b.drive.__code__:phase='read-setup'
                elif code is Keeper.reconcile.__code__:phase='open-audit'
                tb=tb.tb_next
            if self.observer.bad:category='guard'
        except BaseException:
            category='unknown'
        put('failed',dict(lease=self.lease,phase=phase,category=category))
    def finish_local(self,result):
        demand(self.current(self.bound) and self.observer.closed() and self.observer.done and not self.complete
               and tuple(result)==('AB','none','A','B'),'private-return')
        self.complete=True
        return True  # The same worker writes returned only after the six real exits.

def pair(root,child,digest,parent):
    demand(pin(digest) and root['lease']==child['lease']==digest and
           root['pid']==child['ppid']==parent and positive(child['pid']) and
           child['pid']!=parent and child['generation']==root['generation'],'parent-child')

def closing(root,claim,opened,returned,digest,pid,rc):
    pair(root,claim,digest,pid)
    demand(opened['lease']==digest and (opened['roles'],opened['administrative'],opened['provider'])==
           (12,1,0) and positive(opened['extras']) and opened['extras']<=INPUT_LIMIT,'audit')
    demand(returned==dict(lease=digest,pid=claim['pid'],private=True),'return')
    demand(type(rc) is int and rc==0,'exit')

class Parent:
    def __init__(self,o,digest):
        self.o,self.digest=o,digest
        self.waited=False
        self.stage_hint=None
        self.held=False
    def entry_for(self,name,meter,basis):
        demand((name,meter,basis)==('DenseTNT',METER,BASIS),'entry')
        return PROGRAM,self.o['entry']
    def authorized(self,entry,digest):
        return (entry==PROGRAM and digest==sha(PROGRAM.read_bytes()) and
                sha(raw(get(CONTROL)))==self.digest and time.time_ns()+WALL<=self.o['expires_ns'])
    def confined(self):
        return os.sched_getaffinity(0)==set(CPUS) and os.environ['CUDA_VISIBLE_DEVICES']==''
    def reserve_budget_once(self):
        # Creation is exclusive and irreversible for this assignment, even on failure.
        SLOT.mkdir(mode=0o700)
        self.held=True
        self.root=dict(pid=os.getpid(),lease=self.digest,generation=self.o['generation'],start=time.monotonic_ns())
        return put('start',self.root)
    def actual_exit(self,code,elapsed_ns):
        import resource
        u=resource.getrusage(resource.RUSAGE_CHILDREN)
        put('wait',dict(lease=self.digest,exit=code,elapsed_ns=elapsed_ns,
                        child_peak_kib=u.ru_maxrss,user_s=u.ru_utime,system_s=u.ru_stime))
        closing(self.root,get(SLOT/'claim'),get(SLOT/'opened'),get(SLOT/'returned'),
                self.digest,os.getpid(),code)
        demand(time.monotonic_ns()-self.root['start']<=WALL and time.time_ns()<=self.o['expires_ns'],
               'wall')
        self.waited=True
        return True
    def counters_unchanged(self):
        return self.waited and not (SLOT/'failed').exists() and sha(raw(get(CONTROL)))==self.digest
    def seal_admin(self,receipt):
        demand(self.waited,'exit')
        import resource
        outer_peak=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss*1024
        tree_peak=max(v['tree_peak_rss_bytes'] for v in receipt['stages'].values())
        demand(0<tree_peak and 0<outer_peak and outer_peak+tree_peak<=PENDING,'tree-budget')
        return put('administrative',receipt)
    def preserve_failure(self,receipt):
        # A missing returned marker can abort closing after the real wait.
        # Keep a bounded hint from the existing projection for the error stream.
        self.stage_hint=_stage_hint(receipt)
        if self.held: put('incomplete',dict(lease=self.digest))


_PHASES=('read','metadata','budget','fetch','axis','assembly','shared-axis','headers','product','read-setup','open-audit')
_STEPS=('read','project-and-draw')+tuple(
    world+'/'+part for world in ('AB','none','A','B')
    for part in ('generate','fit-combine','fixed','profile'))
_PHASES+=('workload',)+tuple(label+key for label in ('failed/','last-ok/') for key in _STEPS)
def _stage_hint(receipt):
    if type(receipt) is not dict or type(receipt.get('stages')) is not dict:return None
    rows=receipt['stages']
    # total is a summary, not a step. Never copy a wire key or an untrusted value.
    last=None
    for key in _STEPS:
        row=rows.get(key)
        if type(row) is not dict:break
        if row.get('status')=='failed':return 'failed/'+key
        if row.get('status')!='ok':break
        last='last-ok/'+key
    return last

_REASONS={
    'input-limit':('working-set','budget-ram'),
    'disk-limit':('budget-disk',),
    'affinity':('affinity',),
    'time':('budget-time','live','current','allocation'),
    'coverage':('coverage','axes','windows','expected-view','eligible','view-cover'),
    'axis':('independent-B4','B4-order-folds','order-sha','view-order-anchor'),
    'schema':('unregistered-column','native-schema','cache-schema','history-subfields','full-schema'),
    'identity':('private','regular-member','fixed-location','span','aliased-file','changed-size',
                'after-read','before-open','opened-identity','member-length','member-sizes','wire'),
    'guard':('unlisted','open-mode','role-order','role-file','directory','independent-open-audit',
             'enumeration','not-admitted','marker-role','open-audit'),
    'binding':('prefix-binding','independent-proof','member-bytes','axis-bytes','role-map','B1-origin','B4-provenance'),
    'scope':('original-close','scope-bytes','view-method','classification','forbidden-column')}
_WORK_ERRORS=((ValueError,'value'),(RuntimeError,'runtime'),(ArithmeticError,'arithmetic'),
              (AssertionError,'assertion'),(EOFError,'eof'))
# Fixed workload indications only. Unknown exceptions retain their class code.
_FIT_CODES={
    'dt-g01':'g01', 'dt-g02':'g02', 'dt-g03':'g03', 'dt-g04':'g04', 'dt-g05':'g05',
    'target-axis':'t01','simulation':'t02','training-support':'t03','menu-selection':'t04',
    'sequence':'p01','fold':'p02','split':'p03','F0-29':'p04','cal':'p05',
    'gate':'p06','move':'p07','donor':'p08','reverse':'p09','reverse-none':'p10',
    'reverse-row':'p11','reverse-move':'p12','params':'p13','physical':'p14',
    'own-row':'p15','no-pool':'p16','recipient':'p17','executed-position':'p18',
    'executed-move':'p19','short':'p20','extra':'p21','cell':'p22','speed':'p23',
    'scale':'s01','bandwidth':'s02','validation loss':'s03','prediction':'s04',
    'student-fold':'s05','same-student':'s06','train':'w01','mm':'w02',
    'five':'w03','coefficients':'w04','frames':'w05','F':'w06',
    'held-identity':'r01','absent-not-still':'r02','same-menu':'r03',
    'two-W-fields':'r04','repeat':'r05','support':'r06','T1-teacher':'r07',
    'three-seeds':'b01','three-support':'b02','link':'b03','target':'b04',
    'menu':'b05','winner':'b06','score':'b07','executed':'b08','speed-pair':'b09',
    'errors':'b10'}
_CATEGORIES=tuple(_FIT_CODES.values())+tuple(_REASONS)+('memory','os','structure','unknown')+tuple(tag for _,tag in _WORK_ERRORS)

def _error_group(e):
    if type(e) is ValueError and len(e.args)==1 and type(e.args[0]) is str:
        for tag,labels in _REASONS.items():
            if e.args[0] in labels:return tag
    if isinstance(e,MemoryError):return 'memory'
    if isinstance(e,OSError):return 'os'
    if isinstance(e,(KeyError,IndexError,TypeError)):return 'structure'
    return 'unknown'

def _failure_notice(parent):
    # Only the current, exclusive parent's own failure marker is eligible.
    if not parent.held:return {'phase':'supervisor','category':'unclaimed'}
    try:
        mark=get(SLOT/'failed')
        if (type(mark) is dict and set(mark)=={'phase','category','lease'} and
            mark['lease']==parent.digest and type(mark['phase']) is str and
            type(mark['category']) is str and mark['phase'] in _PHASES and
            mark['category'] in _CATEGORIES):
            phase=mark['phase']
            if phase=='workload' and parent.stage_hint is not None:phase=parent.stage_hint
            return dict(phase=phase,category=mark['category'])
    except BaseException:
        pass
    if parent.stage_hint is not None:
        return dict(phase=parent.stage_hint,category='unknown')
    return {'phase':'supervisor','category':'unverified'}

def numeric_part(argv):
    # Only the six direct children of the admission process get a single duplex fd.
    from multiprocessing.connection import Connection
    import pwd,socket
    parent,number,fd=(int(x) for x in argv[1:])
    demand(parent>1 and os.getppid()==parent and 0<=number<len(CPUS) and
           fd>=3 and stat.S_ISSOCK(os.fstat(fd).st_mode),'channel')
    demand(os.getuid()==os.geteuid()==1000090 and pwd.getpwuid(os.getuid()).pw_name=='thsxw'
           and socket.gethostname()=='newslab-server-241' and sys.platform=='linux','owner')
    demand(os.environ.get('CUDA_VISIBLE_DEVICES')=='' and os.environ.get('NVIDIA_VISIBLE_DEVICES')=='void'
           and all(os.environ.get(k)=='1' for k in THREADS),'cpu')
    demand(os.sched_getaffinity(0)==set(CPUS),'team-affinity')
    cpu=CPUS[number]
    os.sched_setaffinity(0,{cpu})
    home=D.parents[3]/'cl1329_keyan11/primary_29a/p12_29h'
    boot=home/'r4'/'entry_h.py'
    demand(boot.resolve()==boot and sha(boot.read_bytes())==PROFILE,'profile')
    sys.path.insert(0,str(boot.parent))
    import entry_h,parts_30p,numpy.ma,numpy.random
    demand(Path(entry_h.__file__)==boot and Path(parts_30p.__file__)==home/'parts_30p.py' and
           entry_h.paired_h.worker is parts_30p.worker and entry_h.paired_h.TEAM_SIZE==len(CPUS),'kernel')
    ch=Connection(fd)
    # No file, socket creation, peer launch or process signal in the numerical phase.
    denied=[]
    def guard(event,args):
        if event=='dense.part.ready':
            denied.append(False)
        elif event in ('open','os.listdir','os.scandir','os.system','os.fork','os.forkpty',
                       'os.posix_spawn','os.exec','subprocess.Popen','socket.__new__','socket.connect',
                       'os.remove','os.rename','os.rmdir','os.mkdir','os.kill','ctypes.dlopen',
                       'os.chmod','os.chown','os.link','os.symlink','os.truncate','os.chdir'):
            denied.append(True)
            raise ValueError('part-access')
    sys.addaudithook(guard)
    sys.audit('dense.part.ready')
    demand(denied==[False] and os.getppid()==parent and os.sched_getaffinity(0)=={cpu},'part-admission')
    parts_30p.worker(ch)
    demand(ch.closed and denied==[False] and os.getppid()==parent and os.sched_getaffinity(0)=={cpu},'part-exit')
    return 0

def team_batch(keeper,b,mt):
    # A single bounded setup in the existing meter process, before business admission.
    from multiprocessing import Pipe
    from subprocess import Popen,DEVNULL
    demand(keeper.observer is None and keeper.bound is None and keeper.live(),'one-team')
    peers=[]
    jobs=[]
    exits=[]
    try:
        for i in range(len(CPUS)):
            left,right=Pipe(duplex=True)
            peers.append(left)
            try:
                fd=right.fileno()
                job=Popen([sys.executable,'-IB','-X','utf8',str(PROGRAM),'--p12-part',str(os.getpid()),
                           str(i),str(fd)],stdin=DEVNULL,stdout=DEVNULL,stderr=DEVNULL,close_fds=True,
                          pass_fds=(fd,),shell=False)
                jobs.append(job)
            finally:
                right.close()
        keeper.jobs=tuple(jobs)
        rc=b.worker(keeper,mt,channels=tuple(peers),worker_pids=tuple(j.pid for j in jobs))
    finally:
        # attached sends a normal end marker. EOF on partial setup or failure.
        for c in peers:c.close()
        for j in jobs:exits.append(j.wait())
    demand(rc==0 and exits==[0]*len(CPUS) and keeper.complete and keeper.observer.closed() and
           keeper.observer.done and keeper.live(),'team-exit')
    demand(put('returned',dict(lease=keeper.lease,pid=os.getpid(),private=True)),'return')
    return 0

def main(argv):
    from resource import getrlimit,RLIMIT_CORE
    demand(sys.flags.isolated and __debug__ and sys.dont_write_bytecode and
           getrlimit(RLIMIT_CORE)[0]==0 and Path(sys.argv[0])==PROGRAM,'boot')
    os.umask(0o077)
    if len(argv)==4 and argv[0]=='--p12-part':
        return numeric_part(argv)
    if len(argv)==2 and argv[0]=='--supervise' and pin(argv[1]):
        o=ticket(argv[1])
        b,mt=load()
        parent=Parent(o,argv[1])
        try:
            receipt=mt.supervise(parent)
        except BaseException:
            try:
                sys.stderr.buffer.write(raw(_failure_notice(parent))+b'\n')
                sys.stderr.buffer.flush()
            except BaseException:
                pass
            raise
        sys.stdout.buffer.write(raw(receipt)+b'\n')
        return 0
    demand(argv==['--p12-meter-worker','DenseTNT'],'argv')
    protected(D,True)
    protected(SLOT,True)
    parent=get(SLOT/'start')
    demand(parent['pid']==os.getppid(),'parent')
    o=ticket(parent['lease'])
    claim=dict(pid=os.getpid(),ppid=os.getppid(),lease=parent['lease'],generation=o['generation'])
    pair(parent,claim,parent['lease'],os.getppid())
    put('claim',claim)
    b,mt=load()
    keeper=Keeper(o,b,parent)
    return team_batch(keeper,b,mt)

if __name__=='__main__':
    try:
        status=main(sys.argv[1:])
    except BaseException:
        status=1
    sys.exit(status)
