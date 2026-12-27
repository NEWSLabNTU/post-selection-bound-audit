import os,stat,hashlib,json,time,sys
from pathlib import Path
from hashlib import sha256
PIN='c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9'
H=Path('/home/thsxw')
E=Path('/mnt/evo/thsxw')
RUN=H/'mtr_womd_first_read_run1'
KIT=H/'mtr_womd_first_read_5'
SPARE=E/'mtr_womd_first_read_run1_spare'
FIX='signed/CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261225.md'
CORR='b0fa36a346192385139e420d2ecefbf25c1aa9f05e32ab2ec5924ddda44c2be0'
def need(ok,why):
    if not ok: raise ValueError(why)
def digest(b):return sha256(b).hexdigest()
def identity():
    import pwd
    need(os.uname().nodename=='newslab-server-241' and os.getuid()==os.geteuid()==1000090 and pwd.getpwuid(1000090).pw_name=='thsxw','identity')
    need(not os.getenv('CUDA_VISIBLE_DEVICES') and 'FIRST_READ_PACE' not in os.environ,'environment')
    print('241',time.time_ns(),flush=True)
def directory(p,private=True):
    a=p.lstat()
    need(stat.S_ISDIR(a.st_mode) and p.resolve()==p,'directory')
    if os.name=='posix':need(a.st_uid==os.getuid() and (not private or stat.S_IMODE(a.st_mode)==0o700),'directory owner or mode')
def secure(p):
    a=p.lstat()
    need(stat.S_ISREG(a.st_mode) and a.st_nlink==1 and p.resolve()==p,'file')
    if os.name=='posix':need(a.st_uid==os.getuid() and stat.S_IMODE(a.st_mode)==0o600,'file owner or mode')
    with os.fdopen(os.open(p,os.O_RDONLY|getattr(os,'O_NOFOLLOW',0)|getattr(os,'O_BINARY',0)),'rb') as f:
        need(os.path.samestat(a,os.fstat(f.fileno())),'descriptor')
        b=f.read()
    z=p.lstat()
    need(os.path.samestat(a,z) and len(b)==a.st_size==z.st_size and a.st_mtime_ns==z.st_mtime_ns,'file drift')
    return b
import base64,zlib
def unpack(data,seal):
    need(digest(data)==seal,'data pin')
    pairs=json.loads(zlib.decompress(data))
    need(len(pairs)==88,'file count')
    content={}
    for name,token in pairs.items():
        need(not name.startswith('/') and all(s not in ('','.','..') for s in name.split('/')) and '\\' not in name,'unsafe name')
        content[name]=base64.b64decode(token,validate=True)
    need(digest(content['RELEASE.json'])==PIN,'release')
    rel=json.loads(content['RELEASE.json'])
    expected={'code/'+n:h for n,h in rel['code'].items()}
    expected.update(SUPPLEMENT)
    expected['RELEASE.json']=PIN
    need(len(rel['code'])==81 and len(expected)==88 and FIX not in expected and expected=={n:digest(b) for n,b in content.items()},'manifest')
    return content
def syncdir(p):
    if os.name=='posix':
        fd=os.open(p,os.O_RDONLY|os.O_DIRECTORY)
        try:os.fsync(fd)
        finally:os.close(fd)
def install(content,run,kit,spare):
    directory(run.parent,False)
    directory(spare.parent,False)
    directory(run)
    directory(run/'signed')
    need(digest(secure(run/FIX))==CORR,'correction')
    need(set((run/'signed').iterdir())=={run/FIX},'signed occupied')
    need(not any(p.name.startswith('root.making_') for p in run.iterdir()),'prior work')
    for p in [kit/'code',spare,run/'watch',run/'parent.txt',run/'root',run/'root.USED',run/'RELEASE.json']:
        need(not os.path.lexists(p),'occupied')
    if os.path.lexists(kit):directory(kit)
    else:kit.mkdir(0o700)
    directory(kit)
    def target(n):return (kit if n.startswith('code/') else run)/n
    paths={target(n):n for n in content}
    need(len(paths)==88 and not any(os.path.lexists(p) for p in paths),'target')
    dirs={spare}
    for p in paths:
        for q in p.parents:
            if q in (kit,run,run/'signed'):break
            dirs.add(q)
    for q in sorted(dirs,key=lambda q:(len(q.parts),str(q))):
        q.mkdir(0o700)
        directory(q)
        syncdir(q.parent)
    for p,n in sorted(paths.items(),key=lambda pair:(pair[1]=='RELEASE.json',pair[1])):
        with p.open('xb') as f:
            need(f.write(content[n])==len(content[n]),'short write')
            f.flush()
            os.fsync(f.fileno())
        need(secure(p)==content[n],'readback')
        syncdir(p.parent)
    for q in [kit/'code',run/'watch',run/'signed',spare]:
        actual=set(q.rglob('*'))
        wanted={p for p in set(paths)|dirs|{run/FIX} if q in p.parents}
        need(actual==wanted,'directory contents')
    for p,n in paths.items():
        z=secure(p)
        need(z==content[n],'postverify')
        print(n,'observed',digest(z),'expected',digest(content[n]))
    need(digest(secure(run/FIX))==CORR,'correction changed')
    need(not os.path.lexists(run/'root'),'root')
    print('correction observed',CORR,'expected',CORR)
    print('read back 88 new, 1 retained; spare empty; no study process started',PIN)
