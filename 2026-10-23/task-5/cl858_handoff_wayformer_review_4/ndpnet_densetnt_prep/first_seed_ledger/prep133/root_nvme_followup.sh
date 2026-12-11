date -Is
python3 -B - <<'PY'
import os,stat,json
from pathlib import Path
for base in ['/archive','/mnt/toshiba','/mnt/matterport3d','/media']:
 p=Path(base)
 for q in p.iterdir():
  if q.is_symlink():continue
  s=q.stat()
  if stat.S_ISDIR(s.st_mode):print(json.dumps(dict(path=str(q),uid=s.st_uid,gid=s.st_gid,mode=oct(stat.S_IMODE(s.st_mode)),writable=os.access(q,os.W_OK),root_device=s.st_dev==Path('/').stat().st_dev)))
PY
