import tarfile,hashlib,sys
from pathlib import Path
E=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec')
t=tarfile.open(E/'cl1330_mt/tail08/walk139/kit139_try.tar')
n=0;tot=0
for m in t.getmembers():
    if m.isdir():print('dir',m.name,oct(m.mode));continue
    b=t.extractfile(m).read();n+=1;tot+=len(b)
    if m.name=='KIT.sha256':continue
    p=E.parent/m.name
    cur=p.read_bytes() if p.exists() else None
    if cur!=b:print('STALE',m.name,len(b),None if cur is None else len(cur))
print(n,tot)
