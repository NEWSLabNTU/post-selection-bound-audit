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
if __name__=='__main__':print(json.dumps(current(),sort_keys=True))
PY
date -Is
cd /home/thsxw/dense_B1_cl1306/all && { for f in 20261006.0/windows 20261006.1/windows 20261007.0/windows 20261007.1/windows 20261008.0/windows 20261008.1/windows; do if test -f "$f"; then LC_ALL=C awk -F'[][]' '/"placement":\[/ { c=split($2,x,",");if(c!=5 || x[3]!~/^[0-9]+$/ || x[5]!~/^[01]$/){bad++;next} w++;a+=x[3]; b[x[5]]+=4096*int((5845*x[3]+4095)/4096)} END {printf "%s w=%d a=%d disk0=%.0f disk1=%.0f other=%d\n",FILENAME,w,a,b[0],b[1],bad}' "$f"; fi; done; for f in 20261006.0/exit 20261006.1/exit 20261006.2/exit 20261007.0/exit 20261007.1/exit 20261007.2/exit 20261008.0/exit 20261008.1/exit 20261008.2/exit complete; do if test -f "$f"; then ls -l "$f";fi; done; };
date -Is
df -B1 --output=source,avail,target /home /mnt/renegade
date -Is
/usr/bin/python3 -IBS - <<'PY'
import os,json,stat
from pathlib import Path
assert Path.cwd()==Path('/home/thsxw/dense_B1_cl1306/all')
def present(p):
    if not os.path.lexists(p):return False
    st=p.lstat()
    assert stat.S_ISREG(st.st_mode) and st.st_uid==os.getuid() and p.resolve()==Path.cwd()/p
    return True
def exitinfo(p):
    assert p.stat().st_size<65536
    o=json.loads(p.read_bytes())
    print(str(p),'rc',int(o['rc']),'at',o['at'],'result_present',bool(o.get('result')))
for k in ('STOP','YIELD','complete'):
    p=Path(k);print(k,present(p))
    if k=='STOP' and present(p):exitinfo(p)
for seed in (20261006,20261007,20261008):
    for lane in (0,1,2):
        q=Path(f'{seed}.{lane}')
        print(q,'spawn entered actual end exit',*[int(present(q/k)) for k in ('spawn','entered','actual','end','exit')])
        if present(q/'exit'):exitinfo(q/'exit')
        if lane!=2:
            import hashlib
            for event in (['end'] if seed==20261006 else ['actual','end']):
                phase=q/event
                if not present(phase):continue
                assert phase.stat().st_size<1048576
                obj=json.loads(phase.read_bytes())
                known={20261006:'c48e97a55bb5ef21f8b43df13e3df53bc87473ce533e2ac29d1c52e3991ce8cb',20261007:'f4b34e5caadeddbb6c8a7d093cc36bca2c13df01e9ab4a09f5cd0b8ad70eb5de',20261008:'b25676453264236af4e97c01add368e068bea73404ef29d6f3653271b0d9de9f'}
                h=hashlib.sha256(json.dumps(obj['build'],sort_keys=True,allow_nan=False,separators=(',',':')).encode()).hexdigest()
                print(phase,'same_seed_B2_build',obj['phase']==event and h==known[seed])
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
