"""Private 241 parent, after trusted verification. No standalone command, ticket or network.
The original issuing service must authenticate the entire order and read back its pin
independently, verify roles, time, revocation, source tree and transport before loading.
"""
import hashlib,json,os,socket,stat,sys,time,types
from pathlib import Path
from types import SimpleNamespace as NS
ROOT=Path('/home/thsxw/wf_nuplan_7b_241_a01')
A=ROOT/'authority'
HOST='newslab-server-241'
PY='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
TRUST='42a41923761c37c087e8a79e63b2dc8aa7fa3c93360c62409540f0d79decc300'
HOOK='0f531580f2317e49ae00c9c07f88fb69ab3afaf61b66cf2715c0d47286733d33'
ITEM='f33e2d0294d7bbc51a72ed3da817332f634589ac7ea0f6e1f99c424976258ef6'
APPROVAL='691be05e06114040dfe5af1960aaf68fe0e0aae10293b010baf0a0be018b67b8'
ABSENCE='b289aa85936bd292e6926e789f284a1ce7aab60147f57d263877510050b6fe15'
ANALYSIS='b0e669393902eb22b7e594e64268143fc98ba5256ff7ed011cbea5bc84c403ef'
OUTER='24cb8796ca3d90a68d43ece8be0b1cde8fdf00322119a41d14982af23900db15'
OWN='8b68131d6bb598c4a7668591f41ec5ee6e246eccc7d0bd86add6c1aa0b4bd98b'
RECIPE='e96b75160abae3964b547f7fbfe809c8b57a672c3378c7f382827f24aa4517a0'
def need(x):
    if not x:raise ValueError('241 HOLD')
def pin(s):
    need(type(s) is str and len(s)==64 and all(c in '0123456789abcdef' for c in s) and int(s,16))
    return s
def H(b):
    need(type(b) is bytes)
    return hashlib.sha256(b).hexdigest()
def pack(x):
    return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode('ascii')
def parse(b):
    def unique(pairs):
        need(len(dict(pairs))==len(pairs))
        return dict(pairs)
    return json.loads(b,object_pairs_hook=unique)
def check(b,h):
    need(H(b)==pin(h))
    return b
def positive(v):
    need(type(v) is int and v>0)
    return v
def directory(p):
    s=p.lstat()
    need(p.resolve(strict=True)==p and stat.S_ISDIR(s.st_mode) and s.st_uid==1000090 and stat.S_IMODE(s.st_mode)==0o700)
    return [s.st_dev,s.st_ino,s.st_uid,stat.S_IMODE(s.st_mode)]
def absent(p):
    try:p.lstat()
    except FileNotFoundError:return
    raise ValueError('occupied')
def read(p,h=None):
    st=p.lstat()
    need(p.resolve(strict=True)==p and stat.S_ISREG(st.st_mode) and st.st_nlink==1 and st.st_uid==1000090)
    b=p.read_bytes()
    return b if h is None else check(b,h)
def put(p,x):
    b=pack(x)
    with p.open('xb') as f:
        need(f.write(b)==len(b))
        f.flush()
        os.fsync(f.fileno())
    fd=os.open(p.parent,os.O_DIRECTORY|os.O_RDONLY|os.O_NOFOLLOW)
    try:os.fsync(fd)
    finally:os.close(fd)
    need(read(p)==b)
    return H(b)
def module(filename,h):
    p=ROOT/filename
    m=types.ModuleType(filename[:-3])
    m.__file__=str(p)
    exec(compile(read(p,h),str(p),'exec'),vars(m))
    return m

