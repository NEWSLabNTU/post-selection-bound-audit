"""Only synthetic r2 differences. No files or retained data."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from six_r2 import derive
import numpy as np

tr=np.zeros((63,6,30,2),np.float32)
tr[:,:,:,0]=1.
tr[62,4,:,0]=2.**54
tr[62,[0,1,2,3,5],:,0]=1.25
p=np.full((63,6),.125,np.float32)
p[:,0]=.375
p[62]=[.125,.125,.125,.125,.375,.125]
top=p.argmax(1)
y=np.zeros((30,2),np.float32)
native=tr[0,0].astype(float)
cm=native*.75
sel=tr[62,4].astype(float)
s=cm+(sel-native)
def entry(code,on=False):
    step=native*.25 if code==4 else np.zeros_like(cm)
    return dict(n6_pool_code=[code],S0=[native],C_med=[cm],
        N6=dict(acted=[on],output=[cm-step if on else cm],ungated_step=[step]),
        S=dict(acted=[code==4],ungated_row=[62],output=[s if code==4 else cm]),
        M1=dict(acted=[on],output=[cm]),M2=dict(acted=[False],output=[cm]))
def run(a):
    n=63 if a['n6_pool_code'][0] else 1
    return derive(a,0,31 if n>1 else 0,(tr[:n],p[:n],top[:n]),y)
for code in range(4):
    rc,sse,arms,fde=run(entry(code))
    assert sse==30000000. and np.all(arms==750.)
    assert len(rc)==(31 if code else 0) and len(fde)==len(rc)+1
for on in (False,True):
    rc,sse,arms,fde=run(entry(4,on))
    assert sse==30000000. and arms[3,0]==rc[-1]
    assert np.all(arms[1]==(500. if on else 750.)) and np.all(arms[2]==500.)
    other=tr[62,0].astype(float)
    wrong=s+(other-sel)
    right=cm+(other-native)
    assert not np.array_equal(wrong,right)
    assert arms[3,2]==1000. and arms[3,2]!=1000*np.linalg.norm(wrong,axis=1).mean()
bad=entry(2)
bad['N6']['ungated_step']=[native]
try: run(bad)
except ValueError: pass
else: raise AssertionError('invalid step treated as calibration')
missing=entry(4)
missing['N6']['ungated_step']=[np.full_like(cm,np.nan)]
assert np.isnan(run(missing)[2][2]).all()
print('PASS synthetic float32: 30 x 1 m^2 = 30000000 mm^2, S order distinguishes previous expression, codes 0..3 fallback, code 4 gate off/on, inconsistent step refused, invalid not imputed')
