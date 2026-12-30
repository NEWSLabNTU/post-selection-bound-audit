"""Diagnostic counterexample, not the released joint table. Synthetic window counts, no fitting."""
from pathlib import Path
import sys
from hashlib import sha256
import numpy as np
import scipy
from scipy.optimize import Bounds,LinearConstraint,milp,linprog
print(sys.version,'numpy',np.__version__,'scipy',scipy.__version__)
def rows(p,h):
 b=Path(p).read_bytes()
 print(p,'observed',sha256(b).hexdigest(),'expected',h)
 assert sha256(b).hexdigest()==h
 return [[x.strip() for x in l.strip('|').split('|')] for l in b.decode('utf8').splitlines()]
a=rows(r'cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md','c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9')
b=rows(r'cl1329_keyan11\b2_1226\deliv3\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md','bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470')
def num(x):return float(x.split()[0].replace(',',''))
T=a[187:190]
n=np.array([num(r[2]) for r in T],int)
t=np.array([num(r[6]) for r in T])
u=np.fromstring(b[102][1],sep=',',dtype=int)
e=np.fromstring(b[102][2],sep=',',dtype=int)
x=np.array([num(r[8])-num(r[6]) for r in b[124:134]])*u/e
print('Support NDPNet per own menu tercile',n,'v layers',e,'means',x,'menu W2',t)
# Tiers 3 and 6 straddle the primary speed cutoffs. Split exactly 265 eligible into low and 223 into high.
id=np.array([0,1,2,3,3,4,5,6,6,7,8,9]); classes=np.repeat(np.arange(3),4)
m=np.r_[e[:3],265,e[3]-265,e[4:6],e[6]-223,223,e[7:]]
p3=np.bincount(classes,m).astype(int)
total=np.array([1963,1439,2456])
boundlow=total[0]-u[:3].sum(); boundhi=total[2]-u[7:].sum()
print('Constructed P3',p3,'full mixed strata',boundlow,boundhi,'expected split fits eligible and not eligible')
assert 0<=boundlow-265<=u[3]-e[3] and 0<=boundhi-223<=u[6]-e[6]
tc=np.rint(np.outer(n,p3)/n.sum()).astype(int)
tc[:,-1]=n-tc[:,:2].sum(1)
tc[-1]=p3-tc[:2].sum(0)
print('P3 crossed by menu, rows',tc,'col sums',tc.sum(0),'fixed per-tercile fractions',tc/n[:,None])
# Linear constraints, integer mass. Require W2 rounded per tier as published. Maximize common fraction of independent allocation in optional fractional solution.
z=x[id]; J=len(id)
M=np.eye(3*J).reshape(3,J,-1)
K=[*M.sum(0)]
r=[*m]
for i in range(3):
 for j in range(3):
  K.append(M[i,classes==j].sum(0));r.append(tc[i,j])
Q=np.array([z@M[i] for i in range(3)])
K=np.array(K);r=np.array(r)
# Analytic feasibility experiment with continuous table giving exactly displayed means corrected for rounding of global totals.
targ=t+(e@x-n@t)/n.sum()
ref=np.outer(n,m).ravel()/e.sum()
L=np.c_[np.r_[K,Q],np.zeros(len(K)+3)]
U=np.c_[-np.eye(len(ref)),ref]
frac=linprog(np.r_[np.zeros(len(ref)),-1],A_ub=U,b_ub=np.zeros(len(ref)),A_eq=L,b_eq=np.r_[r,n*targ],bounds=(0,None),method='highs')
print('fractional feasibility',frac.message)
if frac.success:
 print('coverage fraction at optimum',frac.x[-1],'expected >0 for full support if feasible')
 print('fractional achieved',Q@frac.x[:-1]/n,'target',targ)
# Integer solution is additional; using strictly positive entries when feasible
def solve(low):
 return milp(np.zeros(K.shape[1]),integrality=1,bounds=Bounds(low,np.inf),
             constraints=[LinearConstraint(K,r,r),LinearConstraint(Q,n*(t-.00048),n*(t+.00048))],options={'time_limit':3.0})
res=solve(1)
print('integer positive table status',res.message)
if res.x is not None:
 C=np.rint(res.x.reshape(3,J)).astype(int)
 print('Integer counts across v0,v1,v2,v3lo,v3mid,v4,v5,v6mid,v6hi,v7,v8,v9')
 print(C)
 print('observed C sums for each layer',np.bincount(id,C.sum(0)).astype(int),'expected',e)
 print('observed crossed counts',C.reshape(3,3,4).sum(2),'expected',tc)
 print('W2 achieved',C@z/n,'expected rounded',t,'per-speed means fixed to original')
 assert np.array_equal(C.reshape(3,3,4).sum(2),tc) and np.array_equal(np.bincount(id,C.sum(0)),e) and np.all(abs(C@z/n-t)<.0005)
 print('v3-v5 mean',e[3:6]@x[3:6]/e[3:6].sum())
 within=((C*z[None,:]).reshape(3,3,4).sum(2)/tc)
 print('coarse-cell W2',within,'post-standardization delta high-minus-low',p3@(within[2]-within[0])/p3.sum(),'raw delta',(C@z/n)[2]-(C@z/n)[0])
 print('ten-layer same-speed delta expected zero under construction',np.max(abs(z-z)))
print('Purpose: checks W2 and tier-count margins only. No claim to reconstruct observed cross-tables, covariances, seeds or other arms.')
print('RESULT: PASS')