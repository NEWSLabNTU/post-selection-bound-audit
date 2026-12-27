nvidia-smi --query-gpu=index,utilization.gpu --format=csv,noheader
set -eu
date -Is
test "$(id -un)" = thsxw
test "$(hostname)" = newslab-118-server
umask 077
ulimit -c 0
/usr/bin/python3 -IB - <<'PY'
from pathlib import Path
import os,subprocess,hashlib,stat,socket,cryptography
from cryptography.hazmat.primitives.asymmetric import ed25519,x25519
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
P=Path('/home/thsxw/labdrive_home')
D=P/'ndpnet_densetnt_evalprep_20261203'
R=D/'DenseTNT_CL1313'
def col(k):return subprocess.check_output(['/usr/bin/findmnt','-rn','-M',str(P),'-o',k]).rstrip(b'\n')
print(socket.gethostname(),os.getuid(),cryptography.__version__,hashlib.sha256(col('SOURCE')).hexdigest(),col('FSTYPE'),[k for k in col('OPTIONS').split(b',') if k in (b'rw',b'allow_other',b'default_permissions')])
def info(p):
    if not os.path.lexists(p):
        print(p,'absent')
        return
    t=p.lstat()
    print(p,'own',t.st_uid==os.getuid(),'mode',oct(t.st_mode),'canonical',p.resolve()==p,'rwx',os.access(p,7),'size',t.st_size,'allocated',t.st_blocks*512,'links',t.st_nlink)
    if stat.S_ISDIR(t.st_mode):
        v=os.statvfs(p)
        print('available',v.f_bavail*v.f_frsize,'block',v.f_frsize,'inodes',v.f_favail)
for path in (P,D,R):info(path)
T=Path('/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1')
for path in (T,T/'native_v1.tar',T/'native_v1',D/'native_history_complete_v1.tar'):info(path)
print('load',os.getloadavg(),os.cpu_count())
PY
date -Is
