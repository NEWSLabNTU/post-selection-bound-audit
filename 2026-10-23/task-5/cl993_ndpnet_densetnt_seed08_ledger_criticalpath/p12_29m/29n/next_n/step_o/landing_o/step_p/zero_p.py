"""Verify current dispatch and the existing ordinary handoff. Never follow inner references."""
from pathlib import Path
import hashlib,json
D=Path(__file__).resolve().parent
T=D.parents[6]
def eq(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if type(a)!=type(b) or a!=b:raise ValueError(k)
def sha(b):return hashlib.sha256(b).hexdigest()
data=(D/'premise_p.json').read_bytes()
eq('list',sha(data),'cf17f1791882a29c82761b43183a30288544afc1112ca3b6c138a87153de43f4')
p=json.loads(data)
for k,r in [('O','ORC'),('C7092','C7093'),('C7096','C7097'),('C7100','C7101'),('C7021','C7039')]:
    b=(T/p[r][0]).read_bytes()
    eq(r,sha(b),p[r][1])
    lines=b.decode('utf-8-sig').splitlines()
    eq(k+' tail',lines[-1],'RESULT: PASS')
    eq(k+' identity',lines[1],'draft sha256 after fill: '+p[k][1])
    eq(k+' nearby',(T/p[k][0]).parent==(T/p[r][0]).parent,True)
for k,(f,h) in p.items():
    eq(k,sha((T/f).read_bytes()),h)
print('PC / ORDINARY ONLY / CURRENT ORDER OK')
