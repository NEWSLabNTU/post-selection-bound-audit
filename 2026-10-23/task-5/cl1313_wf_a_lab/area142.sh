set -eu
umask 077
test "$(id -un)" = thsxw
test "$(hostname)" = arm-a100
ulimit -c 0
exec /usr/bin/env -i PATH=/usr/bin:/bin CUDA_VISIBLE_DEVICES='' /usr/bin/python3 -ISB - <<'PY'
import os,sys,stat,hashlib,subprocess,json,socket,time
from pathlib import Path
M=Path('/home/thsxw/labdrive_home')
A=M/'WF_WOMD_CL1313_a01'
def mount():
    def col(k):return subprocess.check_output(['/usr/bin/findmnt','-rn','-M',str(M),'-o',k]).rstrip(b'\n')
    t=M.lstat()
    v=os.statvfs(M)
    return dict(source=hashlib.sha256(col('SOURCE')).hexdigest(),fs=col('FSTYPE').decode(),target=col('TARGET').decode(),
       uid=t.st_uid,gid=t.st_gid,mode=oct(stat.S_IMODE(t.st_mode)),rw=os.access(M,os.R_OK|os.W_OK|os.X_OK),canonical=M.resolve(strict=True)==M,
       free=v.f_bavail*v.f_frsize,inodes=v.f_favail,block=v.f_frsize,options=[x.decode() for x in col('OPTIONS').split(b',') if x in [b'rw',b'ro',b'allow_other',b'default_permissions']])

info=mount()
def need(ok):
    if not ok:raise ValueError('HOLD')
need(info['source']=='584ff93215d598bd3f4c3893e25355c9f6a7de929b6522ad620f37fba7aa5097' and info['target']==str(M) and info['canonical'] and info['rw'] and info['fs']=='fuse.sshfs' and info['free']>=2**30)
need(info['uid']==os.geteuid()==os.getuid()==1000090 and set(info['options'])=={'rw'})
def desc(p):
    t=p.lstat()
    return dict(mode=oct(stat.S_IMODE(t.st_mode)),owner=t.st_uid,canonical=p.resolve(strict=True)==p,directory=stat.S_ISDIR(t.st_mode),writable=os.access(p,os.W_OK|os.X_OK))
A.mkdir(mode=0o700)
print(json.dumps(dict(host=socket.gethostname(),area=str(A),observed=desc(A),at=time.time_ns())))
PY
