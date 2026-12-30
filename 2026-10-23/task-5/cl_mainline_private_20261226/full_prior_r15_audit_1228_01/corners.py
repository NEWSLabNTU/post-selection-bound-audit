"""Proof at corners of the ADE target. python -B corners.py"""
import sys,math
from pathlib import Path
from hashlib import sha256
exp='1b43956ae975b5f00b61a5035d7bc8546427be445c74b937aa40305330aef27e'
obs=sha256(Path(__file__).with_name('witness.py').read_bytes()).hexdigest()
print('kernel',obs,'expected',exp);assert obs==exp
from witness import *
print(sys.version,np.__version__,'rng=12281807; two support types, one active rank')
for n in (3247,4972):
    for m in (1,2,3,4,10):
        print('n, m, omitted probability, expected draws missed out of 2k',n,m,(1-m/n)**n,2000*(1-m/n)**n)
# Teacher predicts row-specific values. A single horizontal displacement on both types.
# p_S exactly half that column. 2/3 of scenes y=0; optimum x=0.
t=np.array([[[0.,0.]],[[1.,0.]]])
a=np.array([[[[1.,.5],[0.,0.]]]]*2)
P=Proof(a,t,[0,1],True)
C=np.random.default_rng(12281807).multinomial(3247,[2/3,1/3],size=2000).astype(np.int64)
arr=[];eps=1/1024
for j,c in enumerate(C):
    n=int(sum(c));n0,n1=c
    loc=0 if n0>=n1 else 1
    zhard=t.copy();zhard[:,0,0]-=loc
    old=P.cert(c,zhard,audit=j<3)[0]/n
    # Huber move only to get a good dual vector; actual target is absolute, unchanged
    x=eps*n1/n0 if loc==0 else 1-eps*n0/n1
    z=t.copy();z[:,0,0]=np.clip((z[:,0,0]-x)/eps,-1.,1.)
    lo=P.cert(c,z,audit=j<3)[0]/n
    opt=F(int(min(n0,n1)),n)
    assert 0<=lo<=opt and 0<=old<=opt
    arr.append([float(old),float(lo),float(opt),float(opt-lo)])
print('rows min median max; hard, Huber proposal lower, known true optimum, Huber shortfall',np.quantile(arr,[0,.5,1],axis=0),sep='\n')
print('draws Huber gap > .001',sum(v[3]>.001 for v in arr))
print('draws hard sign gap > .001',sum(v[2]-v[0]>.001 for v in arr))
# a simple closed form tightness control for any Huber-generated direction
r=np.linspace(0,2*eps,1001)
obs=max(r-r*np.minimum(r/eps,1))
print('max Huber projection deficit, expected <=tau/4',obs,eps/4)
assert obs<=eps/4
print('RESULT: PASS')