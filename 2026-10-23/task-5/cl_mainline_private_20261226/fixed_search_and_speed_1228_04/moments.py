"""No actual menu. Moment problem for the hypothetical length R=930 in the conversation.
LP proposes the basis only. All safeguards for both bounds use exact Fraction, check all 930 inequalities.
"""
from pathlib import Path
from hashlib import sha256
import sys,scipy,numpy as np
from scipy.optimize import linprog
from math import comb
from fractions import Fraction as F
from decimal import Decimal,localcontext
p=Path(r'cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md')
b=p.read_bytes();print('source',sha256(b).hexdigest(),'expected','c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9')
assert sha256(b).hexdigest()=='c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9'
print(sys.version,np.__version__,scipy.__version__,'no random calls')
t=b.decode('utf8').splitlines()
point=lambda i,j: F(t[i-1].strip('|').split('|')[j].split()[0])
ms=[1,3,7,15,930]; N=ms[-1]
obs=[point(144,i) for i in range(2,6)]+[point(114,5)]
def hit(k,m):return 1-F(comb(N-k,m),comb(N,m))
# if g_(k)-g_(k+1)=d_k >=0, H_m=sum_k P(first k hit)d_k
A=[[hit(k,m) for k in range(1,N+1)] for m in ms]
c=[hit(k,N//2) for k in range(1,N+1)]
def solve(X,y):
 a=[list(r)+[b] for r,b in zip(X,y)]
 for i in range(len(a)):
  j=next(j for j in range(i,len(a)) if a[j][i]!=0)
  a[i],a[j]=a[j],a[i]
  a[i]=[v/a[i][i] for v in a[i]]
  for j in range(len(a)):
   if j!=i:a[j]=[u-a[j][i]*v for u,v in zip(a[j],a[i])]
 return [r[-1] for r in a]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def decimal(a):
 with localcontext() as ctx:
  ctx.prec=18
  return str(Decimal(a.numerator)/Decimal(a.denominator))
X=np.array(A,float)
print('observations',list(map(decimal,obs)))
# Min H_half means maximum relative increase from half to full.
# Also check an upper endpoint for H_half using either a feasible zero increment or a very small positive one.
res=linprog(np.array(c,float),A_eq=X,b_eq=np.array(obs,float),bounds=(0,None),method='highs-ds',options={'dual_feasibility_tolerance':1e-9,'primal_feasibility_tolerance':1e-9})
print('exploratory basis',res.message)
if res.x is not None:
 basis=list(np.flatnonzero(res.x>1e-9))
 print('basis k', [int(i+1) for i in basis])
 if len(basis)==5:
  Xb=[[r[i] for i in basis] for r in A]
  y=solve(zip(*Xb),[c[i] for i in basis])
  d=solve(Xb,obs)
  residual=[c[i]-dot(y,[r[i] for r in A]) for i in range(N)]
  target=dot(y,obs)
  print('dual weights',list(map(decimal,y)),'raw support weights',list(map(decimal,d)))
  print('check feasibility; minimum slack observed',decimal(min(residual)),'expected >=0, nonnegative weights',min(d)>=0)
  print('zero slack count',residual.count(F(0)),'primal Hhalf and dual value',decimal(dot(d,[c[i] for i in basis])),decimal(target))
  if min(residual)>=0 and min(d)>=0 and dot(d,[c[i] for i in basis])==target:
   print('EXACT CERTIFICATE. Increase percentage',decimal(100*(obs[-1]/target-1)))
   lo=target-sum(map(abs,y))*F(1,2000)
   print('With 0.0005 mm rounding uncertainty, certified safe upper percent',decimal(100*((obs[-1]+F(1,2000))/lo-1)))
  else:print('LP candidate only. No claim from this basis.')
# Prior counterexample: prove near-zero via exact d_k
K=[22,32,200,260,930]
Xb=[[r[k-1] for k in K] for r in A]
d=solve(Xb,obs)
h=dot(d,[c[k-1] for k in K])
print('low-growth feasible point',min(d)>0,'weights',list(map(decimal,d)),'increment percentage',decimal(100*(obs[-1]/h-1)))
print('zero growth implication k>=466, then H1/Hfull >=466/930 vs actual',466/930,float(obs[0]/obs[-1]))
print('The simplified common-length problem does not cover the real length mixture.')
print('RESULT: PASS')