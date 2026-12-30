"""Verify current dispatch and the existing ordinary handoff. Never follow inner references."""
from pathlib import Path
import hashlib,json
D=Path(__file__).resolve().parent
T=D.parents[7]
def eq(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if type(a)!=type(b) or a!=b:raise ValueError(k)
def sha(b):return hashlib.sha256(b).hexdigest()
data=(D/'premise_q.json').read_bytes()
eq('list',sha(data),'f31c89a4a90004b78616457d8b659926626696c4cc647fe3a0bcfe9d5192c5ea')
p=json.loads(data)
for k,r in [('main','adjacent'),('C7186','C7187'),('C7171','C7172'),('C7092','C7093'),('C7096','C7097'),('C7115','C7116')]:
    b=(T/p[r][0]).read_bytes()
    eq(r,sha(b),p[r][1])
    lines=b.decode('utf-8-sig').splitlines()
    eq(k+' tail',lines[-1],'RESULT: PASS')
    eq(k+' identity',lines[1],'draft sha256 after fill: '+p[k][1])
    eq(k+' nearby',(T/p[k][0]).parent==(T/p[r][0]).parent,True)
for k,(f,h) in p.items():
    eq(k,sha((T/f).read_bytes()),h)
print('PC / ORDINARY ONLY / CURRENT ORDER OK')
