date -Is
id
findmnt -T / -o SOURCE,TARGET,FSTYPE,OPTIONS
df -B1 /
python3 -B - <<'PY'
import os,json,stat
from pathlib import Path
# Bounded metadata inventory only; do not traverse other users' data or mounted volumes.
for root in ['/', '/mnt','/data','/workspace','/work','/scratch','/srv','/opt','/tmp','/var/tmp']:
 p=Path(root)
 if not p.exists():continue
 try:
  s=p.stat(); print('ROOT',root,'uid',s.st_uid,'gid',s.st_gid,'mode',oct(stat.S_IMODE(s.st_mode)),'dev',s.st_dev)
  if s.st_dev!=Path('/').stat().st_dev:continue
  for q in p.iterdir():
   if q.is_symlink():continue
   try:
    st=q.stat()
    if not stat.S_ISDIR(st.st_mode):continue
    if root=='/' or root in ['/mnt','/data','/workspace','/work','/scratch','/srv','/opt'] or st.st_uid==os.getuid():
     print('DIR',json.dumps(dict(path=str(q),uid=st.st_uid,gid=st.st_gid,mode=oct(stat.S_IMODE(st.st_mode)),root_device=st.st_dev==Path('/').stat().st_dev,writable=os.access(q,os.W_OK),searchable=os.access(q,os.X_OK))))
   except OSError as e: print('ERROR',str(q),str(e))
 except OSError as e:print('ERROR',root,str(e))
PY
