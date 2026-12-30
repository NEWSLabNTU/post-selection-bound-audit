"""29O audit supplement. Verify correspondence before ordinary dependency review."""
from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).resolve().parent
T=D.parents[5]
P=json.loads((D/'contact.json').read_bytes())
def eq(k,x,w):
    print(k,'observed=',x,'expected=',w,flush=True)
    if x!=w:raise ValueError(k)
for key,receipt in [('PD','PR')]:
    a=(T/P[receipt][0]).read_text('utf-8-sig').splitlines()
    eq(receipt+' end',a[-1],'RESULT: PASS')
    eq(receipt+' bind',a[1],'draft sha256 after fill: '+P[key][1])
for name,(p,h) in P.items():
    eq(name,sha256((T/p).read_bytes()).hexdigest(),h)
eq('previous check',b'INSTALL VIRTUAL PASS' in (D.parent/'records/install.post').read_bytes(),True)
eq('no control',(D/'CONTROL.json').exists(),False)
print('29O CONTACT STEP ZERO PASS')
