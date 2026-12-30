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

"""Return only status of the original records. Never attest an unobserved running version."""
MODE='IDENTITY'
def optional(fn,*args):
    try:return fn(*args)
    except Missing:return None

def collect(reader):
    reg=optional(installation,reader)
    sc=optional(scope_record,reader,reg)
    op=optional(owner_record,reader)
    chain=optional(prior,reader,reg,sc)
    five={} if chain is None else all_steps(reader,chain,True)
    def mark(v):return 'LINKED' if v else 'MISSING'
    rows=[]
    for i in (1,2,3):
        c=five.get(i)
        rows.append(dict(install=mark(reg),scope=mark(sc),operator=mark(op),
            handler_relation=mark(reg and sc),receiver_pin='RECORDED' if sc else 'MISSING',
            parent_wait=mark(chain),plan_registration=mark(reg and chain),
            five_steps=mark(len(five)==5),seed_commit=mark(c),
            recorded_members=[mark(c and f in c['files']) for f in MEMBERS],
            loaded_receiver='UNPROVEN',independent_history='UNPROVEN',
            present_files='NOT_CHECKED',overall='UNPROVEN'))
    return rows

def validate(rows):
    need(type(rows) is list and len(rows)==3)
    names='install scope operator handler_relation receiver_pin parent_wait plan_registration five_steps seed_commit recorded_members loaded_receiver independent_history present_files overall'
    status=('MISSING','LINKED')
    for r in rows:
        limited_dict(r,names)
        need(r['receiver_pin'] in ('RECORDED','MISSING'))
        need((r['scope']=='LINKED')==(r['receiver_pin']=='RECORDED'))
        for k in ('loaded_receiver','independent_history','overall'):need(r[k]=='UNPROVEN')
        need(r['present_files']=='NOT_CHECKED')
        mem=r['recorded_members']
        need(type(mem) is list and len(mem)==3 and all(x in status for x in mem))
        for k in ('install','scope','operator','handler_relation','parent_wait','plan_registration','five_steps','seed_commit'):
            need(r[k] in status)
        need((r['handler_relation']=='LINKED')==(r['install']==r['scope']=='LINKED'))
        need((r['plan_registration']=='LINKED')==(r['install']==r['parent_wait']=='LINKED'))
        if r['seed_commit']=='MISSING':need(mem==['MISSING']*3 and r['five_steps']=='MISSING')
        else:need(r['parent_wait']=='LINKED')
    for k in names.split():
        if k not in ('seed_commit','recorded_members'):need(rows[0][k]==rows[1][k]==rows[2][k])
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
