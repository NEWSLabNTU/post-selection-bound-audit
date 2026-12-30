nvidia-smi --help >/dev/null || exit 71
set -eu
umask 077
ulimit -c 0
export CUDA_VISIBLE_DEVICES=''
exec /usr/bin/python3 -I -B -S - <<'WF28_ONLY'
# Read-only, original account. No request-envelope, grant body, seals, streams or session logs.
import hashlib,json,math,os,re,signal,socket,stat,sys,time
from pathlib import Path
RUN='WF-MAIN-CL1313-a01'
SEEDS=(20261006,20261007,20261008)
CPU='WF_CPU_CL1328/state/'
RECORD=RUN+'.server23/'
R=RUN+'/'
PREFIX='WF_WOMD_28'
THREAD='01a27483-73bf-7a93-9cc9-e91ebdeb2a23'
# These software pins are materialized only from the approved installer, not current host bytes.
ARCHIVE='2d1aef969935640a03e150b1208ab5d3d77b53622ece70be260bba3e5a78d897'
MANIFEST='e16248750c11894729d1b994c28d33740bd8d8d74cf184a303a2435f2379687c'
TREE='a047d1a9b10086e995863a5cffd1b30859b88a29db51b70ced89a8ac8c11e759'
OWNER28='464b85bdaa708985fbd841a416c53c26c117ded71d389a3165c0c9b8288a66c6'
class Missing(Exception):pass
class Hold(Exception):pass

def need(v):
    if not v:raise Hold()
def pin(x):
    return type(x) is str and re.fullmatch('[a-f0-9]{64}',x) is not None and len(set(x))>1
def sha(b):return hashlib.sha256(b).hexdigest()
def number(v):return type(v) is int and v>0
def zero(v):return type(v) is int and v==0
def unique(seq):
    out={}
    for k,v in seq:
        need(k not in out)
        out[k]=v
    return out
def reject(_):raise Hold()
def doc(b):
    v=json.loads(b.decode('utf8'),object_pairs_hook=unique,parse_constant=reject)
    need(type(v) is dict)
    return v
def limited_dict(x,required):
    need(type(x) is dict and set(x)==set(required.split()))
def pins(d,keys):
    need(all(pin(d[k]) for k in keys.split()))
def step(i):
    return ('prelabel','WF-MAIN-CL1313-06-a01','WF-MAIN-CL1313-07-a01','WF-MAIN-CL1313-08-a01','pool')[i]
def allowed(mode):
    static=[CPU+'CPU.claim',CPU+'CPU.event/operator.original',CPU+'prepared.json',CPU+'CPU.registration.json',CPU+'CPU.event/table_use.original',
            RECORD+'start.json',RECORD+'shell.json',RECORD+'internal_wait.json',R+'internal.json']
    paths={p:262144 for p in static}
    for i in range(5):
        for n in ('exit','start','wait','commit'):
            paths[R+step(i)+'/'+n+'.json']=262144
    if mode=='SUMMARY':
        for k in ('CORE_PRIVATE.json','SUPPLEMENT_PRIVATE.json'):
            paths[R+'pool/private/'+k]=16*1024**2
    return paths

