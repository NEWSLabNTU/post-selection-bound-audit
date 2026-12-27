set -eu
test "$(id -un)" = thsxw
test "$(hostname)" = arm-a100
date -Is
CUDA_VISIBLE_DEVICES='' /usr/bin/python3 -ISB - <<'PY'
import os,sys,hashlib,subprocess,socket,ctypes,errno,stat,ssl,json,_ssl
from pathlib import Path
sys.path.append('/usr/lib/python3/dist-packages')
import cryptography,cryptography.hazmat.bindings._openssl as cryptolib
def digest(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def observe(root,peer):
    dev,fs,opts=subprocess.check_output(['/usr/bin/findmnt','-no','SOURCE,FSTYPE,OPTIONS','-T',root],text=True).split()
    lib=ctypes.CDLL(None,use_errno=True)
    quota=[]
    for kind,who in enumerate((os.getuid(),os.getgid())):
        rc=lib.quotactl((0x800007<<8)|kind,dev.encode(),who,ctypes.create_string_buffer(256))
        quota.append([rc,ctypes.get_errno() if rc else 0])
    with socket.socket(socket.AF_INET,socket.SOCK_DGRAM) as s:
        s.connect((peer,43132))
        local=s.getsockname()[0]
    libs=[Path(p) for p in ['/usr/bin/python3','/bin/bash','/usr/bin/findmnt',_ssl.__file__,cryptolib.__file__]]
    dist=Path('/usr/lib/python3/dist-packages')
    libs+=list((dist/'cryptography').rglob('*.py'))+list(dist.glob('_cffi_backend*.so'))
    rootsafe=all(p.resolve().stat().st_uid==0 and not (p.stat().st_mode&0o022) for p in libs)
    hashes={str(p):digest(p) for p in libs}
    sig=hashlib.sha256(json.dumps(hashes,sort_keys=True).encode()).hexdigest()
    v=os.statvfs(root)
    return dict(host=socket.gethostname(),uid=os.getuid(),gid=os.getgid(),root=root,dev=dev,fs=fs,opts=opts,quota=quota,local=local,
        mode=oct(stat.S_IMODE(os.stat(root).st_mode)),own=os.stat(root).st_uid==os.geteuid(),writable=os.access(root,os.W_OK|os.X_OK),
        runtime=sig,safe=rootsafe,version=sys.version.split()[0],crypto=cryptography.__version__,ssl=ssl.OPENSSL_VERSION,memfd=hasattr(os,'memfd_create'),
        tls13=ssl.HAS_TLSv1_3,free=v.f_bavail*v.f_frsize,inodes=v.f_favail,block=v.f_frsize)

print(json.dumps(observe('/tmp3/thsxw_wf/womd_v1','10.4.42.241'),sort_keys=True))
PY
