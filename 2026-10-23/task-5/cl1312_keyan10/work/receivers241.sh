set -eu
date -Is
test "$(id -un)" = thsxw && test "$(hostname)" = newslab-server-241 || exit 1
export CUDA_VISIBLE_DEVICES=""
/usr/bin/python3 -IB - <<'PY'
import ssl,os,sys,stat,importlib.util
from pathlib import Path
print(sys.version.split()[0],ssl.OPENSSL_VERSION,ssl.HAS_TLSv1_3,hasattr(os,'memfd_create'))
for k in ('cryptography','numpy'):print(k,importlib.util.find_spec(k) is not None)
for root,parts in [('/home/thsxw',['WF_TRAIN_CL1312_a01','WF_TRAIN_CL1312_code_a01']),('/home/thsxw/womd_recv_v1',['densetnt_b_cl1308'])]:
 p=Path(root)
 if p.resolve(strict=True)!=p or os.stat(root).st_uid!=os.geteuid():raise SystemExit(1)
 fs=os.statvfs(p)
 print(root, oct(stat.S_IMODE(os.stat(root).st_mode)),os.access(root,os.W_OK|os.X_OK),fs.f_bavail*fs.f_frsize,fs.f_favail,fs.f_frsize)
 for s in parts:print('present',s,os.path.lexists(p/s))
PY
date -Is