class FixedReader:
    def __init__(self,mode):
        self.home=Path('/home/thsxw')
        self.seen=set()
        self.scope=allowed(mode)
        need(mode in ('IDENTITY','SUMMARY') and os.getuid()==os.geteuid()==1000090)
        need(socket.gethostname()=='newslab-server-241' and self.home.resolve(strict=True)==self.home)
        need(sys.flags.isolated and sys.flags.no_site and sys.dont_write_bytecode and not sys.flags.optimize)
        for p in (RUN+'/HOLD.json',RECORD+'HOLD.json',CPU+'CPU.HOLD'):
            try:os.lstat(self.home/p)
            except FileNotFoundError:continue
            raise Hold()
    def read(self,path):
        need(path in self.scope and path not in self.seen)
        self.seen.add(path)
        # Every component is opened relative to the already validated parent.
        dd=os.O_DIRECTORY|os.O_RDONLY|os.O_CLOEXEC|os.O_NOFOLLOW
        try:
            d=os.open(self.home,dd)
            try:
                for c in [None]+path.split('/')[:-1]:
                    if c is not None:
                        f=os.open(c,dd,dir_fd=d)
                        os.close(d)
                        d=f
                    m=os.fstat(d)
                    need(m.st_uid==1000090 and stat.S_IMODE(m.st_mode)==0o700)
                name=path.split('/')[-1]
                st=os.stat(name,dir_fd=d,follow_symlinks=False)
                need(stat.S_ISREG(st.st_mode) and stat.S_IMODE(st.st_mode)==0o600 and st.st_uid==1000090)
                need(st.st_nlink==1 and 0<st.st_size<=self.scope[path])
                def id_of(x):return (x.st_dev,x.st_ino,x.st_size,x.st_mtime_ns,x.st_ctime_ns)
                fd=os.open(name,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK|os.O_CLOEXEC,dir_fd=d)
                with os.fdopen(fd,'rb') as stream:
                    need(id_of(st)==id_of(os.fstat(fd)))
                    b=stream.read(st.st_size+1)
                    need(len(b)==st.st_size and id_of(st)==id_of(os.fstat(fd)))
                need(id_of(st)==id_of(os.stat(name,dir_fd=d,follow_symlinks=False)))
                return b
            finally:os.close(d)
        except FileNotFoundError:
            raise Missing()

def exact(reader,k,h):
    need(pin(h))
    b=reader.read(k)
    need(sha(b)==h)
    return doc(b)

def installation(reader):
    b=reader.read(CPU+'prepared.json')
    p=doc(b)
    limited_dict(p,'manifest archive site issued')
    need(p['manifest']==MANIFEST and p['archive']==ARCHIVE and p['issued'] is False)
    need(p['site']['tree']==TREE and number(p['site']['at']))
    reg=doc(reader.read(CPU+'CPU.registration.json'))
    limited_dict(reg,'role manifest prepared handler handler_sha boot pid starttick argv at')
    need(reg['manifest']==MANIFEST and reg['prepared']==sha(b) and reg['role']=='CPU')
    pins(reg,'argv handler_sha')
    need(number(reg['pid']) and number(reg['starttick']) and number(reg['at']) and p['site']['at']<=reg['at'])
    return reg

def scope_record(reader,reg):
    # Original issue28 scope only, never its enclosing signed bundle.
    sc=doc(reader.read(CPU+'CPU.event/table_use.original'))
    limited_dict(sc,'scope run prepared manifest receiver handler expiry_ns first_read request downstream_release restriction')
    pins(sc,'handler receiver prepared manifest first_read request')
    need(sc['scope']=='WF_SUMMARY_ONLY' and sc['run']==RUN and sc['downstream_release'] is False)
    need(sc['restriction']=='recipient27 only, no keys, rows or private tables')
    need(sc['first_read']==OWNER28 and sc['manifest']==MANIFEST and number(sc['expiry_ns']))
    if reg is not None:
        need(sc['prepared']==reg['prepared'] and sc['handler']==reg['handler_sha'])
    return sc

def owner_record(reader):
    op=doc(reader.read(CPU+'CPU.event/operator.original'))
    limited_dict(op,'op authority observation operator_record')
    need(op['op']==THREAD and op['authority']==OWNER28)
    pins(op,'observation operator_record')
    return op