SEAL='ae5f52bc0923927dee0e2a254c098b058ffa71c8bd17a46cbf6ba809e57b0761'
SEALED_NS=1797913055584047000
ACCEPTED='06716ab05517c2c0d8643d43a3695386d62aafeb3d604c74d79f1584e679d697'
META='1b96ce9e4fd805ff5fd510be6c42ee6bdce56a7056dac59a1d7914c2148a733a'
STDOUT='bdcb69ddcc5059f1b7fdd7b1fd69bdf990f78bec114c272cbe98cadf314c70d0'
def accepted(raw):
    order=dict(accepted=ACCEPTED,n=10444,ssh_meta=META,stdout=STDOUT)
    x=parse(check(raw,order['accepted']))
    need(pack(x)==raw and set(x)=={'result','ssh_meta','n','stdout_sha256','request_sha256','end','exit_code'})
    need(x['ssh_meta']==pin(order['ssh_meta']) and x['n']==positive(order['n'])>10443 and
         type(x['exit_code']) is int and x['exit_code']==0 and x['end'])
    pin(x['request_sha256'])
    y=x['result']
    need(H(pack(y)+b'\n')==x['stdout_sha256']==pin(order['stdout']))
    need(set(y)=={'ticket','host','root','root_id','custody_id','lock_sha','receipt_sha','status','completed_ns','done_sha'})
    need(y['host']==HOST and y['root']==str(ROOT) and y['status']=='MATCHED')
    need(y['ticket']==dict(issue='WF7B241_OWN33_A01',item13=ITEM,program=OWN,outer=OUTER,
         grant=APPROVAL,root_proof=ABSENCE,analysis=ANALYSIS,truth_join=False))
    need(y['ticket']['truth_join'] is False and positive(y['completed_ns'])>1797912347516597401)
    need(len({pin(y[k]) for k in ('lock_sha','receipt_sha','done_sha')})==3)
    need(H(pack({k:v for k,v in y.items() if k!='done_sha'}))==y['done_sha'])
    for i in ('root_id','custody_id'):
        t=y[i]
        need(len(t)==4 and all(type(v) is int for v in t) and t[0]==2065 and t[1]>0 and t[2:]==[1000090,0o700])
    need(y['root_id']!=y['custody_id'])
    return y

def check_root(y):
    # No enumeration. Never read custody receipt, source files, or fit artifacts.
    sub=ROOT/'custody_before'
    need(directory(ROOT)==y['root_id'] and directory(sub)==y['custody_id'])
    absent(sub/'STOP')

def available(g):
    fs=os.statvfs(ROOT)
    b=fs.f_bavail*fs.f_frsize
    n=fs.f_favail
    need(not fs.f_flag & os.ST_RDONLY and b>=positive(g['required_free_bytes']) and n>=positive(g['required_inodes']))
    return dict(available_bytes=b,inodes=n,measured_ns=time.time_ns())

def record(stage,kind):
    need(stage in ('build','compare'))
    return A/('first241.'+stage+'.'+kind+'.json')

def phase_files(stage,g):
    absent(ROOT/(stage+'.stop.json'))
    ac=read(ROOT/(stage+'.access.json'))
    dn=read(ROOT/(stage+'.done.json'))
    a=parse(ac)
    d=parse(dn)
    need(a==dict(phase=stage,inventory=g['inventory'],permit=g['permit']))
    need(all(d[k]==v for k,v in a.items()) and d['status']=='PASS' and d['item13']==ITEM)
    return dict(access=H(ac),done=H(dn))

def prior_build(g,y):
    if g['phase']=='build':
        need(g.get('build_done_sha256') is None and g.get('build_exit_sha256') is None)
        return None
    receipt=parse(read(record('build','exit'),pin(g['build_exit_sha256'])))
    need(receipt['status']=='EXIT_ZERO' and receipt['rc']==0 and receipt['phase']=='build'
         and receipt['inventory']==g['inventory'] and receipt['accepted']==ACCEPTED
         and receipt['done']==pin(g['build_done_sha256']))
    absent(record('build','hold'))
    need(receipt['permit']==H(read(A/'build.json')) and receipt['s05_limit_bytes']==g['s05_limit_bytes'])
    need(receipt['issue']!=g['issue'] and receipt['grant']!=g['grant_sha256'])
    # Administrative identities only. No reopen of private build.done before compare access.
    absent(ROOT/'build.stop.json')
    return receipt['done']

def valid_window(g):
    now=time.time_ns()
    need(positive(g['not_before_ns'])<=now<positive(g['expires_ns']))

