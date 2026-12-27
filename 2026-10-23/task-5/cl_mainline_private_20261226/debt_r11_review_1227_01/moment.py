"""Read the synthetic function's returned local direction (no code modifications). The independent
projection in anchor.py has a different floating-point path. Here verify the original vector itself.
No data read. Keeps original helper code unchanged and uses only synthetic local variables."""
from pathlib import Path
import hashlib
from fractions import Fraction as Fq
raw=Path(__file__).with_name('qr_test.py').read_bytes()
assert hashlib.sha256(raw).hexdigest()=='23780f53337d91a6acdcda4526bacc6406bd41c339022c0e04680edb28f2936f'
exec(raw.decode().split('for b in [2.**-5')[0])
# Read original return direction for these synthetic arrays, no regenerated QR.
def capture(frame,what,arg):
    if what=='return' and frame.f_code is floor_of.__code__:
        out.append((frame.f_locals['z'].reshape(-1,2)/frame.f_locals['r'],frame.f_locals['left']))
for b,n in [(1./32,2),(1./256,5)]:
    t,A,wt=setup(1.,20,b)
    C=np.tile(A[:30],(n,1,1));u=np.tile(t[:30],(n,1))
    fw,up=fit(u,C,(3,4),w=np.eye(5)[3])
    out=[]
    sys.setprofile(capture)
    try:lo,aim=floor_of(u,C,fw,(3,4),v=u)
    finally:sys.setprofile(None)
    z,left=out[0]
    print('scene count, helper dot, independent dot of helper vector, internal QR residual',n,aim,(z*u).sum()/len(u),left)
    g,h=([Fq(float(x)) for x in C[:,i,0]] for i in (0,2))
    U=[Fq(float(x)) for x in u[:,0]]
    z=[Fq(float(x)) for x in z[:,0]]
    dot=lambda p,q:sum(a*b for a,b in zip(p,q))/len(u)
    print('actual original moments must both be 0',float(dot(g,z)),float(dot(h,z)))
    print('weight times moment difference (must be 0) vs exact dot',float(Fq(float(wt[0]))*(dot(g,z)-dot(h,z))),float(dot(U,z)))
    # on x, two pivots. Zero the irrelevant y components. All arithmetic below is rational.
    delta=(dot(g,z)-dot(h,z))*len(u)/(g[20]-h[20])
    rest=dot(h,z)*len(u)-delta*h[20]
    z[20]-=delta;z[0]-=rest
    scale=max([Fq(1)]+[abs(a) for a in z])
    cert=[a/scale for a in z]
    print('exact correction (want free moments=0, norm<=1, objective=0)',dot(g,cert),dot(h,cert),max(map(abs,cert))<=1,dot(U,cert))
print('No data. End.')