def prior(reader,reg=None,scope=None):
    # CPU supervisor and the separate original parent waited independently.
    # The parent recorded the child's internal digest, never build that reference from internal.
    a=doc(reader.read(RECORD+'start.json'))
    limited_dict(a,'authority at plan argv pid')
    pins(a,'authority plan argv')
    need(number(a['pid']) and number(a['at']))
    if reg is not None:need(a['pid']==reg['pid'] and reg['at']<=a['at'])
    if scope is not None:need(a['at']<=scope['expiry_ns'])
    claim=doc(reader.read(CPU+'CPU.claim'))
    limited_dict(claim,'grant authority at')
    need(pin(claim['authority']) and claim['grant']==a['authority'])
    need(number(claim['at']) and claim['at']<=a['at'])
    if reg is not None:need(reg['at']<=claim['at'])
    w=doc(reader.read(RECORD+'internal_wait.json'))
    limited_dict(w,'waits internal at downstream_release')
    need(w['downstream_release'] is False and number(w['at']) and pin(w['internal']))
    wt=w['waits']
    limited_dict(wt,'shell_wait shell_rc outer_wait outer_rc')
    pins(wt,'shell_wait outer_wait')
    need(zero(wt['shell_rc']) and zero(wt['outer_rc']) and wt['shell_wait']!=wt['outer_wait'])
    sh=exact(reader,RECORD+'shell.json',wt['shell_wait'])
    limited_dict(sh,'pid rc at argv grant')
    need(sh['argv']==a['argv'] and sh['grant']==a['authority'] and zero(sh['rc']))
    need(number(sh['pid']) and sh['pid']!=a['pid'] and number(sh['at']))
    chain=exact(reader,R+'internal.json',w['internal'])
    limited_dict(chain,'plan exits at downstream_release')
    need(chain['downstream_release'] is False and chain['plan']==a['plan'])
    need(number(chain['at']) and a['at']<=chain['at']<=sh['at']<=w['at'])
    e=chain['exits']
    need(type(e) is list and len(e)==5 and all(pin(x) for x in e) and len(set(e))==5)
    return chain

def committed(reader,chain,i):
    root=R+step(i)+'/'
    e=exact(reader,root+'exit.json',chain['exits'][i])
    limited_dict(e,'pid rc wait commit')
    need(zero(e['rc']) and number(e['pid']))
    w=exact(reader,root+'wait.json',e['wait'])
    c=exact(reader,root+'commit.json',e['commit'])
    a=exact(reader,root+'start.json',c['start'])
    limited_dict(a,'index parent plan previous at argv boot')
    limited_dict(w,'pid parent at rc start')
    limited_dict(c,'start pid parent role seed plan previous at files hwm_kib_at_commit'+
                 (' draw reservation qualification' if 1<=i<=3 else ''))
    need(type(a['index']) is int and a['index']==i and zero(w['rc']))
    need(number(w['pid']) and number(c['pid']) and number(w['parent']) and number(a['parent']) and number(c['parent']))
    need(w['pid']==c['pid']==e['pid']!=a['parent'] and w['parent']==a['parent']==c['parent'])
    need(w['start']==c['start'] and a['plan']==c['plan']==chain['plan'])
    pins(a,'argv boot')
    need(a['previous']==c['previous']==(chain['exits'][i-1] if i else chain['plan']))
    need(all(number(x['at']) for x in (a,c,w)) and a['at']<=c['at']<=w['at']<=chain['at'])
    need(type(c['files']) is dict and all(pin(x) for x in c['files'].values()))
    if i==0:
        need(c['role']=='prelabel' and c['seed'] is None and len(c['files'])==4)
    elif i==4:
        need(c['role']=='pool' and c['seed'] is None)
        limited_dict(c['files'],'THRESHOLD_PRIVATE.json CENSUS.json NATIVE_DESCRIPTIVE.json CORE_PRIVATE.json SUPPLEMENT_PRIVATE.json')
    else:
        need(c['role']=='seed' and type(c['seed']) is int and c['seed']==SEEDS[i-1])
        pins(c,'reservation qualification')
    return (c,a['at'],w['at'])

MEMBERS=('ADMIN_PRIVATE.json','NATIVE_PRIVATE.json','REDUCED.bin')