def authorize(g,trust):
    stage=g['phase']
    need(stage in ('build','compare') and type(g['attempt']) is int and g['attempt']==1)
    need(g['truth_join'] is False and g['item13_sha256']==ITEM and g['root']==str(ROOT))
    need(g['entry_sha256']==TRUST and g['accepted']==ACCEPTED and g['analysis']==ANALYSIS)
    need(g['issue'] and type(g['issue']) is str and g['issue']!='WF7B241_OWN33_A01')
    for key in ('review_sha256','log_sha256','analysis_seal_sha256','s05_sha256','grant_sha256','parent_sha256'):
        pin(g[key])
    need(g['analysis_seal_sha256']==SEAL and positive(g['analysis_sealed_ns'])==SEALED_NS<=time.time_ns())
    for name in ('s05_limit_bytes','required_free_bytes','required_inodes'):positive(g[name])
    valid_window(g)
    read(A/'item13.md',ITEM)
    permit=parse(read(A/(stage+'.json'),pin(g['permit'])))
    need(permit['scope']=='Wayformer-nuPlan-7b' and permit['inventory_sha256']==g['inventory'])
    need(permit['truth_join'] is False and pack(permit['attempt'])==b'1')
    for k in ('phase','owner','signed_at','item13_sha256','required_free_bytes','required_inodes'):
        need(g[k] and pack(g[k])==pack(permit[k]))
    recipe=parse(read(ROOT/'RECIPE.json',RECIPE))
    bundle=parse(read(ROOT/'inventory.json',pin(g['inventory'])))
    need(set(bundle)=={'241','142'} and b'custody_before' not in pack(bundle))
    cfg=bundle['241']
    need(cfg['state']=='BOUND' and cfg['accepted_storage_contract']=='owner-approved-s05-accounting')
    need(cfg['writer_static']==dict(recipe['writer_static'],limit_bytes=g['s05_limit_bytes']))
    need(cfg['input_roots']==g['input_roots']==recipe['input_roots'])
    need(cfg['selected_csv']==g['selected_csv']==recipe['selected_csv'])
    need(cfg['peer']['sources']==bundle['142']['sources'] and cfg['peer']['mig_uuid']==bundle['142']['mig_uuid'])
    need(set(cfg['peer']['models'])=={'20261006','20261007','20261008'})
    models=cfg['models']
    need(Path(models['path']).is_absolute() and ROOT in Path(models['path']).parents)
    # Only a signed, local administrative binding. Never inspect model weights.
    need(models==g['models']==dict(path=str(A/'models.review.json'),sha256='002c5073e7a1b858f34be8bbdf193909068650d7e54722b9a945f0f270ad968c'))
    read(Path(models['path']),pin(models['sha256']))
    assets=trust.tree(ROOT,g)
    need(cfg['sources']=={n[5:]:h for n,h in assets.items() if n.startswith('code/')})
    need(permit['prior']==({} if stage=='build' else {'build':pin(g['build_done_sha256'])}))
    for suffix in ('access','stop','done'):absent(ROOT/(stage+'.'+suffix+'.json'))
    return available(g)

class Parent:
    def __init__(self,g,y,hook,submit):
        self.g,self.y,self.hook,self.submit=g,y,hook,submit
        self.stage=g['phase']
        self.spent=None
        self.proofs=None
    def verified_prior_custody(self,**kw):
        y=self.y
        check_root(y)
        h=self.hook
        need(kw==dict(root=str(ROOT),batch_id=h.BATCH,attempt=1,host=HOST,index=h.INDEX,
             scope_sha=h.SCOPE,timing=h.TIMING,root_identity=dict(st_dev=2065,st_ino=y['root_id'][1]),
             custody_identity=dict(st_dev=2065,st_ino=y['custody_id'][1]),item13=ITEM,root_check=ABSENCE))
        # All return values are conditional on exact accepted bytes AND the original
        # dispatcher's live, independently authenticated custody/role confirmation.
        need(self.g['custody_chain_sha256']==ACCEPTED)
        need(self.g['exclusive_continuity'] is True and self.g['precheck_before_authorization'] is True)
        self.proofs=dict(root_absence_proof=ABSENCE,custody_permit=APPROVAL,custody_spend=y['lock_sha'],
            custody_seal=y['receipt_sha'],custody_completion=y['done_sha'],custody_exit=META,owner_decision=ITEM)
        return NS(**self.proofs,exit_code=0,no_stop=True,exclusive_continuity=True,
                  precheck_before_authorization=True,members=34)
    def verify_and_consume_first(self,**kw):
        h=self.hook
        need(self.spent is None and self.proofs and kw==dict(previous=self.proofs,history=h.HISTORY,
             scope='Wayformer-nuPlan-7b',root=str(ROOT),batch_id=h.BATCH,attempt=1,item13=ITEM,trusted_entry=TRUST))
        g=self.g
        done=prior_build(g,self.y)
        space=available(g)
        check_root(self.y)
        valid_window(g)
        self.spent=put(record(self.stage,'spent'),dict(submit=self.submit,proofs=self.proofs,
             grant=g['grant_sha256'],permit=g['permit'],inventory=g['inventory'],s05=g['s05_sha256'],
             limit=g['s05_limit_bytes'],space=space,spent_ns=time.time_ns()))
        return NS(consumption_sha256=self.spent,grant=g,build_done=done)
    def retain_pending_once(self,*,phase,consumption,access,done):
        need(phase==self.stage and self.spent and consumption==self.spent)
        need(dict(access=access,done=done)==phase_files(phase,self.g))
        put(record(phase,'pending'),dict(spent=self.spent,access=access,done=done))
        return True

