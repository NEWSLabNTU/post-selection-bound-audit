/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B - <<'PY'

import os,json,hashlib
from pathlib import Path
p=Path('/mnt/evo/thsxw/womd_eval/wf_p6_cl1020/s08')
if not os.path.ismount('/mnt/evo') or p.resolve()!=p: raise RuntimeError('mount or path')
v=os.statvfs(str(p.parent))
free=v.f_bavail*v.f_frsize
t=p/'transfer.tar'
r=p/'LANDING_RECEIPT.json'
m=p/'MANIFEST.json'
if any(x.is_symlink() for x in (t,r,m,p/'files')): raise RuntimeError('link')
parts=[]
if t.exists():
    with t.open('rb') as f:
        for b in iter(lambda:f.read(33554432),b''): parts.append([len(b),hashlib.sha256(b).hexdigest()])
print(json.dumps(dict(free=free,parts=parts,receipt=r.read_bytes().hex() if r.exists() else '',manifest=hashlib.sha256(m.read_bytes()).hexdigest() if m.exists() else '')))

PY
