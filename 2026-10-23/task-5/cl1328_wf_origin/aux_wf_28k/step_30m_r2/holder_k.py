"""Original 241 keeper. Authenticated caller only. No general purpose command line."""
import hashlib,io,os,sys,stat,socket,time,zipfile,json,re
from pathlib import Path
from contract_h import ROLES,need,sha,pin,encode,keys,SCOPE_K,ANSWER_K
import order_h as wf
from anchor_k import RELEASE,ROOT
HOME=Path('/home/thsxw/WF_W06_30H')
HOST='newslab-server-241'
UID=1000090
SHELL='eef53680035745683ffc042a6f2dbf327fb6d97d2d7aa89530b18bae27461f46'
PY='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
EXE='181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8'

def _dir(p):
    s=p.lstat()
    need(p.resolve(strict=True)==p and stat.S_ISDIR(s.st_mode) and
         stat.S_IMODE(s.st_mode)==0o700 and s.st_uid==UID)
    return s.st_dev,s.st_ino

def _binary(p,h):
    s=p.lstat()
    need(stat.S_ISREG(s.st_mode) and s.st_uid==UID and s.st_nlink==1 and
         s.st_mode&0o022==0 and p.resolve(strict=True)==p)
    b=p.read_bytes()
    need(sha(b)==h)
    return b

def _put(d,leaf,b):
    # Exclusive creation, private permissions and exact same-object readback. Nothing is cleaned up on failure.
    fd=os.open(d,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW|os.O_CLOEXEC)
    try:
        d0=os.fstat(fd)
        need((d0.st_dev,d0.st_ino)==_dir(d))
        f=os.open(leaf,os.O_RDWR|os.O_CREAT|os.O_EXCL|os.O_CLOEXEC|os.O_NOFOLLOW,0o600,dir_fd=fd)
        with os.fdopen(f,'w+b') as out:
            need(out.write(b)==len(b))
            out.flush()
            os.fsync(out.fileno())
            out.seek(0)
            need(out.read()==b)
            s=os.fstat(out.fileno())
            t=os.stat(leaf,dir_fd=fd,follow_symlinks=False)
            need((s.st_dev,s.st_ino)==(t.st_dev,t.st_ino) and s.st_uid==UID and
                 s.st_nlink==1 and stat.S_IMODE(s.st_mode)==0o600)
        os.fsync(fd)
    finally:os.close(fd)

def host():
    import resource,pwd
    need(sys.platform=='linux' and socket.gethostname()==HOST and os.getuid()==os.geteuid()==UID)
    need(pwd.getpwuid(UID).pw_name=='thsxw' and resource.getrlimit(resource.RLIMIT_CORE)[0]==0)
    need(sys.executable==PY and sha(Path(PY).read_bytes())==EXE and
         sys.flags.isolated and sys.dont_write_bytecode and not sys.flags.optimize)
    need(os.getenv('CUDA_VISIBLE_DEVICES')=='' and not os.getenv('LD_PRELOAD') and not os.getenv('LD_LIBRARY_PATH'))
    os.umask(0o077)

def roots():
    return tuple(map(_dir,(HOME,HOME/'orders',HOME/'keeper',HOME/'once')))


ONCE=HOME/'once'
BATCH=ONCE/'W06-K'
PIPE=BATCH/'notify'
def available(role):
    need(role in ROLES)
    for p in (ONCE/('W06-'+role),ONCE/('W06-'+role+'.outer')):
        absent(p)

def absent(p):
    try:p.lstat()
    except FileNotFoundError:return
    raise ValueError('occupied')

def software():
    _binary(HOME/'seed_m.sh',SHELL)
    return _binary(HOME/'w06_m.pyz',wf.PROGRAM)
def disposition(role,h,outer,claim,before,hold,done):
    """No inference of an unused issue from absence. EXIT binds the worker to its verified commit."""
    need(role in ROLES and pin(h) and not hold)
    if outer is None:
        need(claim is done is None and not before)
        return 'UNCONFIRMED'
    m=re.fullmatch(rb'START '+role.encode()+rb' ([1-9][0-9]*)\n(?:OUTER '+role.encode()+rb' (0)\n)?',outer)
    need(m is not None)
    closed=m[2] is not None
    if claim is None:
        need(not closed and not before and done is None)
        return 'START_ONLY'
    need(claim['role']==role and claim['order']==h and claim['downstream_release'] is False)
    need(type(claim['pid']) is int and claim['pid']>0 and type(claim['born']) is str and claim['born'].isdigit())
    if done is None:
        need(not closed)
        return 'PRETARGET_RECORDED' if before else 'CLAIM_RECORDED'
    need(before and done['role']==role and done['order']==h and done['downstream_release'] is False)
    need(type(done['rc']) is type(done['wait']) is int and done['rc']==done['wait']==0)
    need(type(done['child']) is int and done['child']>0 and done['child']!=claim['pid'] and pin(done['commit']))
    need(type(claim['start_ns']) is type(done['time_ns']) is int and 0<claim['start_ns']<=done['time_ns'])
    return 'EXIT_CHAIN_OK' if closed else 'WAITED_ONLY'

def _tag(s):
    return s.st_dev,s.st_ino,s.st_size,s.st_mtime_ns,s.st_ctime_ns

def _marker(p,read=False):
    try:s=p.lstat()
    except FileNotFoundError:return None if read else False
    need(stat.S_ISREG(s.st_mode) and s.st_uid==UID and s.st_nlink==1 and not s.st_mode&0o077)
    if not read:return True
    need(0<s.st_size<=4096 and p.resolve(strict=True)==p)
    with os.fdopen(os.open(p,os.O_RDONLY|os.O_CLOEXEC|os.O_NOFOLLOW|os.O_NONBLOCK),'rb') as f:
        need(_tag(os.fstat(f.fileno()))==_tag(s))
        b=f.read(4097)
        need(len(b)==s.st_size and _tag(os.fstat(f.fileno()))==_tag(s)==_tag(p.lstat()))
    return b

def _admin(p):
    b=_marker(p,True)
    if b is None:return None
    d=json.loads(b)
    need(type(d) is dict and (json.dumps(d,sort_keys=True,allow_nan=False,separators=(',',':'))+'\n').encode()==b)
    return d

def once_after_submission(role,approved_sha256):
    """Caller holds sole administrative check authority. Never opens commit, gates, targets or grids."""
    try:
        host()
        need(role in ROLES and pin(approved_sha256))
        r=roots()
        need(_marker(HOME/'orders'/(role+'.approved'),True)==approved_sha256.encode('ascii')+b'\n')
        job=HOME/'once'/('W06-'+role)
        outer=_marker(HOME/'once'/('W06-'+role+'.outer'),True)
        try:job.lstat()
        except FileNotFoundError:
            need(r==roots())
            return disposition(role,approved_sha256,outer,None,False,False,None)
        tag=_dir(job)
        claim=_admin(job/'claim.json')
        before=_marker(job/'before_target.json')
        done=_admin(job/'EXIT.json')
        hold=_marker(job/'HOLD.json')
        need(r==roots() and tag==_dir(job))
        return disposition(role,approved_sha256,outer,claim,before,hold,done)
    except BaseException:return 'HOLD'
