from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
A=T/'cl_mainline_coord_resume_20261226/takeover'
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)

import re,sys
import numpy as np
print('versions',sys.version.split()[0],np.__version__)
src=T/'cl1329_keyan11/da29/r2/collect_01/fit29'
patterns={
'cl298_core.py':['from . import cl259_core as K9','for alpha in K9.ALPHAS','Q.Ridge(X[m]','BASEB[alpha][a]'],
'cl259_core.py':['from . import cl253_core as K5','ALPHAS = K5.ALPHAS_B'],
'cl253_core.py':['ALPHAS_B = (0.1, 10.0, 1e3, 1e5, 1e7)'],
'cl244_core.py':['class Ridge','alpha','self.beta = np.linalg.solve']}
for k,terms in patterns.items():
    x=(src/k).read_bytes()
    print(k,hashlib.sha256(x).hexdigest())
    lines=x.decode('utf-8-sig').splitlines()
    for s in terms:
        print('source lookup',s,'expected grid routing or fit definition')
        for j,t in enumerate(lines,1):
            if s in t and not t.startswith('#'):print(k,j,t)
for k,h in [('commit_gate.py','784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb'),('review_rules.py','1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505')]:read(T/'cl958_reviewer_tools_v6/r3'/k,h)
print('lookup only, not a test run')
