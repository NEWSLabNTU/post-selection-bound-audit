"""29Q3 holder only. The original release and same-attempt lock authenticate inputs.
No dispatch. In-memory deploy_q2, separate install and clean parent processes."""
import os,sys,stat,types
from pathlib import Path
from hashlib import sha256
from threading import Lock
ZPIN='6d6b8f26f2a232f23879d324f77ded1697c14430198a0595be7d42a894b4264a'
OPIN='dd8790f9bd51e6e52e56688d2aed7dd7c86df8897833adad531fb40a04d735f1'
BASE=Path('/home/thsxw/P12_ND_29O01')
TARGET=BASE/'P12_ND_29Q13'/'support_q3'
ROOT=BASE/'t5'
ONCE=Lock()
def need(x,k):
    if not x: raise ValueError(k)
def h(b):return sha256(b).hexdigest()
def load(raw,pin,name):
    need(type(raw) is bytes and h(raw)==pin,'software')
    m=types.ModuleType(name)
    exec(compile(raw,name+'.py','exec',dont_inherit=True),vars(m))
    return m
def image(Z,files,outer):
    rows=Z.verify_bytes(files)
    need(h(outer)==OPIN,'outer')
    return {'parent/'+k:b for k,b in rows.items()}|{'outer.py':outer}
def budget(Z,files,outer,unit):
    need(h(outer)==OPIN,'outer')
    b,n=Z.measure(files,unit,frozenset())
    return b+((len(outer)+unit-1)//unit+4)*unit,n+3
def directory(p):
    s=p.lstat()
    need(p.is_absolute() and p.resolve(strict=True)==p and stat.S_ISDIR(s.st_mode),'directory')
    if os.name=='posix':
        need(s.st_uid==os.getuid()!=0 and stat.S_IMODE(s.st_mode)==0o700,'owner')
    return s.st_dev,s.st_ino
def readback(p,pin):
    need(p.resolve(strict=True)==p,'alias')
    info=p.lstat()
    need(stat.S_ISREG(info.st_mode) and info.st_nlink==1,'type')
    if os.name=='posix':
        need(info.st_uid==os.getuid() and stat.S_IMODE(info.st_mode)==0o600,'mode')
    with p.open('rb') as f:
        need(os.path.samestat(info,os.fstat(f.fileno())),'identity')
        raw=f.read()
    need(h(raw)==pin,'readback')
    return raw
def verify(Z,target):
    directory(target)
    directory(target/'parent')
    need(set(os.listdir(target))=={'parent','outer.py'} and
         set(os.listdir(target/'parent'))==set(Z.BUNDLE),'inventory')
    files={n:readback(target/'parent'/n,pin) for n,(_,pin) in Z.BUNDLE.items()}
    outer=readback(target/'outer.py',OPIN)
    return image(Z,files,outer)
def place(Z,base,files,outer):
    rows=image(Z,files,outer)
    original=directory(base)
    target=base/TARGET.name
    need(not os.path.lexists(target),'occupied')
    target.mkdir(mode=0o700)
    identity=directory(target)
    parent=target/'parent'
    parent.mkdir(mode=0o700)
    family=directory(parent)
    for key,b in rows.items():
        p=target/key
        with os.fdopen(os.open(p,os.O_CREAT|os.O_EXCL|os.O_WRONLY|getattr(os,'O_NOFOLLOW',0)|
                               getattr(os,'O_BINARY',0),0o600),'wb') as f:
            need(f.write(b)==len(b),'short')
            f.flush()
            os.fsync(f.fileno())
    need(verify(Z,target)==rows,'tree')
    need((original,identity,family)==tuple(map(directory,(base,target,parent))),'chain')
    return {k:(len(b),h(b)) for k,b in rows.items()}
def expect(Z):
    return {'parent/'+n:pin for n,(_,pin) in Z.BUNDLE.items()}|{'outer.py':OPIN}
def receipt(Z,readback_map):
    need(type(readback_map) is dict and readback_map==expect(Z),'support-receipt')
def fresh(z_bytes,readback_map):
    need(ONCE.acquire(False) and sys.platform=='linux' and sys.flags.isolated
         and sys.dont_write_bytecode and __debug__ and os.getuid()==os.geteuid()==1000090,'fresh')
    need(os.uname().nodename.split('.')[0]=='newslab-server-241','site')
    need(not any(k in os.environ for k in ('P12Q_SEND','P12Q_RECEIVE')),'inherited')
    Z=load(z_bytes,ZPIN,'deploy_q2')
    receipt(Z,readback_map)
    directory(BASE)
    directory(ROOT)
    return Z
def private(*,z_bytes,readback_map,sealed,committed_growth,approved_fields,approved_index,approved_trust):
    Z=fresh(z_bytes,readback_map)
    O=load(verify(Z,TARGET)['outer.py'],OPIN,'nd_outer')
    need(sealed['root']==str(ROOT),'root')
    return O.install(sealed=sealed,committed_growth=committed_growth,
           approved_fields=approved_fields,approved_index=approved_index,approved_trust=approved_trust)
def clean(*,z_bytes,readback_map,installed_pair,approved_pair,attempt,bill,table,parent_map,
          index,approved_fields,g,witness,terms,trust,grant_bytes,grant_cap,append,account):
    Z=fresh(z_bytes,readback_map)
    need(installed_pair==approved_pair and callable(append) and callable(account),'receipt')
    directory(TARGET)
    directory(TARGET/'parent')
    need(set(os.listdir(TARGET/'parent'))==set(Z.BUNDLE),'inventory')
    for n,(_,pin) in Z.BUNDLE.items():readback(TARGET/'parent'/n,pin)
    return Z.start(parent_home=str(TARGET/'parent'),independent_pin=Z.BUNDLE[Z.LIVE][1],
          root=str(ROOT),entry_pair=installed_pair,attempt=attempt,bill=bill,table=table,
          parent_map=parent_map,index=index,approved_fields=approved_fields,g=g,
          witness=witness,terms=terms,trust=trust,grant_bytes=grant_bytes,grant_cap=grant_cap,
          append=append,account=account)