def all_steps(reader,chain,partial):
    found={}
    pids=set()
    parent=None
    last=0
    for i in range(5):
        try:
            c,beg,end=committed(reader,chain,i)
        except Missing:
            if not partial:raise
            continue
        if parent is None:parent=c['parent']
        need(c['parent']==parent and c['pid'] not in pids and last<=beg)
        pids.add(c['pid'])
        found[i]=c
        last=end
    return found

def constrain():
    import resource
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    cap=512*1024**2
    resource.setrlimit(resource.RLIMIT_AS,(cap,cap))
    resource.setrlimit(resource.RLIMIT_CPU,(65,65))
    signal.alarm(90)

"""Symbolic aggregate-leaf allowlist only. Never accepts a file, cell value or permission.
Root CORE = original ordered/gates/frozen triple; SIDE = attachment. A tuple denotes an
original compound dictionary key, not string interpolation. Lookup uses receipt.wire.
"""
from itertools import combinations, product
from types import MappingProxyType

SEEDS=(20261006,20261007,20261008)
PAIRS=tuple(combinations(SEEDS,2))
SAME='1: replaceable windows whose oracle swaps are the same action (both non-abstain)'
SUM='sum of the five scenario-equal means'
UPPER=('E','H','Hdel','W','Hcomb')
# Present in producer vocabulary but not inferred to be part of the narrow request.
UNRESOLVED_SCOPE=('Hdelall','H_over_E','Hcomb_over_E','top_5pct_H_share')
# Only the write-side selectors below are established, not the previous collector or
# its encoding-to-output names. Missing administrative pins remain external.
OLD_RECEIVER_VERSION=None
ORIGINAL_OUTPUT_ALIASES=None

def _catalog():
    leaf={}
    def put(root,*fields):
        for f in fields:
            path=root+(f,)
            if path in leaf:raise ValueError('duplicate')
            leaf[path]='stored_scalar_if_present'
    def vector(root,n):
        put(root,*range(n))
    def dist(root):
        put(root,'n')
        vector(root+('five',),5)
    def band(root):
        put(root,'n','point','defined')
        for k in ('main95','nominal9875'):
            vector(root+(k,),2)
    for seed in SEEDS:
        for metric in UPPER:
            p=('CORE',2,seed,metric)
            put(p,'n','mean')
            vector(p+('ci95',),2)
            if metric in ('E','H','Hdel','W'):
                put(p,'median')
                vector(p+('median_ci95',),2)
    for pair in PAIRS:
        root=('SIDE','pairs',pair)
        base=root+(0,)
        add=root+(1,)
        for k in ('all','replaceable'):
            put(base+('T1',k),'n','rho')
        dist(base+('T2',))
        put(base+('T2',),'mean','excluded')
        # base.T3 deliberately has no selector, including no parent wildcard.
        put(base+('T4',),SAME,'both','inclusive','scenario_mean','flat_mean','median')
        for direction in (pair,pair[::-1]):
            p=base+('T4',direction)
            dist(p)
            vector(p+('above_middle_below',),3)
            put(p,'exact','deletion','Hdel','ratio')
        a=add+('T1',)
        put(a,'n2','common','excluded','L2','near','raw_difference')
        vector(a+('constant',),4)
        for name in ('r_out','r_in','d'):
            band(a+(name,0))
            dist(a+(name,1))
            for j in range(3):
                vector(a+(name,2,j),2)
        for direction in product(pair,repeat=2):
            b=add+('T2',direction)
            for j in range(5):
                band(b+('terms',j))
            put(b,SUM,'observed','split','L1')
        put(add+('T3',),'n','same','both')
    return MappingProxyType(leaf)

CANDIDATE=_catalog()

def _valid_symbol(x):
    return (type(x) in (int,str) or
            (type(x) is tuple and len(x)==2 and all(type(k) is int for k in x)))

