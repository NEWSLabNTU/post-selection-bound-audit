set -eu
umask 077
test "$(id -un)" = thsxw
test "$(hostname)" = arm-a100
ulimit -c 0
exec /usr/bin/env -i PATH=/usr/bin:/bin CUDA_VISIBLE_DEVICES='' /usr/bin/python3 -ISB - <<'PY'
import os,sys,hashlib,subprocess,socket,ctypes,errno,stat,ssl,json,_ssl
from pathlib import Path
sys.path.append('/usr/lib/python3/dist-packages')
import cryptography,cryptography.hazmat.bindings._openssl as cryptolib
def digest(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def observe(root):
    dev,fs,opts=subprocess.check_output(['/usr/bin/findmnt','-no','SOURCE,FSTYPE,OPTIONS','-T',root],text=True).split()
    lib=ctypes.CDLL(None,use_errno=True)
    quota=[]
    for kind,who in enumerate((os.getuid(),os.getgid())):
        rc=lib.quotactl((0x800007<<8)|kind,dev.encode(),who,ctypes.create_string_buffer(256))
        quota.append([rc,ctypes.get_errno() if rc else 0])
    libs=[Path(p) for p in ['/usr/bin/python3','/bin/bash','/usr/bin/findmnt',_ssl.__file__,cryptolib.__file__]]
    dist=Path('/usr/lib/python3/dist-packages')
    libs+=list((dist/'cryptography').rglob('*.py'))+list(dist.glob('_cffi_backend*.so'))
    rootsafe=all(p.resolve().stat().st_uid==0 and not (p.stat().st_mode&0o022) for p in libs)
    hashes={str(p):digest(p) for p in libs}
    sig=hashlib.sha256(json.dumps(hashes,sort_keys=True).encode()).hexdigest()
    v=os.statvfs(root)
    return dict(host=socket.gethostname(),uid=os.getuid(),gid=os.getgid(),root=root,dev=dev,fs=fs,opts=opts,quota=quota,
        mode=oct(stat.S_IMODE(os.stat(root).st_mode)),own=os.stat(root).st_uid==os.geteuid(),writable=os.access(root,os.W_OK|os.X_OK),
        runtime=sig,safe=rootsafe,version=sys.version.split()[0],crypto=cryptography.__version__,ssl=ssl.OPENSSL_VERSION,memfd=hasattr(os,'memfd_create'),
        tls13=ssl.HAS_TLSv1_3,free=v.f_bavail*v.f_frsize,inodes=v.f_favail,block=v.f_frsize)
M=Path('/home/thsxw/labdrive_home')
A=M/'WF_WOMD_CL1313_a01'
def mount():
    def col(k):return subprocess.check_output(['/usr/bin/findmnt','-rn','-M',str(M),'-o',k]).rstrip(b'\n')
    t=M.lstat()
    v=os.statvfs(M)
    return dict(source=hashlib.sha256(col('SOURCE')).hexdigest(),fs=col('FSTYPE').decode(),target=col('TARGET').decode(),
       uid=t.st_uid,gid=t.st_gid,mode=oct(stat.S_IMODE(t.st_mode)),rw=os.access(M,os.R_OK|os.W_OK|os.X_OK),canonical=M.resolve(strict=True)==M,
       free=v.f_bavail*v.f_frsize,inodes=v.f_favail,block=v.f_frsize,options=[x.decode() for x in col('OPTIONS').split(b',') if x in [b'rw',b'ro',b'allow_other',b'default_permissions']])
root='/tmp3/thsxw_wf/womd_v1'
print(json.dumps(dict(site=observe(root),mount=mount(),area_present=os.path.lexists(A),unit_present=os.path.lexists(Path(root)/'wft_handoff_cl1312_a01'),code_present=os.path.lexists(Path(root)/'wft_handoff_cl1312_code_a01')),sort_keys=True))
PY
