nvidia-smi --query-gpu=index,utilization.gpu --format=csv,noheader
set -eu
date -Is
test "$(id -un)" = thsxw
test "$(hostname)" = newslab-118-server
umask 077
ulimit -c 0
/usr/bin/python3 -IB - <<'PY'
from pathlib import Path
import os,stat,hashlib,subprocess,socket,time
M=Path('/home/thsxw/labdrive_home')
D=M/'ndpnet_densetnt_evalprep_20261203'
R=D/'DenseTNT_CL1313'
def need(ok):
    if not ok:raise ValueError('HOLD')
def col(k):return subprocess.check_output(['/usr/bin/findmnt','-rn','-M',str(M),'-o',k]).rstrip(b'\n')
def site():
    need(os.getuid()==os.geteuid()==1000090)
    need(hashlib.sha256(col('SOURCE')).hexdigest()=='584ff93215d598bd3f4c3893e25355c9f6a7de929b6522ad620f37fba7aa5097')
    need(col('FSTYPE')==b'fuse.sshfs' and col('TARGET')==os.fsencode(M))
    opts=col('OPTIONS').split(b',')
    need(b'rw' in opts and b'allow_other' not in opts)
    for p in (M,D):
        need(p.resolve(strict=True)==p and p.is_dir() and p.stat().st_uid==os.getuid() and os.access(p,7))
    v=os.statvfs(D)
    need(v.f_bavail*v.f_frsize>=2**30)
    return v.f_bavail*v.f_frsize
def describe(p):
    a=p.lstat()
    return (a.st_uid,oct(stat.S_IMODE(a.st_mode)),stat.S_ISDIR(a.st_mode),p.resolve(strict=True)==p,os.access(p,7))
t=Path('/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1.tar')
d=D/'native_history_complete_v1.tar'
want='83db559aaeb17960ea9e345d8c14c1fd52449a1a7119bb7d71e3578bd71aa794'
def identity(a):
    need(stat.S_ISREG(a.st_mode) and a.st_nlink==1 and a.st_uid==os.getuid() and a.st_size==2661324800)
    return (a.st_dev,a.st_ino,a.st_size,a.st_mtime_ns,a.st_ctime_ns,a.st_blocks)
def quiet():
    need(os.getloadavg()[0] < os.cpu_count()/2)
    print('load',os.getloadavg(),flush=True)
    need(t.resolve(strict=True)==t and d.resolve(strict=True)==d and t.parent.stat().st_uid==os.getuid())
    a=t.lstat()
    need(a.st_dev==os.stat('/mnt/renegade').st_dev)
    import shutil
    print('fuser available',bool(shutil.which('fuser')))
    if shutil.which('fuser'):
        p=subprocess.run(['fuser','-s',str(t)],capture_output=True)
        print('fuser',p.returncode,len(p.stderr))
        need(p.returncode==1 and not p.stderr)
    else:raise RuntimeError('unknown use')
    return identity(a)
def verify(p):
    meta=identity(p.lstat())
    h=hashlib.sha256()
    n=0
    with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW),'rb') as f:
        need(identity(os.fstat(f.fileno()))==meta)
        while True:
            b=f.read(1048576)
            if not b:break
            h.update(b)
            n+=len(b)
            time.sleep(0.018)
        need(identity(os.fstat(f.fileno()))==meta)
    print(p,meta,'bytes',n,'observed',h.hexdigest(),'expected',want,flush=True)
    need(n==meta[2] and h.hexdigest()==want and identity(p.lstat())==meta)
    return meta
def free(p):
    s=os.statvfs(p)
    return s.f_bavail*s.f_frsize
def space():
    f=free('/home/thsxw'),free(t.parent)
    print('free',f,flush=True)
    return sum(f)
print('available labdrive',site(),flush=True)
os.nice(15)
pinned=(66305,19923105,2661324800,1796269732819561532,1796269732819561532,5197968)
need(t.name=='native_v1.tar' and quiet()==pinned)
if space()>=104916584840:
    print('NO NEED RETAIN')
else:
    need(verify(t)==pinned)
    observed=verify(d)
    need(observed==identity(d.lstat()))
    need(site()>0 and quiet()==pinned)
    fd=os.open(t.parent,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
    try:
        need(os.path.samestat(os.fstat(fd),t.parent.stat()))
        before=space()
        if before>=104916584840:
            print('NO NEED RETAIN')
        else:
            print('archive retained',d,want,'duplicate',t,flush=True)
            need(identity(os.stat('native_v1.tar',dir_fd=fd,follow_symlinks=False))==pinned)
            os.unlink('native_v1.tar',dir_fd=fd)
            os.fsync(fd)
            need(not os.path.lexists(t) and identity(d.lstat())==observed)
            print('released blocks bytes',pinned[-1]*512,'net change',space()-before,flush=True)
    finally:os.close(fd)

PY
date -Is