def classify(path, *, passed):
    """Dry eligibility for review. Never returns an actual statistic or grants export.
    passed must eventually be supplied by the original authenticated controller.
    Absence, suppression and null must be preserved by its original presentation rules.
    """
    if type(path) is not tuple or not all(_valid_symbol(v) for v in path):
        return 'BLOCKED'
    if path not in CANDIDATE:return 'BLOCKED'
    if type(passed) is not tuple or not all(type(s) is int for s in passed):
        return 'UNPROVEN'
    if passed!=tuple(s for s in SEEDS if s in passed):return 'UNPROVEN'
    required=(path[2],) if path[0]=='CORE' else path[2]
    if not all(s in passed for s in required):return 'INELIGIBLE'
    return 'REVIEW_ONLY'

"""New purpose. Historical CORE/SUPPLEMENT aggregate projections only, no old recipient call."""
MODE='SUMMARY'
ABSENT=object()
SLOTS=tuple(CANDIDATE)
POS={key:i for i,key in enumerate(SLOTS)}
NUM=re.compile(rb'-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?(?:[Ee][+-]?[0-9]+)?')
def unpack(span):
    b,l,h=span
    return b[l:h]
def blank(span):
    b,l,h=span
    return h-l==4 and b[l:h]==b'null'

def array(span,limit=1024):
    # receipt.wire uses only compact arrays, quoted keys, scalar leaves and null.
    # Slice offsets only. No unpacking of unrequested siblings or base.T3.
    b,l,h=span
    need(h-l>=2 and b[l]==91 and b[h-1]==93)
    if h-l==2:return []
    out=[]
    quote=slash=False
    depth=0
    start=l+1
    for i in range(start,h-1):
        c=b[i]
        if quote:
            if slash:slash=False
            elif c==92:slash=True
            elif c==34:quote=False
        elif c==34:quote=True
        elif c==91:depth+=1
        elif c==93:depth-=1
        elif c==44 and depth==0:
            need(start<i and len(out)<limit)
            out.append((b,start,i))
            start=i+1
        need(0<=depth<=64)
    need(not quote and depth==0 and start<h-1 and len(out)<limit)
    out.append((b,start,h-1))
    return out

def key_of(span):
    need(span[2]-span[1]<=240)
    v=json.loads(unpack(span),parse_constant=reject)
    if type(v) is list:
        need(len(v)==2 and all(type(s) is int and s in SEEDS for s in v))
        return tuple(v)
    need(type(v) is str or (type(v) is int and v in SEEDS))
    return v

def mapping(span):
    m={}
    for entry in array(span):
        row=array(entry,2)
        need(len(row)==2)
        k=key_of(row[0])
        need(k not in m)
        m[k]=row[1]
    return m

def scalar(path,v):
    need(type(v) in (int,float) and math.isfinite(v))
    counts=('n','n2','excluded','exact','defined','split','L1','common','near','raw_difference','L2','same','both','inclusive',SAME)
    if (path[-1] in counts or path[-2] in ('constant','above_middle_below') or
        (len(path)==9 and path[4]=='T1' and path[5] in ('r_in','r_out','d') and path[6]==2 and path[8]==0)):
        need(type(v) is int and v>=0)
    return v

def branches():
    t={}
    for path in SLOTS:
        v=t
        for k in path:v=v.setdefault(k,{})
    return t

