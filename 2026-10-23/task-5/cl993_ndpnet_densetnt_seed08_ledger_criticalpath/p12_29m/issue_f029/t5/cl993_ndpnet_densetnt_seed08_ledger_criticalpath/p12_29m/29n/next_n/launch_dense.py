"""P12 DenseTNT B. Production requires the original holder and its inherited handles."""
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
PROFILE='a946a57367f14263ff8c672d2ac843c4bcf5f3f32a40698bf8391b9c13b31f59'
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
REQUIRED=(5858,3247,30,'registered-before-filter','same-batch')
OUTPUTS={'windows':'windows.json','summary':'summary.json','access':'access.jsonl'}
INPUT_ROLES=('release',)+tuple(s+'.'+t for s in SEEDS for t in ('seed','rows'))
PROVIDER=D.parents[3]/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/tree/provider24.py'
PROVIDER_SHA='17f514aac952e014e839c6f8a369f9f0e529fa3d2f6df8ea220cec8c0a9f4709'
BATCH='3e95565e9065f7a3e20389b899bfbb6d4f3f56dfb1c7cce294d149ba9df0c8b4'
METER='9be5f08bf73aa1a668ae408947c64c5172b3d2d6131c749d187bf73005693655'
BASIS='46ab062c7e1e75d960f12c7eea21124eed948896b0d87f0f8387c802e70349bd'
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
    demand(c['free_inodes']>=c['inodes']>=8+len(OUTPUTS) and
           min(c['quota'],c['free_bytes'])>=c['scratch']>1048576,'disk')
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
    fields+=' inputs outputs'
    demand(set(o)==set(fields.split()) and o['task']==OP+'/mechanism'
           and o['method']=='P12/F0-29/retain/31F','task')
    inputs=o['inputs']
    demand(type(inputs) is dict and set(inputs)=={'release','first','binding','tol_mm'} and
           pin(inputs['release']) and pin(inputs['binding']) and o['outputs']==OUTPUTS and
           all(type(inputs[k]) is dict and set(inputs[k])==set(SEEDS) for k in ('first','tol_mm')) and
           all(pin(h) for h in inputs['first'].values()) and len(set(inputs['first'].values()))==3 and
           all(type(t) in (float,int) and 0<=t<float('inf') for t in inputs['tol_mm'].values()),
           'retained-scope')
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
    B4 member audit precedes individually pinned target reads. No native library attestation.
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
        if self.done and code is self.provider.bound_bytes.__code__:
            demand(self.expected_world is not None and self.expected_world==(loc['p'],loc['h'])
                   and name==str(loc['p']) and readable and flags&api.O_NOFOLLOW
                   and not flags&api.O_DIRECTORY,'world-open')
            self.expected_world=None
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
        self.axis_inputs=None
        self.target_count=0
    def hold_axis(self,order,folds,native,cache):
        demand(self.current(self.bound) and self.axis_inputs is None and not self.observer.done,
               'axis-state')
        self.axis_inputs=(dict(order_sha=order,folds=folds),native,cache)
    def attach_observer(self):
        demand(self.observer is None,'guard-once')
        self.r=sys.modules['read_joint']
        self.observer=Trace(self.r)
        self.observer.provider=self.provider
        self.observer.expected_world=None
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
        self.record('opened',stage='B4',roles=self.observer.events,scope=h,
                    members={k:digest for k,digest,_ in self.expected})
        self.observer.done=True
        # These administrative records carry no file names or per-window IDs.
        return put('opened',dict(lease=self.lease,stage='B4',roles=12,administrative=1,provider=0,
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
    demand(opened['lease']==digest and opened['stage']=='B4' and (opened['roles'],opened['administrative'],opened['provider'])==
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
        if type(code) is not int or code!=0:
            put('incomplete',dict(lease=self.digest))
            return False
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

def team_batch(keeper,*,retained):
    """The owner supplies separate window and summary sinks. Return only the summary receipt."""
    b,mt=keeper.b,keeper.meter
    demand(keeper.live() and retained is not None and callable(retained.write_protected)
           and callable(retained.read_protected),'retained-owner')
    write_summary=retained.write_summary
    demand(callable(write_summary) and write_summary is not retained.write_protected,
           'summary-writer')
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
        pids=tuple(j.pid for j in jobs)
        reports=b.retained_worker(keeper,mt,channels=tuple(peers),worker_pids=pids,
                                      acquire=acquire,
                                      write_protected=retained.write_protected,
                                      read_protected=retained.read_protected)
    finally:
        # attached sends a normal end marker. EOF on partial setup or failure.
        for c in peers:c.close()
        for j in jobs:exits.append(j.wait())
    demand(exits==[0]*len(CPUS) and keeper.observer.closed() and keeper.observer.done
           and keeper.live(),'retained-team-exit')
    # Reuse the exact packet module authenticated during this batch's load.
    packet_fields_j=sys.modules['job29r2'].pkt
    return packet_fields_j.receive_summary(reports,write_summary)

def _admission(digest,grant,generation):
    """Only the original holder passes these three independently admitted pins."""
    o=ticket(digest)
    demand((grant,generation)==(o['grant'],o['generation']),'holder-generation')
    return o


def accept_parent(digest,*,grant,generation):
    """Called once by the existing holder parent, before its own worker dispatch."""
    o=_admission(digest,grant,generation)
    parent=Parent(o,digest)
    demand(parent.authorized(PROGRAM,o['entry']) and parent.confined(),'authority')
    demand(parent.reserve_budget_once(),'slot')
    return parent


def _exclusive(stack,name):
    # Fixed roles in the new slot only. No path from a data provider or a command line.
    protected(SLOT,True)
    p=SLOT/name
    fd=os.open(p,os.O_RDWR|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW|os.O_CLOEXEC,0o600)
    f=stack.enter_context(os.fdopen(fd,'w+b'))
    st=os.fstat(fd)
    demand(stat.S_ISREG(st.st_mode) and st.st_uid==os.geteuid() and st.st_nlink==1 and
           stat.S_IMODE(st.st_mode)==0o600 and st.st_size==0 and os.path.samestat(st,p.lstat()),
           'output-identity')
    return f


def _write(f,data):
    demand(f.write(data)==len(data),'protected-write')
    f.flush()
    os.fsync(f.fileno())


def _encode_windows(payload):
    # Float NaNs for absent QR cells, numeric dtypes and shapes must survive round trip.
    np=sys.modules['numpy']
    demand(len(payload)==len(SEEDS),'window-seeds')
    rows=[]
    for seed,part in zip(SEEDS,payload,strict=True):
        demand(part['seed']==int(seed) and set(part)==
               {'seed','axis','rows','qr','gate_sources','choices'},'projection')
        qr={'window_id':list(part['qr']['window_id'])}
        for name,x in part['qr'].items():
            if name=='window_id':continue
            a=np.asarray(x)
            demand(a.dtype.kind in 'biuf' and a.shape==(len(part['axis']),),'qr-array')
            qr[name]=[a.dtype.str,a.tobytes().hex()]
        rows.append(dict(part,qr=qr))
    return raw(dict(domain='WOMD',model='DenseTNT',seeds=rows))


def _decode_windows(data):
    np=sys.modules['numpy']
    doc=strict(data)
    demand((doc['domain'],doc['model'])==('WOMD','DenseTNT'),'window-domain')
    rows=doc['seeds']
    for part in rows:
        qr=part['qr']
        for name in qr:
            if name=='window_id':continue
            kind,hex_data=qr[name]
            dt=np.dtype(kind)
            demand(dt.kind in 'biuf','qr-dtype')
            qr[name]=np.frombuffer(bytes.fromhex(hex_data),dtype=dt)
    return tuple(rows)


def run_accepted(digest,*,grant,generation,input_fds):
    """Original admitted worker. acquire is the holder's one-shot same-batch transfer.
    The caller supplies no destination, simulator, command, pathname or substitute writer.
    """
    from contextlib import ExitStack
    from types import SimpleNamespace
    o=_admission(digest,grant,generation)
    protected(SLOT,True)
    root=get(SLOT/'start')
    claim=dict(lease=digest,generation=generation,ppid=os.getppid(),pid=os.getpid())
    pair(root,claim,digest,os.getppid())
    demand(tuple(input_fds)==INPUT_ROLES and positive(root['start']) and
           root['start']<=time.monotonic_ns()<root['start']+WALL,'holder-start')
    b,mt=load()
    keeper=Keeper(o,b,root)
    keeper.meter=mt
    demand(keeper.live() and put('claim',claim),'single-claim')
    with ExitStack() as stack:
        log=_exclusive(stack,OUTPUTS['access'])
        def record(event,**fields):
            _write(log,raw(dict(event=event,time_ns=time.time_ns(),lease=digest,**fields))+b'\n')
        record('accepted',program=o['entry'],generation=generation,grant=grant,
               inputs={k:v for k,v in o['inputs'].items() if k!='tol_mm'})
        phase='outputs'
        try:
            windows=_exclusive(stack,OUTPUTS['windows'])
            summary=_exclusive(stack,OUTPUTS['summary'])
            receipts={}
            def save(role,f,data):
                demand(keeper.current(keeper.bound) and keeper.observer.done and
                       keeper.observer.closed() and role not in receipts and f.tell()==0,'sink-state')
                demand(len(data)>0 and sum(x[0] for x in receipts.values())+len(data)
                       <=o['resources']['scratch']-1048576,'output-budget')
                _write(f,data)
                st=os.fstat(f.fileno())
                demand(os.path.samestat(st,(SLOT/OUTPUTS[role]).lstat()) and st.st_nlink==1
                       and stat.S_IMODE(st.st_mode)==0o600 and st.st_size==len(data),'output-identity')
                receipts[role]=(len(data),sha(data))
                record('write',role=role,receipt=receipts[role])
                return receipts[role]
            def write_protected(payload):
                return save('windows',windows,_encode_windows(payload))
            def read_protected(receipt):
                demand(keeper.current(keeper.bound) and receipt==receipts['windows'] and
                       'readback' not in receipts,'window-receipt')
                windows.seek(0)
                data=windows.read(receipt[0]+1)
                demand((len(data),sha(data))==receipt and os.path.samestat(
                    os.fstat(windows.fileno()),(SLOT/OUTPUTS['windows']).lstat()),'window-digest')
                decoded=_decode_windows(data)
                receipts['readback']=(0,receipt[1])
                record('readback',role='windows',digest=receipt[1])
                return decoded
            def write_summary(projection):
                demand('readback' in receipts and type(projection) is dict,'summary-order')
                return save('summary',summary,raw(projection))

            keeper.record=record
            phase='source'
            # Load only the signed original decoding functions, never Source.reserve.
            import importlib.util
            demand(PROVIDER.resolve()==PROVIDER,'provider-path')
            code=PROVIDER.read_bytes()
            demand(sha(code)==PROVIDER_SHA,'provider-version')
            spec=importlib.util.spec_from_file_location('dense_p12_provider24',PROVIDER)
            provider=importlib.util.module_from_spec(spec)
            exec(compile(code,str(PROVIDER),'exec'),provider.__dict__)
            demand(provider.RELEASE==o['inputs']['release'] and
                   provider.SEEDS==tuple(map(int,SEEDS)) and keeper.live(),'provider-scope')
            keeper.provider=provider
            keeper.input_fds=input_fds
            retained=SimpleNamespace(write_protected=write_protected,read_protected=read_protected,
                                     write_summary=write_summary)
            phase='workload'
            receipt=team_batch(keeper,retained=retained)
            demand(receipt==receipts['summary'] and keeper.current(keeper.bound) and
                   keeper.observer.closed() and keeper.observer.done,'protected-return')
            record('complete',roles=keeper.observer.events,windows=keeper.target_count,
                   scope=keeper.bound,summary=receipt)
            demand(put('returned',dict(lease=digest,pid=os.getpid(),private=True)),'return')
            return 0
        except BaseException:
            seen=keeper.observer.events if keeper.observer is not None else []
            record('failed',phase=phase,roles=seen,windows=keeper.target_count)
            keeper.failed('workload')
            return 1


def _handle(fd):
    # Only read-only handles supplied by the original holder. Never resolve a
    # pathname from argv, CONTROL, the transfer or the working directory.
    import fcntl
    st=os.fstat(fd)
    demand(fd>=3 and stat.S_ISREG(st.st_mode) and st.st_uid==os.geteuid() and
           stat.S_IMODE(st.st_mode) in (0o400,0o600) and st.st_nlink in (0,1) and
           fcntl.fcntl(fd,fcntl.F_GETFL) & (os.O_ACCMODE|os.O_PATH)==os.O_RDONLY,
           'held-input')
    os.set_inheritable(fd,False)
    return st.st_dev,st.st_ino,st.st_size,st.st_mtime_ns,st.st_ctime_ns


def _held_bytes(fd,limit):
    before=_handle(fd)
    n=before[2]
    demand(0<n<=limit,'input-size')
    data=os.pread(fd,n,0)
    demand(len(data)==n and _handle(fd)==before,'input-changed')
    return data


def _first_rows(fd,digest,keeper,role):
    """Consume the original actions.jsonl, bounding memory to a chunk and a row."""
    before=_handle(fd)
    keeper.record('input-open',role=role,digest=digest)
    check=sha256()
    offset=0
    tail=b''
    while offset<before[2]:
        demand(keeper.current(keeper.bound),'first-lease')
        block=os.pread(fd,min(1<<20,before[2]-offset),offset)
        demand(block,'first-short')
        offset+=len(block)
        check.update(block)
        lines=(tail+block).split(b'\n')
        tail=lines.pop()
        demand(len(tail)<=INPUT_LIMIT,'first-line')
        for line in lines:
            yield json.loads(line,object_pairs_hook=keeper.provider.unique)
    demand(not tail and _handle(fd)==before and check.hexdigest()==digest,'first-digest')
    keeper.record('input-verified',role=role,bytes=offset,digest=digest)


def _first_seed(keeper,proj,seed,meta,fd):
    import math
    import numpy as np
    cell=proj.cell
    n=len(cell.keys)
    gain={k:np.empty(n,dtype=np.float64) for k in ('S','CG','N6','C')}
    acted=np.empty(n,dtype=bool)
    reader=keeper.r.core.m.r9.r
    stream=_first_rows(fd,meta['rows'],keeper,seed+'.rows')
    for i,(row,r,frame) in enumerate(zip(stream,cell.records[0],proj.frames,strict=True)):
        index,_,_,slots,outside=frame
        demand((row['id'],row['index'],row['fold'])==(cell.keys[i],index,r.fold) and
               row['slots']==slots and row['outside']==outside and
               row['actions']==[list(k) for k in reader.menu(slots,outside,reader.MODELS['DenseTNT'])],
               'first-row')
        v=row['F0-29']
        c=v['C_eval']
        extra=v['other_totals']
        demand(all(type(x) in (float,int) and math.isfinite(x) for x in
                   (c,v['S'],v['N6'],v['W1'],v['W2'],v['W4'],extra['C|F0'],extra['CG|F0'])) and
               all(math.isclose(v[k],u,abs_tol=1e-9) for k,u in
                   (('W4',v['N6']-c),('W2',v['S']-v['N6']),('W1',v['S']-c))),'paired-arms')
        gain['S'][i]=v['W1']
        gain['N6'][i]=v['W4']
        gain['C'][i]=extra['C|F0']-c
        gain['CG'][i]=extra['CG|F0']-c
        action=v['S_action']
        demand(v['S_abstain'] is (action is None) and
               (action is None or (action in row['actions'] and action[0]=='R')),'first-S')
        acted[i]=action is not None
        demand(all(math.isfinite(a[i]) and (r.positions or a[i]==0.) for a in gain.values()),
               'first-support')
    for a in (*gain.values(),acted):
        a.setflags(write=False)
    return dict(model=cell.name,seed=int(seed),axis=cell.keys,gain_mm=gain,
                tol_mm=keeper.o['inputs']['tol_mm'][seed],gates={'stored':{'S':acted}})


def acquire(keeper,projected,profile):
    """Single P12 admission. T1 denotes evidence provenance only, never a permission."""
    import numpy as np
    proj,view=projected
    trace=keeper.observer
    demand(keeper.current(keeper.bound) and trace.done and trace.closed() and
           keeper.axis_inputs is not None and keeper.target_count==0 and
           proj.cell.name=='DenseTNT' and proj.cell.keys==view.axis and
           len(proj.frames)==len(view.axis)==REQUIRED[0],'same-batch')
    cfg,native,cache=keeper.axis_inputs
    keeper.axis_inputs=None
    fds=keeper.input_fds
    inputs=keeper.o['inputs']
    provider=keeper.provider
    def take(role,digest):
        demand(keeper.current(keeper.bound),'input-lease')
        keeper.record('input-open',role=role,digest=digest)
        data=_held_bytes(fds[role],INPUT_LIMIT)
        demand(sha(data)==digest,'input-digest')
        keeper.record('input-verified',role=role,bytes=len(data),digest=digest)
        return data
    # plan authenticates the same native/cache buffers as B4 and the original locator.
    plan=provider.plan(cfg,take('release',inputs['release']),native,cache)
    del native,cache
    for rec,key,anchor,frame in zip(plan,view.axis,view.pins,proj.frames,strict=True):
        ix,w,ego,pose,_,_=rec
        demand((ix,w)==(frame[0],key) and provider.ident([w,int(ego),20,list(pose)])==anchor,
               'original-anchor')
    ordered=sha(json.dumps(view.axis,ensure_ascii=False,separators=(',',':')).encode('utf8'))
    bootstrap=None
    prior={}
    for seed in SEEDS:
        meta=json.loads(take(seed+'.seed',inputs['first'][seed]),object_pairs_hook=provider.unique)
        demand(meta['scope']=='T1' and meta['model']=='DenseTNT' and meta['seed']==int(seed)
               and meta['binding']==inputs['binding'] and pin(meta['rows']) and
               meta['ordered_ids_sha256']==ordered and meta['fold_sha']==cfg['folds'] and
               all(w==key and ok is True for (w,ok),key in zip(meta['census'],view.axis,strict=True)),
               'first-provenance')
        boot=meta['bootstrap']
        demand(boot['seed']==20261115 and boot['shape']==[20000,len(view.axis)] and pin(boot['sha'])
               and (bootstrap is None or bootstrap==boot),'first-draws')
        bootstrap=boot
        prior[seed[-2:]]=_first_seed(keeper,proj,seed,meta,fds[seed+'.rows'])
        del meta
    # The original matrix digest covers all rows. Only its registered prefix is used.
    ids=profile.schedule(len(view.axis))
    ids.setflags(write=False)
    profile.schedule_ok(ids,len(view.axis))
    keeper.record('target-begin',release=provider.RELEASE,draws=sha(ids.tobytes()))
    bank=[]
    for rec,key,anchor,frame in zip(plan,view.axis,view.pins,proj.frames,strict=True):
        demand(keeper.current(keeper.bound) and trace.expected_world is None,'target-lease')
        trace.expected_world=rec[-2:]
        try:
            valid,gt=provider.read_world(rec)
            demand(trace.expected_world is None and valid.shape==(30,) and valid.dtype==bool and
                   valid.all() and gt is not None,'target-valid')
        finally:
            trace.expected_world=None
        _,origin,rot,_,_=frame
        # reader_r2.score_prepared local metres; F0-29 consumes millimetres.
        y=((gt-origin) @ rot)*1000.
        del gt
        demand(y.shape==(30,2) and y.dtype==np.float64 and np.isfinite(y).all(),'target-frame')
        y.setflags(write=False)
        bank.append((key,anchor,y))
        keeper.target_count+=1
    demand(keeper.current(keeper.bound) and keeper.target_count==len(view.axis),'target-complete')
    keeper.record('target-complete',windows=keeper.target_count)
    return tuple(bank),ids,prior


def _holder_call(mode,handles):
    """Original admission, locator release and the three signed seed/row pairs.
    The parent consumes only the admission. The worker consumes the data after claim.
    """
    import subprocess
    demand(len(handles)==8 and all(re.fullmatch('[0-9]+',h) for h in handles),'handle-list')
    fds=tuple(map(int,handles))
    demand(len({_handle(fd)[:2] for fd in fds})==8,'input-alias')
    auth=strict(_held_bytes(fds[0],1048576))
    demand(set(auth)=={'digest','grant','generation'} and all(pin(x) for x in auth.values()),
           'holder-admission')
    if mode=='--retained-worker':
        inputs=dict(zip(INPUT_ROLES,fds[1:],strict=True))
        return run_accepted(**auth,input_fds=inputs)
    demand(mode=='--retained-owner','owner-mode')
    parent=accept_parent(**auth)
    start=time.monotonic_ns()
    try:
        child=subprocess.run([sys.executable,'-IB','-X','utf8',str(PROGRAM),
                              '--retained-worker',*handles],pass_fds=fds,close_fds=True,
                             stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,
                             stderr=subprocess.DEVNULL,check=False)
    except OSError:
        parent.preserve_failure(None)
        raise
    ok=parent.actual_exit(child.returncode,time.monotonic_ns()-start)
    return 0 if ok and parent.counters_unchanged() else 1


def main(argv):
    from resource import getrlimit,RLIMIT_CORE
    demand(sys.flags.isolated and __debug__ and sys.dont_write_bytecode and
           getrlimit(RLIMIT_CORE)[0]==0 and Path(sys.argv[0])==PROGRAM,'boot')
    os.umask(0o077)
    if len(argv)==4 and argv[0]=='--p12-part':
        return numeric_part(argv)
    if len(argv)==9 and argv[0] in ('--retained-owner','--retained-worker'):
        return _holder_call(argv[0],argv[1:])
    # The former simulation commands cannot start a production read.
    raise ValueError('owner-only')

if __name__=='__main__':
    try:
        status=main(sys.argv[1:])
    except BaseException:
        status=1
    sys.exit(status)
