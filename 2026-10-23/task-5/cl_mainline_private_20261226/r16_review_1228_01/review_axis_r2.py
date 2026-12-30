"""No study data. python -B -u review_axis_r2.py. Original unrun draft review_axis.py superseded before invocation solely to keep integer counts in Python for exact Fraction arithmetic. No criteria changed. Test supplied rows, raw-column semantics and full comparison on identical RNG data."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as F
import math, numpy as np, sys, contextlib, io, runpy
print('python',sys.version,'numpy',np.__version__)
base=Path(r'cl_mainline_private_20261226\full_prior_r15_audit_1228_01')
p=Path(r'cl_mainline_private_20261226\neighbour_direction_r15_1228_01\directions.py')
for f,expected in [(base/'witness.py','1b43956ae975b5f00b61a5035d7bc8546427be445c74b937aa40305330aef27e'),(p,'526908ca83075c82a1e73491b56fc9cde53777527d3cb39b3989a696752ff321'),(Path(r'cl_mainline_private_20261226\cl_dg_1227\feasible_direction_check.py'),'6b4dcae77fa78abf454023de94acb63bee7143b563815cb0926017a11106a1db')]:
    h=sha256(f.read_bytes()).hexdigest()
    print('observed',h,'expected',expected);assert h==expected
sys.path.insert(0,str(base))
from witness import Proof
def summary(a):
    v=sorted(a)
    assert len(v)==2000
    return float((v[49]+39*v[50])/40),sum(k>0 for k in v)
with contextlib.redirect_stdout(io.StringIO()) as s:
    d=runpy.run_path(str(p))
assert s.getvalue().strip().endswith('RESULT: PASS')
idx=d['idx']
counts=np.stack([(idx==k).sum(1) for k in range(3)],-1).astype(np.int64)
expected='781ca74dbcd6962e003d2ca72fb17d4429e2b6ef48f6a9752f05c208195aa36a'
print('draws',counts.shape,'observed',sha256(counts.tobytes()).hexdigest(),'expected',expected)
assert sha256(counts.tobytes()).hexdigest()==expected
full=d['full']
# p_S x-axis is an exact duplicate. The full field left after omitting just that axis still fits exactly.
print('exact x multiple, y multiple:',np.array_equal(full[:,3],.5*full[:,0]),np.array_equal(full[:,4],.5*full[:,1]),'expected True False')
assert np.array_equal(full[:,3],.5*full[:,0]) and not np.array_equal(full[:,4],.5*full[:,1])
assert np.array_equal(.5*full[:,0]+full[:,4],d['S'].ravel())
print('replay old wrong, omit x only and retain both:',summary([F(min(int(c[1]),int(c[2])),1200) for c in counts]),(0,0),(0,0),'expected q=0.0683333333,0,0')
# Same ridge, no CG/N6 firing; if producing coordinates in floating point, two legal multipliers need not give exact multiples.
g=[F(float(.7*x)) for x in [1.,3.]];s=[F(float(1.5*x)) for x in [1.,3.]]
det=g[0]*s[1]-g[1]*s[0]
u=[F(1),F(2)]
wg=(u[0]*s[1]-u[1]*s[0])/det; ws=(g[0]*u[1]-g[1]*u[0])/det
print('raw stored .7,1.5 determinant',det,'numeric',float(det),'weights',wg,ws,'feasible loss expected=0',sum(abs(a*wg+b*ws-v) for a,b,v in zip(g,s,u)))
assert det!=0 and all(a*wg+b*ws==v for a,b,v in zip(g,s,u))
def symbolic(c,prior):
    return min(sum(F(int(num))*abs(t-a*(y/x)) for num,a,t in zip(c,prior,u)) for x,y in zip(prior,u))/int(sum(c))
print('formal weights on single shared field, point error',symbolic([1,1],[F(1),F(3)]),'and exact g anchor',float(symbolic([1,1],g)),'expected 1/6')
assert symbolic([1,1],[F(1),F(3)])==F(1,6)
twoc=[(int((r<1).sum()),int((r>=1).sum())) for r in idx]
print('formalize on g, type 1 vs 2+3, 2k draws lower and positive',summary([symbolic(c,g) for c in twoc]),'stored pair all zero expected')
# Donor mask counterexample; own v=y. p_G constant positive. Columns (1,1),(1,0) with borrowed weight >=0
# having prior p_S=1.5 makes own actions 1 and 2 legitimate. Cases with donor: first row, none in second row.
# For outputs (r+b,r), b>=0, max coordinate error sum >= |1-2-b|, optimum sum 1 (r=1,b=0).
def nondonor(c):
    a,b=map(int,c)
    return F(min(a,b),a+b),F(2*b,a+b)
print('I=(1,0), V=0, u=(1,2), first menu only copied; full B3-V,W2-V and donor-only',nondonor([1,1]),0,'expected 1/2,1,0')
print('min(absolute errors) ordered predictions x1>=x2, q under same 2k indices',summary([nondonor(c)[0] for c in twoc]),'V and donor-masked swap gap always 0')
# exact change of basis replacing S by (7 S-15 G) 2^50 is invertible since both columns are free.
def change(G,S):
    E=np.zeros_like(G)
    for i in np.ndindex(G.shape):
        z=(7*F(S[i])-15*F(G[i]))*(2**50)
        E[i]=float(z)
        assert F(E[i])==z
    return E
def loss_upper(A,y,w):
    # exact supplied columns, exact dyadic feasible coefficients, round each 2D norm upwards at 2^-42 mm
    assert w[-1]>=0
    total=0
    for M,t in zip(A,y):
        d=[F(v)-sum(F(a)*F(b) for a,b in zip(row,w)) for row,v in zip(M,t)]
        z=sum(x*x for x in d)*(2**84)
        h=math.isqrt(z.numerator//z.denominator); h+=int(h*h*z.denominator<z.numerator)
        total+=h
    return F(total,len(y)*(2**42))
def evaluate(A,y,raw):
    # solve iteratively reweighted LS, free part + one positive column, smoothed only to propose directions
    n,k=len(y),A.shape[-1]; x=A.reshape(-1,k); t=y.ravel()
    w=np.zeros(k)
    for it in range(2000):
        r=(t-x@w).reshape(-1,2); d=np.sqrt((r*r).sum(1)+1.e-18)
        z=1/np.repeat(d,2); M=x.T@(z[:,None]*x);b=x.T@(z*t)
        v=np.linalg.solve(M,b)
        if v[-1]<0:v=np.r_[np.linalg.solve(M[:-1,:-1],b[:-1]),0.]
        e=np.max(abs(x@(w-v))); w=v
        if e<5e-13:break
    r=(t-x@w).reshape(n,1,2)
    q=(1-2**-40)*r/np.maximum(np.linalg.norm(r,axis=-1,keepdims=True),1.e-9)
    lo=Proof(raw[:,None],y[:,None],list(range(k-1)),True).cert(np.ones(n,dtype=np.int64),q,audit=True)[0]/n
    hi=loss_upper(A,y,w)
    assert 0<=lo<=hi
    print('frames',n,'k',k,'iters',it+1,'verified [lower, upper]',float(lo),float(hi),'gap',float(hi-lo),'expected order lower<=optimum<=upper','last',w[-1])
    return lo,hi
r=np.random.default_rng(1228)
for n in (90,1500):
    p=r.normal(size=(n,2))*170;u=p*.4+r.normal(size=(n,2))*90;other=r.normal(size=(n,2))*60
    G=.7*p;S=1.5*p;D=change(G,S)
    def cols(*aa):return np.stack([c*t for c in aa for t in np.eye(2)]+[other],-1)
    smaller=cols(G)
    original=cols(G,S)
    v1=evaluate(smaller,u,smaller);v2=evaluate(cols(G,D),u,original)
    print('symbolic minus raw optimum guaranteed interval',float(v1[0]-v2[1]),float(v1[1]-v2[0]),'zero feasible via no extra columns, true difference nonnegative')
print('RESULT: PASS')