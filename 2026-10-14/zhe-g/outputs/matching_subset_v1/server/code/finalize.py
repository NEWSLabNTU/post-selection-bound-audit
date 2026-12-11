import sys,hashlib
from pathlib import Path
sys.dont_write_bytecode=True
root=Path(__file__).resolve().parents[1]
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1<<20),b''):h.update(b)
    return h.hexdigest()
files=sorted(p for p in root.rglob('*') if p.is_file() and p.name!='SHA256SUMS')
# Active wrapper logs/pids/stage status change after this process; seal only stable artifacts.
files=[p for p in files if p.relative_to(root).as_posix() not in {'pids.txt','logs/driver.out','logs/finalize.log','logs/stage_status.txt'}]
(root/'SHA256SUMS').write_text(''.join(sha(p)+'  '+p.relative_to(root).as_posix()+'\n' for p in files),encoding='utf-8')
print('SEALED',len(files),'files')
