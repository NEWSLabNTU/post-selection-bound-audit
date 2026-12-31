"""Sidecar only. Original protected owner under the single issued lock."""
import os,stat,types
from pathlib import Path
from hashlib import sha256
BASE=Path('/home/thsxw/P12_ND_29O01')
ROOT=BASE/'t5'
SIDE=BASE/'P12_ND_29Q13'/'side_q4'
PINS={'service_q3.py':'6058749358eb0199aa398c07197c502ee88269a89ce602ba15c1b06f66389ba3',
      'worker_q3.py':'dfcfdeefa75a2b8857c946cc8e95b09bfb4b12cfe7c4d18b20251034eeba0562',
      'deploy_q2.py':'6d6b8f26f2a232f23879d324f77ded1697c14430198a0595be7d42a894b4264a'}
def need(ok,k):
    if not ok:raise ValueError(k)
def h(b):return sha256(b).hexdigest()
def exact(files):
    need(type(files) is dict and set(files)==set(PINS),'inventory')
    for n,pin in PINS.items():
        need(type(files[n]) is bytes and h(files[n])==pin,'pin')
def directory(path):
    s=path.lstat()
    need(path.is_absolute() and path.resolve(strict=True)==path and stat.S_ISDIR(s.st_mode),'directory')
    if os.name=='posix':
        need(s.st_uid==os.getuid()!=0 and stat.S_IMODE(s.st_mode)==0o700,'owner')
    return s.st_dev,s.st_ino
def verify(folder):
    first=directory(folder)
    need(set(os.listdir(folder))==set(PINS),'inventory')
    files={}
    for n in PINS:
        path=folder/n
        info=path.lstat()
        need(stat.S_ISREG(info.st_mode) and info.st_nlink==1 and path.resolve(strict=True)==path,'link')
        if os.name=='posix':
            need(info.st_uid==os.getuid()!=0 and stat.S_IMODE(info.st_mode)==0o400,'mode')
        with path.open('rb') as f:
            need(os.path.samestat(os.fstat(f.fileno()),info),'identity')
            files[n]=f.read()
    exact(files)
    need(directory(folder)==first,'chain')
    return files
def place(base,files):
    exact(files)
    identity=directory(base)
    folder=base/SIDE.name
    need(not os.path.lexists(folder),'occupied')
    folder.mkdir(mode=0o700)
    key=directory(folder)
    for n,raw in files.items():
        fd=os.open(folder/n,os.O_WRONLY|os.O_CREAT|os.O_EXCL|getattr(os,'O_NOFOLLOW',0)|getattr(os,'O_BINARY',0),0o400)
        with os.fdopen(fd,'wb') as f:
            need(f.write(raw)==len(raw),'short')
            f.flush()
            os.fsync(f.fileno())
    need(verify(folder)==files and key==directory(folder) and identity==directory(base),'readback')
    if os.name=='posix':
        for p in (folder,base):
            fd=os.open(p,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
            try:os.fsync(fd)
            finally:os.close(fd)
    return dict(PINS)
def cost(files,unit):
    exact(files)
    need(type(unit) is int and unit>0,'unit')
    return sum(((len(b)+unit-1)//unit)*unit for b in files.values())+2*unit,4
def service(folder,receipt):
    need(type(receipt) is dict and receipt==PINS,'receipt')
    files=verify(folder)
    m=types.ModuleType('signed_nd_q3')
    m.__file__=str(folder/'service_q3.py')
    exec(compile(files['service_q3.py'],m.__file__,'exec',dont_inherit=True),vars(m))
    return m,files