def visit(block,path,node,answer):
    if block is ABSENT:return
    if blank(block):
        def nulls(p,v):
            if not v:answer[POS[p]]=['NULL']
            else:
                for k,x in v.items():nulls(p+(k,),x)
        nulls(path,node)
        return
    if not node:
        need(block[2]-block[1]<=64)
        raw=unpack(block)
        need(NUM.fullmatch(raw))
        answer[POS[path]]=['VALUE',scalar(path,json.loads(raw))]
        return
    # Integer seed keys are only used at CORE[2] (handled by project).
    if all(type(k) is int for k in node):
        items=array(block,len(node))
        need(len(items)==len(node) and set(node)==set(range(len(node))))
        fields=dict(enumerate(items))
    else:
        fields=mapping(block)
        if path[0]=='SIDE':
            ignored={'T3','m_mm','n','replaceable'} if len(path)==4 and path[3]==0 else set()
            need(set(fields)<=set(node)|ignored)
        elif len(path)==4:
            need(set(fields)<=set(node)|{'median','q25','q75','median_ci95'})
        if 'n' in node and any(k in fields for k in ('five','main95','nominal9875','ci95','median_ci95')):
            if 'n' not in fields:return
            nb=unpack(fields['n'])
            need(len(nb)<=16 and nb.isdigit())
            if int(nb)<=4:
                for k in ('five','main95','nominal9875','ci95','median_ci95'):
                    if k in fields:need(blank(fields[k]))
    for k,v in node.items():visit(fields.get(k,ABSENT),path+(k,),v,answer)

def project(core,side):
    cols=[['MISSING'] for _ in SLOTS]
    t=branches()
    c=array((core,0,len(core)),3)
    need(len(c)==3)
    gates=mapping(c[1])
    need(set(gates)==set(SEEDS))
    passed=[]
    for s in SEEDS:
        flag=unpack(mapping(gates[s])['pass'])
        need(flag in (b'true',b'false'))
        if flag==b'true':passed.append(s)
    passed=tuple(passed)
    for i,key in enumerate(SLOTS):
        v=classify(key,passed=passed)
        need(v in ('REVIEW_ONLY','INELIGIBLE'))
        if v=='INELIGIBLE':cols[i]=['INELIGIBLE']
    stats=mapping(c[2])
    need(set(stats)<=set(passed))
    for s in passed:
        visit(stats.get(s,ABSENT),('CORE',2,s),t['CORE'][2][s],cols)
    if side is not None:
        top=mapping((side,0,len(side)))
        need(set(top)<=set('core pairs ratios direction arms conditional archive gain20_mm gain21_tables'.split()))
        need(unpack(top['core'])==b'"'+sha(core).encode('ascii')+b'"')
        pp=mapping(top['pairs']) if 'pairs' in top and not blank(top['pairs']) else {}
        need(set(pp)<=set(PAIRS))
        for k in PAIRS:
            span=pp.get(k,ABSENT)
            if not all(s in passed for s in k):
                need(span is ABSENT or blank(span))
                continue
            visit(span,('SIDE','pairs',k),t['SIDE']['pairs'][k],cols)
    return cols

def collect(reader):
    reg=installation(reader)
    sc=scope_record(reader,reg)
    owner_record(reader)
    chain=prior(reader,reg,sc)
    done=all_steps(reader,chain,False)
    need(len(done)==5 and all(set(MEMBERS)<=set(done[i]['files']) for i in (1,2,3)))
    def take(name):
        try:b=reader.read(R+'pool/private/'+name)
        except Missing:return None
        need(sha(b)==done[4]['files'][name])
        return b
    core=take('CORE_PRIVATE.json')
    if core is None:return [['MISSING'] for _ in SLOTS]
    side=take('SUPPLEMENT_PRIVATE.json')
    return project(core,side)

def validate(rows):
    need(type(rows) is list and len(rows)==len(SLOTS))
    for p,r in zip(SLOTS,rows):
        need(type(r) is list and 1<=len(r)<=2)
        if len(r)==2:
            need(r[0]=='VALUE')
            scalar(p,r[1])
        else:need(r[0] in ('NULL','MISSING','INELIGIBLE'))
    return True

def emit(reader):
    rows=collect(reader)
    need(validate(rows) is True)
    return (json.dumps(dict(mode=MODE,downstream_release=False,rows=rows),
             sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False)+'\n').encode('ascii')

if __name__=='__main__':
    try:
        constrain()
        packet=emit(FixedReader(MODE))
        need(len(packet)<=256*1024)
        need(sys.stdout.buffer.write(packet)==len(packet))
        sys.stdout.buffer.flush()
    except BaseException:
        sys.exit(41)
WF28_ONLY
