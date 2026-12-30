from pathlib import Path
from hashlib import sha256
from types import SimpleNamespace
import importlib,sys
import numpy as np
D=Path(__file__).resolve().parent
T=D.parents[4]
def eq(name,x,y):
    print(name,'observed',x,'expected',y,flush=True)
    if x!=y:raise AssertionError(name)
def bind(p,h):
    eq(p.name,sha256(p.read_bytes()).hexdigest(),h)
z=D/'records/zero.txt'
bind(z,'bd68ee30363d844a0cadc11ee8ff6fde7141f0c25d7d4565e2c6b98daaa72ef5')
bind(D/'PLAN.txt','670c03568660275019796238bf4cff5e69be108587c05a255bd60aacf4b69b6e')
bind(D/'port_p.py','e329d221acca7544999b2432a55b311beafe2a0f48f71814805e24ade8b5122b')
lines=z.read_text(encoding='utf-8-sig').splitlines()
eq('pre',lines[-1],'RESULT: PASS')
files=[]
for i in [1630,1641,1714,1937,1939,2441,3988,5123,5251,5411]:
    row,=[s for s in lines if s.startswith('C%d | sha | '%i)]
    _,_,rel,h=row.split(' | ')
    p=T/rel[3:]
    bind(p,h)
    files.append(p)
    sys.path.insert(0,str(p.parent))
sys.path.insert(0,str(D))
for p in files+[D/'port_p.py']:
    eq(p.name,Path(importlib.import_module(p.stem).__file__).resolve(),p.resolve())
import a24_m as api
from port_p import project
key='ndp-port-fixture'
w=api.Window(key,api.cell_k.fold_of(key),True,2,4,13,'menu-fixture')
head=SimpleNamespace(batch='synthetic',version='fixture')
seed='synthetic-seed'
stamp=('synthetic','NDPNet','fixture',seed,key,w.fold,'menu-fixture')
pos=(0,3,4,5,6,7,8,9,10)
tags=[['S0'],['D'],['D']]+[['R',a,b] for a in (1,2) for b in (0,1,2,3)]+[['O'],['O']]
e=np.arange(9)
def attempt():
    return project(head,seed,'columns',w,tags,(stamp,pos,e),(stamp,pos,(2,[0,2,1,3,4,5,6,7],4)))
r=attempt()
eq('original row',(type(r),r.window,r.errors.kind,r.errors.value is e,r.choice.kind,r.choice.value),
   (api.Row,w,'error_mm',True,'selection',api.Selection(2,(0,2,1,3,4,5,6,7),4)))
for f in [r.errors,r.choice]:eq(f.kind,(f.stamp,f.rows),(stamp,pos))
tags[3],tags[4]=tags[4],tags[3]
try:attempt()
except ValueError as exc:actual=str(exc)
else:actual='accepted'
eq('transpose 3,4',actual,'nd-physical-order')
print('RESULT: PASS')
