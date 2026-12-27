set -eu
date -Is
df -B1 /home/thsxw /mnt/evo/thsxw
df -i /home/thsxw /mnt/evo/thsxw
python3 -IBS - <<'PY'
import os,stat
for name in ['/home/thsxw','/home/thsxw/womd_recv_v1','/home/thsxw/womd_recv_v1/densetnt_b_cl1308','/home/thsxw/WF_TRAIN_CL1312_a01']:
 try:s=os.lstat(name)
 except FileNotFoundError:print(name,'absent');continue
 if not stat.S_ISDIR(s.st_mode) or s.st_uid!=os.getuid():
  print(name,'hold');break
 v=os.statvfs(name)
 print(name,oct(s.st_mode&0o7777),os.access(name,os.W_OK|os.X_OK),v.f_frsize,v.f_bavail*v.f_frsize,v.f_favail)
PY
date -Is