def child(trust,hook,service):
    # Single-threaded private child. Never forward stdout, tracebacks or private frames.
    try:
        with open(os.devnull,'r+b') as f:
            for n in (0,1,2):os.dup2(f.fileno(),n)
        trust.run_once(hook.First241(service))
    except SystemExit as e:
        os._exit(0 if type(e.code) is int and e.code==0 else 2)
    except BaseException:os._exit(2)
    os._exit(2)

def finalize(g,y,submit,rc):
    stage=g['phase']
    need(type(rc) is int and rc==0)
    check_root(y)
    absent(record(stage,'hold'))
    spent=read(record(stage,'spent'))
    need(parse(spent)['submit']==submit)
    files=phase_files(stage,g)
    pending=read(record(stage,'pending'))
    need(parse(pending)==dict(spent=H(spent),**files))
    fs=os.statvfs(ROOT)
    x=dict(phase=stage,status='EXIT_ZERO',rc=rc,submit=submit,accepted=ACCEPTED,inventory=g['inventory'],
           permit=g['permit'],issue=g['issue'],grant=g['grant_sha256'],s05_limit_bytes=g['s05_limit_bytes'],spent=H(spent),pending=H(pending),s05=g['s05_sha256'],
           remaining_bytes=fs.f_frsize*fs.f_bavail,remaining_inodes=fs.f_favail,ended_ns=time.time_ns(),**files)
    h=put(record(stage,'exit'),x)
    return dict(x,exit_sha256=h)

def run_once(authenticated_order,*,verified_sha256,accepted_bytes):
    """Only inside the authorized, isolated, single-threaded parent. No direct invocation.
    The independent trusted outer service, never the caller, supplies the pin.
    It must preserve every exception and abnormal or ambiguous exit as terminal.
    """
    import fcntl,resource
    g=parse(check(authenticated_order,verified_sha256))
    y=accepted(accepted_bytes)
    need(sys.flags.isolated and sys.dont_write_bytecode and not sys.flags.optimize and os.environ.get('TMUX'))
    need(sys.executable==PY and os.environ.get('CUDA_VISIBLE_DEVICES')=='')
    need(socket.gethostname()==HOST and os.getuid()==os.geteuid()==1000090)
    need(os.uname().machine=='x86_64' and Path(__file__)==ROOT/'parent241.py')
    read(Path(__file__),pin(g['parent_sha256']))
    os.umask(0o077)
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    check_root(y)
    directory(A)
    stage=g['phase']
    need(stage in ('build','compare'))
    # No new root. Lock this private authority directory independently of phase.access.lock.
    fd=os.open(A,os.O_DIRECTORY|os.O_RDONLY|os.O_NOFOLLOW)
    try:
        fcntl.flock(fd,fcntl.LOCK_EX|fcntl.LOCK_NB)
        check_root(y)
        if stage=='build':
            for name in ('submit','spent','pending','exit','hold'):absent(record('compare',name))
        for name in ('submit','spent','pending','exit','hold'):absent(record(stage,name))
        trust=module('trust241.py',TRUST)
        hook=module('first_service241.py',HOOK)
        space=authorize(g,trust)
        prior_build(g,y)
        # Recheck clock just before retaining the irreversible attempt.
        valid_window(g)
        submit=put(record(stage,'submit'),dict(order=verified_sha256,accepted=ACCEPTED,space=space,
                   phase=stage,submitted_ns=time.time_ns()))
        rc=None
        try:
            pid=os.fork()
            if pid==0:
                try:child(trust,hook,Parent(g,y,hook,submit))
                finally:os._exit(2)
            got,status=os.waitpid(pid,0)
            need(got==pid)
            rc=os.waitstatus_to_exitcode(status)
            return finalize(g,y,submit,rc)
        except BaseException:
            put(record(stage,'hold'),dict(submit=submit,rc=rc,stopped_ns=time.time_ns()))
            raise
    finally:os.close(fd)
