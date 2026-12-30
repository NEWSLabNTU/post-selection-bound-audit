"""29O fourth order. Verify correspondence before ordinary dependency review."""
from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).resolve().parent
T=D.parents[4]
P=json.loads((D/'order.json').read_bytes())
def eq(k,x,w):
    print(k,'observed=',x,'expected=',w,flush=True)
    if x!=w:raise ValueError(k)
for key,receipt in [('FD','FR'),('C6196','C6197'),('C6301','C6302'),('C6309','C6310')]:
    a=(T/P[receipt][0]).read_text('utf-8-sig').splitlines()
    eq(receipt+' end',a[-1],'RESULT: PASS')
    eq(receipt+' bind',a[1],'draft sha256 after fill: '+P[key][1])
for name,(p,h) in P.items():
    eq(name,sha256((T/p).read_bytes()).hexdigest(),h)
eq('new software candidate',(D/'INSTALL_29O.sh').exists(),False)
eq('no control',(D/'CONTROL.json').exists(),False)
print('29O r4 STEP ZERO PASS')
