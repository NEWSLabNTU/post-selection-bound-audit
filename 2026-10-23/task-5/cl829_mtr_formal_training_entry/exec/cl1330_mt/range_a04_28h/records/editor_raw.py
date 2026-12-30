from pathlib import Path
from hashlib import sha256
r=Path(__file__).resolve().parent
print(sha256(Path(__file__).read_bytes()).hexdigest())
print((r/'editor_first.txt').read_text('utf-8'))
for n,line in enumerate((r/'editor_first.js').read_text('utf-8').splitlines(),1):
    if '.concat(' in line:
        print(n,repr(line))
        part=line.split('.concat(')[1].split('),null,2')[0]
        print(repr(part), '[',part.count('['),']',part.count(']'))
for f in ('verify_label_h.py','PLAN_MTR_ROUTE_28H_r2.md','records/check_projection_h.txt'):
    print(f,(r.parent/f).exists())
print(sha256(Path(__file__).read_bytes()).hexdigest())
