"""Original 241, W06 only. No remote transport, no listing and no issuance."""
import os,sys,time,stat,hashlib,json,socket,pwd,resource,re
from pathlib import Path
from types import SimpleNamespace as NS

HOME=Path('/home/thsxw/WF_W06_30H')
UID=1000090
OWNER='bf11e6d504751cd3503fca614126088f577edf6b047a776f2f8ef299a252190b'
PLAN='f0e9a6d0a5635ef52cf77cd051eddc09f6a50d9e6ed330cd39f0814a0bec6ed5'
SCOPE='8298a50555446008a14da80e79e3b978c4b80c6f36d51b27b64f2863bb5d8c20'
STEPS=('06','07','08','pool')
def need(v,tag='binding'):
    if not v:raise ValueError(tag)
def keys(d,names):
    need(type(d) is dict and set(d)==set(names.split()),'fields')
def sha(b):return hashlib.sha256(b).hexdigest()
def pin(s):return type(s) is str and bool(re.fullmatch('[0-9a-f]{64}',s)) and len(set(s))>1
def wire(x):
    return json.dumps(x,allow_nan=False,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def clean(p):
    need(p.is_absolute() and p.resolve(strict=True)==p,'absolute')
    return p
def safe(p):
    s=clean(p).lstat()
    need(stat.S_ISDIR(s.st_mode) and s.st_uid==UID and stat.S_IMODE(s.st_mode)==0o700,'private')
    return s.st_dev,s.st_ino
def pairs(x):
    d=dict(x)
    need(len(d)==len(x),'duplicate')
    return d
def parse(b):
    return json.loads(b,object_pairs_hook=pairs,parse_constant=lambda a:need(False,'nan'))
def stamp(s):return s.st_dev,s.st_ino,s.st_size,s.st_ctime_ns,s.st_mtime_ns
def read(p,h,length=None,private=False):
    need(pin(h),'pin')
    with os.fdopen(os.open(clean(p),os.O_RDONLY|os.O_NOFOLLOW|os.O_CLOEXEC|os.O_NONBLOCK),'rb') as f:
        s=os.fstat(f.fileno())
        need(stat.S_ISREG(s.st_mode) and s.st_size>0 and (length is None or length==s.st_size),'size')
        if private:need(s.st_uid==UID and s.st_nlink==1 and not s.st_mode&0o077,'private-input')
        b=f.read()
        need(s.st_size==len(b) and stamp(s)==stamp(os.fstat(f.fileno()))==stamp(p.lstat())
             and sha(b)==h,'source')
    return b
def sync(d):
    fd=os.open(d,os.O_DIRECTORY|os.O_NOFOLLOW|os.O_RDONLY)
    try:os.fsync(fd)
    finally:os.close(fd)
def put(d,name,body):
    safe(d)
    data=wire(body)+b'\n'
    with (d/name).open('xb') as f:
        need(f.write(data)==len(data),'write')
        f.flush()
        os.fsync(f.fileno())
    sync(d)
    h=sha(data)
    need(read(d/name,h,len(data),True)==data,'readback')
    return h

def claim(d,role,order,h):
    # Directory name is fixed by the experiment and physical seed. Never by ticket id.
    need(role in STEPS and order['role']==role,'role')
    job=d/('W06-'+role)
    os.mkdir(job,0o700)
    sync(d)
    put(job,'claim.json',dict(role=role,order=h,pid=os.getpid(),start_ns=time.time_ns(),
          born=Path('/proc/self/stat').read_text().rsplit(')',1)[1].split()[19],downstream_release=False))
    return job

def timely(o):
    need(type(o['start']) is type(o['until']) is int and o['start']<=time.time_ns()<o['until'],'window')

def pre(role,h):
    from frozen.p5_cpu import PY,EXE
    need(role in STEPS and Path(sys.argv[0])==HOME/('pool.pyz' if role=='pool' else 'w06.pyz') and pin(h) and sys.flags.isolated and sys.dont_write_bytecode
         and not sys.flags.optimize and sys.executable==PY and sha(Path(PY).read_bytes())==EXE)
    need(os.getuid()==os.geteuid()==UID and pwd.getpwuid(UID).pw_name=='thsxw'
         and socket.gethostname()=='newslab-server-241' and resource.getrlimit(resource.RLIMIT_CORE)[0]==0
         and os.getenv('CUDA_VISIBLE_DEVICES')=='' and not os.getenv('LD_PRELOAD') and not os.getenv('LD_LIBRARY_PATH'))
    os.umask(0o077)
    anchor=safe(HOME)
    safe(HOME/'orders')
    d=HOME/'once'
    parent=safe(d)
    o=parse(read(HOME/'orders'/(role+'.json'),h,private=True))
    keys(o,'owner scope plan role program custody start until once exclusive original unused unrevoked offline downstream_release')
    need((o['owner'],o['scope'],o['plan'],o['role'])==(OWNER,SCOPE,PLAN,role))
    need(all(o[k] is True for k in ('once','exclusive','original','unused','unrevoked','offline'))
         and o['downstream_release'] is False and pin(o['custody']))
    read(HOME/('pool.pyz' if role=='pool' else 'w06.pyz'),o['program'])
    timely(o)
    need(anchor==safe(HOME) and parent==safe(d))
    return claim(d,role,o,h),o

def work(role,h,job,o):
    # Standard streams are already closed to research output. Keep no traceback or values.
    mark='custody'
    try:
        safe(HOME/'keeper')
        raw=read(HOME/'keeper'/(role+'.json'),o['custody'],private=True)
        a=parse(raw)
        need(a['role']==role and a['owner']==OWNER)
        if role=='pool':
            from reduce_h import combine
            mark='pool'
            result=combine(a,job,o)
        else:
            import seed_h
            mark='admit'
            admitted=seed_h.admit(int('202610'+role),a)
            mark='predictions'
            prepared=seed_h.prepare(admitted)
            mark='runtime'
            target=seed_h.targets(admitted)
            timely(o)
            mark='record'
            put(job,'before_target.json',dict(order=h,seed=admitted.seed,mode=a['mode'],
                  gates=a['gates'],checks=a['checks'],utc_ns=time.time_ns(),pid=os.getpid()))
            timely(o)
            mark='single_pass'
            result=seed_h.score_once(admitted,prepared,target,job)
        mark='commit'
        put(job,'commit.json',dict(role=role,order=h,program=o['program'],outputs=result,
              done_ns=time.time_ns(),pid=os.getpid(),downstream_release=False))
        return 0
    except BaseException as e:
        frames=[]
        tb=e.__traceback__
        while tb:
            f=Path(tb.tb_frame.f_code.co_filename).name
            if f in ('access_h.py','seed_h.py','projection_j.py','source_h.py','reduce_h.py','wire28k.py','bridge28k.py','paired28j.py'):
                frames.append([f,tb.tb_lineno])
            tb=tb.tb_next
        put(job,'HOLD.json',dict(stage=mark,frames=frames,utc_ns=time.time_ns()))
        return 71

def take_payload():
    global _held
    value,_held=_held,None
    need(type(value) is bytes)
    return value

def main():
    global _held
    role,h=sys.argv[1:]
    job,o=pre(role,h)
    # The worker gets neither a console nor an open administrative pipe.
    pid=os.fork()
    if not pid:
        try:
            import projection_j
            need(role!='pool' and stat.S_ISFIFO(os.fstat(0).st_mode))
            _held=sys.stdin.buffer.read(projection_j.LIMIT+1)
            need(0<len(_held)<=projection_j.LIMIT)
            fd=os.open('/dev/null',os.O_RDWR)
            for n in range(3):os.dup2(fd,n)
            os.closerange(3,1048576)
            rc=work(role,h,job,o)
        except BaseException:rc=72
        os._exit(rc)
    w,s=os.waitpid(pid,0)
    need(w==pid)
    rc=os.waitstatus_to_exitcode(s)
    item=dict(child=pid,wait=s,rc=rc,role=role,order=h,time_ns=time.time_ns(),downstream_release=False)
    if rc==0:
        p=job/'commit.json'
        b=clean(p).read_bytes()
        c=parse(b)
        need(c['order']==h and c['role']==role and c['pid']==pid and c['downstream_release'] is False)
        item['commit']=sha(b)
    put(job,'EXIT.json',item)
    return 0 if rc==0 else 73
