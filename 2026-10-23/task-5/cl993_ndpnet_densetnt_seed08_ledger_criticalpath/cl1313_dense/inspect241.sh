nvidia-smi --query-gpu=index,utilization.gpu --format=csv,noheader
set -eu
date -Is
test "$(id -un)" = thsxw
test "$(hostname)" = newslab-server-241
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
info(Path('/home/thsxw/womd_recv_v1'))
info(Path('/home/thsxw/womd_recv_v1/densetnt_b_cl1308'))
PY
date -Is
