"""No private data. Half-budget bound using only printed stratum counts, min R, H, H_1/3/7/15.
LP is a proposal mechanism. Certify the final supporting planes with exact integers/rationals.
"""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as F
from math import comb
from decimal import Decimal,localcontext
import numpy as np
import scipy,sys
from scipy.optimize import linprog
print(sys.version,'numpy',np.__version__,'scipy',scipy.__version__)
p=Path(r'cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md')
b=p.read_bytes();print('source',sha256(b).hexdigest(),'expected','c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9')
assert sha256(b).hexdigest()=='c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9'
t=b.decode('utf8').splitlines()
def value(i,j):return F(t[i-1].strip('|').split('|')[j].split()[0].replace(',',''))
def prob(N,k,m):
 m=min(N,m)
 return 1-F(comb(N-k,m),comb(N,m))
def dec(x):
 with localcontext() as ctx:
  ctx.prec=16
  return str(Decimal(x.numerator)/Decimal(x.denominator))
ms=[1,3,7,15]
def dot(x,y):return sum(u*v for u,v in zip(x,y))
eps=F(1,2000)
for model in range(3):
 ix=188+3*model; B=114+2*model; E=144+2*model
 n=[int(value(i,2)) for i in range(ix,ix+3)]
 H=[value(i,4) for i in range(ix,ix+3)]
 r=[int(value(i,3)) for i in range(ix,ix+3)]
 hh=[value(E,j) for j in range(2,6)]
 f=value(B,5); e=value(B,3)
 weights=[F(x,sum(n)) for x in n]
 print('model',t[B-1].split('|')[1],'supports',n,'minima',r,'strata full H',list(map(float,H)))
 print('observed full H, weighted across strata',float(f),float(dot(H,weights)),'expected diff <= .001')
 assert abs(dot(H,weights)-f)<=2*eps
 for rounding in ['ceil','floor']:
  rules=[]
  # Each positive order-statistic spacing w_k pays 1 when the sample hits any of the first k items.
  # Draw a uniform subpool of size r0 from the R real items. J is the number of its top-k elements.
  # For m<=r0, q_m(R,k) = E q_m(r0,J). Also k>=max(1,J).
  # In a half-sized sample the chance of missing all k items is <= gamma^k, gamma=max missed fraction.
  for g,nmin in enumerate(r):
   blocks=[(nmin,False)] if nmin>=15 else [(14,True),(15,False)]
   for size,special in blocks:
    odd=size+(size%2==0)
    gamma=F(1,2) if rounding=='ceil' else F((odd+1)//2,odd)
    for j in range(int(special),size+1):
     q=tuple(prob(size,j,m) for m in ms)
     floor=prob(size,j,size//2) if special else 1-gamma**max(1,j)
     rules.append((g,size,j,q,floor))
  M=np.array([[*q,*[int(g==l) for l in range(3)]] for g,size,j,q,floor in rules],float)
  rhs=np.array([float(z[-1]) for z in rules])
  v=hh+[u*w for u,w in zip(H,weights)]
  lp=linprog(-np.array(v,float),A_ub=M,b_ub=rhs,bounds=(None,None),method='highs')
  print('case',rounding,'proposal',lp.message)
  if lp.x is None:continue
  # Original four m coefficients as fixed rationals, each free offset made feasible for every bin in its support.
  lam=[F(int(round(x*10**9)),10**9) for x in lp.x[:4]]
  beta=[];active=[]
  for g in range(3):
   z=min((floor-dot(lam,q),size,j) for a,size,j,q,floor in rules if a==g)
   beta.append(z[0]);active.append(z[1:])
  gap=min(floor-dot(lam,q)-beta[g] for g,size,j,q,floor in rules)
  print('exact half inequalities verified',len(rules),'minimum slack',gap,'expected >=0','binding (size,J)',active)
  assert gap>=0
  print('lambda',list(map(str,lam)),'beta decimal display',list(map(dec,beta)))
  lo=dot(lam+beta,v)
  cert=lo-eps*(sum(map(abs,lam))+dot(list(map(abs,beta)),weights))
  print('rounding safe lower half H',dec(cert),'full H',dec(f),'gain upper %',dec(100*((f+eps)/cert-1)),'last half upper mm',dec(f+eps-cert),'pp of E',dec(100*(f+eps-cert)/(e-eps)))
  print('trivial check',0<cert<=f+eps,'expected True')
  assert 0<cert<=f+eps
print('Only upper bounds on growth of ratio of means; no lower bound on growth beyond nonnegativity, no extrapolation beyond actual full menus.')
print('RESULT: PASS')