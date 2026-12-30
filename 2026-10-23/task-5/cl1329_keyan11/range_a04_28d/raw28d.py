from pathlib import Path
import hashlib
d=Path(__file__).resolve().parent
for p in (d/'records/audit28d.txt',d/'records/commands28d.txt',d/'audit28d.py'):
    raw=p.read_bytes()
    print(p.name,len(raw),hashlib.sha256(raw).hexdigest())
    for i,l in enumerate(raw.decode('utf-8-sig').splitlines(),1):
        if 'ssh' in l.lower() or 'danger' in l or 'shell destructive' in l or 'exit observed 1' in l or p.name=='commands28d.txt':
            print(i,repr(l))
