"""241 own_base stage body only. Outer issuer checks authorization before single transmission."""
import hashlib,json,os,stat,sys,time,socket
from pathlib import Path

ISSUE='WF7B241_OWN33_A01'
ROOT=Path('/home/thsxw/wf_nuplan_7b_241_a01')
OWNER='f33e2d0294d7bbc51a72ed3da817332f634589ac7ea0f6e1f99c424976258ef6'
COLLECT='8b68131d6bb598c4a7668591f41ec5ee6e246eccc7d0bd86add6c1aa0b4bd98b'
def need(ok):
    if not ok:raise ValueError('STOP')
def sha(b):return hashlib.sha256(b).hexdigest()
def pack(d):return json.dumps(d,sort_keys=True,separators=(',',':'),allow_nan=False).encode('ascii')
def sync(p):
    fd=os.open(p,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
    try:os.fsync(fd)
    finally:os.close(fd)
def put(p,b):
    with p.open('xb') as f:
        need(f.write(b)==len(b))
        f.flush()
        os.fsync(f.fileno())
    sync(p.parent)
    st=p.lstat()
    need(stat.S_ISREG(st.st_mode) and st.st_nlink==1 and st.st_uid==1000090
         and stat.S_IMODE(st.st_mode)==0o600 and p.read_bytes()==b)
    return sha(b)
def identity(p):
    s=p.lstat()
    need(p.resolve(strict=True)==p and stat.S_ISDIR(s.st_mode) and
         stat.S_IMODE(s.st_mode)==0o700 and s.st_uid==1000090)
    return [s.st_dev,s.st_ino,s.st_uid,stat.S_IMODE(s.st_mode)]

class Locker:
    def __init__(self,ctx,token,req):
        self.ctx=ctx
        self.token=token
        self.req=req
        self.lock=self.sealed=None

    def claim_first(self,request):
        need(request==self.req and self.lock is None)
        b=pack(dict(self.token,request=sha(request),reserved_ns=time.time_ns()))
        self.lock=put(self.ctx/'reserved.json',b)
        return self.lock

    def seal_first(self,lock,raw):
        need(self.lock and lock==self.lock and self.sealed is None)
        self.sealed=put(self.ctx/'receipt.json',raw)
        return self.sealed

def run(module,ticket):
    import resource
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    os.umask(0o077)
    need(set(ticket)=={'issue','item13','program','outer','grant','root_proof','analysis','truth_join'})
    need(ticket['issue']==ISSUE and ticket['item13']==OWNER and ticket['program']==COLLECT and
         ticket['truth_join'] is False)
    for key in ('outer','grant','analysis','root_proof'):
        need(int(module.pin(ticket[key]),16)>0)
    need(sys.platform=='linux' and sys.flags.isolated and sys.flags.dont_write_bytecode
         and sys.flags.no_site and not sys.flags.optimize and os.environ.get('CUDA_VISIBLE_DEVICES')=='')
    need(socket.gethostname()==module.HOST=='newslab-server-241' and os.getuid()==os.geteuid()==1000090)
    need(ROOT.parent.resolve(strict=True)==ROOT.parent and ROOT.parent.stat().st_uid==1000090)
    req=module.request(OWNER,ticket['grant'],COLLECT)
    ctx=ROOT/'custody_before'
    ROOT.mkdir(mode=0o700)
    try:
        sync(ROOT.parent)
        ctx.mkdir(mode=0o700)
        sync(ROOT)
        meta=dict(ticket=ticket,host=module.HOST,root=str(ROOT),root_id=identity(ROOT),custody_id=identity(ctx))
        service=Locker(ctx,meta,req)
        kw=dict(owner_sha=OWNER,permit_sha=ticket['grant'],program_sha=COLLECT)
        lock,seal=module.collect(service,**kw)
        need(lock==service.lock and seal==service.sealed)
        groups=module.verify((ctx/'receipt.json').read_bytes(),lock_sha=lock,receipt_sha=seal,**kw)
        need(tuple(groups)==module.GROUPS and len(groups)==9 and identity(ROOT)==meta['root_id']
             and identity(ctx)==meta['custody_id'] and sha((ctx/'reserved.json').read_bytes())==lock)
        result=dict(meta,lock_sha=lock,receipt_sha=seal,status='MATCHED',completed_ns=time.time_ns())
        done=put(ctx/'done.json',pack(result))
        print(pack(dict(result,done_sha=done)).decode('ascii'),flush=True)
    except BaseException:
        if ctx.is_dir() and not ctx.is_symlink():
            put(ctx/'STOP',pack(dict(issue=ISSUE,stopped_ns=time.time_ns())))
        raise
