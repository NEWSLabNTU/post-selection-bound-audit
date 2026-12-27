set -eu
date -Is
/usr/bin/python3 -IBS - <<'PY'
import os,stat,socket,pwd
from pathlib import Path
h=Path('/home/thsxw')
assert socket.gethostname()=='newslab-118-server' and pwd.getpwuid(os.getuid()).pw_name=='thsxw'
for root in ('ndpnet_densetnt_dense_linux_20261202/cache','dense_checks118_20261214','dense_x118_20261211/ref'):
 p=h/root
 print(root)
 if p.resolve()!=p or not p.is_dir() or p.stat().st_uid!=os.getuid():print('hold');continue
 for i,item in enumerate(sorted(p.iterdir())):
  if i>=65:print('remaining',len(list(p.iterdir()))-i);break
  a=item.lstat()
  print(item.name,oct(a.st_mode),a.st_uid,a.st_gid,a.st_nlink,a.st_size,a.st_blocks*512,int(a.st_mtime))
print('target_exists',os.path.lexists('/mnt/renegade/thsxw/cl1322_d_private'))
PY
