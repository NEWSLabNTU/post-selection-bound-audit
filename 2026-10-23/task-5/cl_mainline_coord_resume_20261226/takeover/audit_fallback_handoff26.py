"""Read only the 58 local non-scientific references identified in the delivered report."""
from pathlib import Path
from hashlib import sha256
import re
def eq(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if a!=b: raise SystemExit(1)
def checked(p,h):
    b=Path(p).read_bytes()
    eq(str(p),sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
c=checked(r'cl1329_keyan11\b2_1226\pc_fallback_1226\CLAIMS_FALLBACK_PC_HANDOFF_20261226.txt','d22ee9d949f5555f3072f07b3587e8d490b7c943b2508aefe1f929a4df74e219')
eq('last',c[-1],'RESULT: PASS')
eq('fill',c[1],'draft sha256 after fill: aed6ed6cae5601e84ee7808784127aed5d49aab6ee267263224b335783ce835f')
m=checked(r'cl1329_keyan11\b2_1226\pc_fallback_1226\FALLBACK_PC_HANDOFF_20261226.md','aed6ed6cae5601e84ee7808784127aed5d49aab6ee267263224b335783ce835f')
rows=[s.split(' | ') for s in m if s.startswith('C') and ' | sha | ' in s]
eq('file references',len(rows),58)
eq('distinct',len(set(r[0] for r in rows)),58)
for k,typ,p,h in rows:
    eq(k+' path',p.startswith('T5\\') and '..' not in Path(p).parts,True)
    eq(k+' '+p,sha256(Path(p[3:]).read_bytes()).hexdigest(),h)
    eq(k+' evidence',sum(x.startswith(k+' sha ') and x.endswith('expected '+h+' | observed '+h+' | MATCH') for x in c),1)
p=r'cl1329_keyan11\b2_1226\look_item4_03_done.txt'
with Path(p).open(encoding='utf-8-sig') as f:
    header=next(s for i,s in enumerate(f,1) if i==206)
for a in ('CG','S','Sdonor','N6'):
    for suffix in ('_F0_total_mm','_F0_increment_mm'):
        eq('first header only '+a+suffix,a+suffix in header,True)
base=1.0
x=2.0**-55
eq('synthetic direct increment nonzero',x!=0,True)
eq('synthetic rounded sum less base nonzero',((base+x)-base)!=0,False)
print('END PC only. No research inference.')
