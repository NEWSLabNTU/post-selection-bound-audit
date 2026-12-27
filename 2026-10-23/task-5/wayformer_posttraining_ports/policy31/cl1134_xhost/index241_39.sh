nvidia-smi --query-gpu=index --format=csv
date -Is
export CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1
nice -n 19 python3 -IBS - <<'PY'
from collections import Counter
from pathlib import Path
import re,hashlib
for d in ['/home/thsxw/cl788/full01_20261130_s05/full/cache']+['/home/thsxw/cl812_s0%d_rehearsal_01/ledgers/formal'%i for i in (6,7,8)]:
 root=Path(d)
 if root.resolve()!=root:raise ValueError('redirected')
 ff=sorted(p for p in root.iterdir() if not re.search('label|truth|held.?out|hold.?out|seal|confirm|scor',p.name,re.I) and not p.is_symlink() and p.is_file())
 print(d,len(ff),Counter(p.suffix for p in ff),[p.name for p in ff[:3]],[p.name for p in ff[-3:]])
 for p in ff:
  if p.name in ('INDEX.json','HEADER.json','index.json','header.json'):
   h=hashlib.sha256()
   with p.open('rb') as f:
    for b in iter(lambda:f.read(2**20),b''):h.update(b)
   print(p.name,p.stat().st_size,h.hexdigest())
PY
date -Is
