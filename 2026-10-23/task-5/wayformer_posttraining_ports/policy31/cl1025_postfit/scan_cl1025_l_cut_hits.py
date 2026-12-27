"""CL1025 §5: enumerate standalone 26 and 52 without changing files."""
from pathlib import Path
import hashlib, re

root=Path(__file__).resolve().parent/'blindfit_wf_a01'
pattern=re.compile(rb'(?<![0-9A-Za-z_])(?:26|52)(?![0-9A-Za-z_])')
files=sorted(p for p in root.rglob('*') if p.is_file())
print('SCOPE',root,'FILES',len(files),'PATTERN',pattern.pattern)
hits=0
for p in files:
    b=p.read_bytes()
    print('FILE',p.relative_to(root).as_posix(),len(b),hashlib.sha256(b).hexdigest())
    for i,l in enumerate(b.splitlines(),1):
        if pattern.search(l):
            print('HIT',p.relative_to(root).as_posix(),i,l.decode('utf-8',errors='backslashreplace'))
            hits+=1
print('HITS',hits)
