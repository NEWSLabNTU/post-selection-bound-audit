nvidia-smi --query-gpu=index,uuid,utilization.gpu --format=csv,noheader
set -eu
date -Is
test "$(hostname)" = newslab-server-241 && test "$(id -un)" = thsxw || exit 1
r=/home/thsxw/womd_recv_v1
if command -v ip >/dev/null; then
  if route=$(ip -4 route get 10.2.15.118 2>/dev/null); then
    printf '%s\n' "$route" | awk 'NR==1 {for(i=1;i<NF;i++) if($i=="src") print "LOCAL_SRC",$((i+1))}'
  else echo ROUTE_UNCONFIRMED; fi
fi
if command -v quota >/dev/null; then quota -l -s 2>/dev/null || echo QUOTA_UNCONFIRMED; else echo NO_QUOTA_TOOL; fi
findmnt -no FSTYPE,OPTIONS -T "$r"
export CUDA_VISIBLE_DEVICES=""
/usr/bin/python3 -I -B - <<'PY'
import os,sys,stat,ssl
from pathlib import Path
print(sys.executable,sys.version.split()[0],ssl.HAS_TLSv1_3,hasattr(os,'memfd_create'))
p=Path('/home/thsxw/womd_recv_v1')
s=p.stat()
v=os.statvfs(p)
print('parent_canonical_owner_writable',p.resolve(strict=True)==p,s.st_uid==os.getuid(),os.access(p,os.W_OK|os.X_OK))
print('free block inodes',v.f_bavail*v.f_frsize,v.f_frsize,v.f_favail)
print('destination_exists',os.path.lexists(p/'densetnt_b_cl1308'))
PY
date -Is
