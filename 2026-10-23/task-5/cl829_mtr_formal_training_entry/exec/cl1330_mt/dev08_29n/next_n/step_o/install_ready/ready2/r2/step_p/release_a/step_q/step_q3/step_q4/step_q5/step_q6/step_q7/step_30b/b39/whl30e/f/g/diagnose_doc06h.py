"""Print only the original first gate finding and the two existing source locations."""
from pathlib import Path
import sys,hashlib,json
D=Path(__file__).resolve().parent
print('checker before',hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'expected',sys.argv[1])
def lines(p): 
    b=(D/p).read_bytes()
    return b.decode('utf-16' if b.startswith(b'\xff\xfe') else 'utf-8-sig').splitlines()
for p,i in [('HANDOFF_FIRST_06H.md',13),('records/apply06_h.txt',45)]:
    print(p,i,lines(p)[i-1])
for p in ('CLAIMS_HANDOFF_FIRST_06H.txt','records/handoff_06h.txt'):
    for n,l in enumerate(lines(p),1):
        if l.startswith(('line 13','flags:','RESULT:','C1182 ','C1234 ','gate exit ')):print(p,n,l)
for p in ('SOURCE_06_G.json','ASK_06_H.json'):
    a=json.loads((D/p).read_bytes())
    print(p,'runtime_field',a['runtime_field'],'runtime_sha256',a['runtime_sha256'],'runtime_source',a['runtime_source'])
print('checker after',hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'expected',sys.argv[1])
