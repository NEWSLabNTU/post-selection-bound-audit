set -eu
date -Is
hostname
id -un
/usr/bin/python3 -IBS - <<'PY'
"""Read only. Scope is own UID/primary GID, original private parents on 118 and 241."""
import ctypes,errno,json,os,pwd,socket,stat,subprocess
from pathlib import Path
PARENTS={'newslab-118-server':[('/home/thsxw','/dev/nvme0n1p2'),('/mnt/renegade/thsxw','/dev/nvme1n1p1')],
         'newslab-server-241':[('/home/thsxw/womd_recv_v1','/dev/sdb1')]}
def volume(p,device):
    dev,fs,opts=subprocess.check_output(['findmnt','-no','SOURCE,FSTYPE,OPTIONS','-T',p],text=True).split()
    path=Path(p)
    a=path.stat()
    mount=(path.resolve(strict=True)==path and stat.S_ISDIR(a.st_mode) and a.st_uid==os.getuid()
           and dev==device and fs=='ext4' and 'quota' not in opts and 'rw' in opts.split(',')
           and os.access(p,os.W_OK|os.X_OK) and a.st_dev==os.stat(dev).st_rdev)
    result=[]
    if mount:
        lib=ctypes.CDLL(None,use_errno=True)
        for kind,who in enumerate((os.getuid(),os.getgid())):
            ctypes.set_errno(0)
            rc=lib.quotactl((0x800007<<8)|kind,dev.encode(),who,ctypes.create_string_buffer(256))
            result.append([rc,errno.errorcode.get(ctypes.get_errno()) if rc else 'active'])
    v=os.statvfs(p)
    expected=[[-1,'ESRCH'],[-1,'ESRCH']]
    return dict(path=p,device=dev,fs=fs,options=opts,mount=mount,observed=result,expected=expected,
                site_criterion=mount and result==expected,available=v.f_bavail*v.f_frsize,
                free_inodes=v.f_favail,block=v.f_frsize)
def current():
    host=socket.gethostname()
    if pwd.getpwuid(os.getuid()).pw_name!='thsxw' or host not in PARENTS:raise ValueError('host')
    return [volume(p,d) for p,d in PARENTS[host]]
assert socket.gethostname()=='newslab-server-241'
print(json.dumps(current()))
target=Path('/home/thsxw/womd_recv_v1/densetnt_b_cl1308')
print('target_exists',os.path.lexists(target))
for fn in ('/usr/bin/python3','/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'):
    print('interpreter_exists_executable',Path(fn).is_file() and os.access(fn,os.X_OK))
from pathlib import Path
import os,stat,hashlib,subprocess,socket,time
M=Path('/home/thsxw/labdrive_home')
D=M/'CL1313_private.ZJKolBez'
R=D/'DenseTNT_AB'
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
    need(v.f_bavail*v.f_frsize>=32*10**9)
    return v.f_bavail*v.f_frsize
def describe(p):
    a=p.lstat()
    return (a.st_uid,oct(stat.S_IMODE(a.st_mode)),stat.S_ISDIR(a.st_mode),p.resolve(strict=True)==p,os.access(p,7))
def domain():
    free=site()
    for p in (D,R):
        x=describe(p)
        need(x[0]==1000090 and all(x[2:]) and p.stat().st_dev==M.stat().st_dev)
    return free
print('Lab_Dense_site_gross',domain(),'block',os.statvfs(R).f_frsize,'available_inodes',os.statvfs(R).f_favail)
print('cpu_count',len(os.sched_getaffinity(0)),'load',os.getloadavg(),'mem_available_kB',next(int(x.split()[1]) for x in Path('/proc/meminfo').read_text().splitlines() if x.startswith('MemAvailable:')))
PY
date -Is
