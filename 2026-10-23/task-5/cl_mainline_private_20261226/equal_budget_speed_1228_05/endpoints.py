"""Integer-count counterexample. Native strata and tier margins fixed, joint distribution constructed."""
import sys, re, math, itertools, hashlib,json
from pathlib import Path
from fractions import Fraction as F
import numpy as np
print('python -B -u',sys.version,'numpy',np.__version__,'no RNG')
src=json.loads(r'''{"6":["cl1329_keyan11\\b2_1226\\deliv\\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md","c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9"],"7":["cl1329_keyan11\\b2_1226\\deliv3\\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md","bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470"],"8":["cl1329_keyan11\\b2_1226\\b2_item4b_01.py","b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683"]}''')
def doc(i):
 p,h=src[str(i)]; b=Path(p).read_bytes()
 v=hashlib.sha256(b).hexdigest()
 print(p,v,'expected',h); assert v==h
 return b.decode("utf-8-sig").splitlines()
a,b,py=[doc(i) for i in (6,7,8)]
def item(rows,n):
 x=[line.replace('\\','') for line in rows if line.startswith('C'+str(n)+' | ')]
 assert len(x)==1
 return x[0]
def parse(line,key):return F(line.split(' '+key+'=',1)[1].split(' ')[0].strip('"'))
def readA(n,key):return parse(item(a,n),key)
def show(arr):return [round(float(a),10) for a in arr]

N=readA(762,'n')
g=[readA(i,'n') for i in (889,893,897)]
t=[readA(i,'W2') for i in (889,893,897)]
e=[F(x) for x in b[102].split('|')[3].strip().split(',')]
w=[parse(item(b,128+j),'n') for j in range(10)]
z=[(parse(item(b,128+j),'inc:S.F0')-parse(item(b,128+j),'inc:N6.F0'))*w[j]/e[j] for j in range(10)]
dot=lambda u,v:sum(x*y for x,y in zip(u,v))
assert sum(g)==sum(e)==N
mu=dot(z,e)/N
off=mu-dot(t,g)/N
print('z rescales zero-extended increments',show(z),'t',show(t),'mean',float(mu),'balance shift',float(off),'expected abs < 1e-10 mm')
assert abs(off)<F(1,10**10)
t=[v+off for v in t]

s=np.array([0,1,2,3,3,4,5,6,6,7,8,9])
c=np.repeat(np.arange(3),4)
# Positive integer counts (synthetic). P3 totals chosen as in earlier demonstration,
# P10 counts per layer as in the NDPNet report. Separately track the two speed boundaries.
v3low=265; v6high=223
n12=np.array([*e[:3],v3low,e[3]-v3low,e[4],e[5],e[6]-v6high,v6high,*e[7:]],dtype=int)
C=np.array([[433,282,418],[409,266,396],[398,259,386]])
adj=np.array([0,0,32,-32,0,-12,27,-15,-28,28,0,0])
def regroup(mat,ids):return mat@np.eye(1+max(ids),dtype=int)[ids]
T=np.zeros((3,12),int)
for j in range(3):
  k=np.flatnonzero(c==j)
  for r in (0,2):
    T[r,k]=np.rint(n12[k]*C[r,j]/n12[k].sum()).astype(int)
    T[r,k[-1]]+=C[r,j]-T[r,k].sum()
T[1]=n12-T[0]-T[2]
T[0]-=adj
T[2]+=adj
T10=regroup(T,s)
print('synthetic 3x12',T,'3x10',T10,sep='\n')
print('P3 cells observed',regroup(T,c),'target former synthetic grid',C,'P10 observed',T10.sum(0),'target',show(e),'G',T10.sum(1),'target',show(g))
assert min(T.ravel())>0 and np.array_equal(regroup(T,c),C) and list(T10.sum(0))==e and list(T10.sum(1))==g
ref=np.outer(T10.sum(1),T10.sum(0))/int(N)
V=np.sqrt(np.sum((T10-ref)**2/ref)/(2*int(N)))
print('Cramer V',V,'v1-small v2-large',T10[0,1]/int(e[1]),T10[2,2]/int(e[2]),'peak share',np.max(T10/T10.sum(0)),'smallest cell',T10.min())
T0,T1,T2=[[F(int(x)) for x in u] for u in T10]
means=[dot(h,z)/k for h,k in zip((T0,T1,T2),g)]
beta=(t[2]-t[0])/(means[2]-means[0]);alpha=t[0]-beta*means[0]
y=[alpha+beta*r for r in z]
mid=[(e[j]*z[j]-(T0[j]+T2[j])*y[j])/T1[j] for j in range(10)]
R=[y,mid,y]
actual_t=[dot(h,r)/k for h,r,k in zip((T0,T1,T2),R,g)]
actual_z=[(T0[j]*R[0][j]+T1[j]*R[1][j]+T2[j]*R[2][j])/e[j] for j in range(10)]
print('constant-endpoint conditional means',show(y),'middle conditional means',show(mid),'alpha, beta',float(alpha),float(beta))
print('G means',show(actual_t),'expect',show(t),'Z means',show(actual_z),'expect',show(z))
print('all-three-equal composition predictions',show(means),'residuals',show([x-y0 for x,y0 in zip(t,means)]))
print('composition-only high-low and contrast bound given V',float(means[-1]-means[0]),math.sqrt(2*dot(e,[(x-mu)**2 for x in z])*(1/g[0]+1/g[2]))*V)
assert actual_t==t and actual_z==z
D=[]
for j in range(3):
    vv=[k for k in range(12) if c[k]==j]
    bar=[sum(int(T[r,k])*R[r][int(s[k])] for k in vv)/int(C[r,j]) for r in range(3)]
    D.append(bar[2]-bar[0])
D10=[R[2][k]-R[0][k] for k in range(10)]
avg=sum(int(d)*v for d,v in zip(C.sum(0),D))/N
print('P3',show(D),'P3 average',float(avg),'raw',float(t[-1]-t[0]),'P10 deltas',show(D10),'P10 average',float(dot(D10,e)/N))
print('Check exact sufficient statements: all P3 signs positive, ten-layer H-L zeros, exact tier and layer margins. Not original CIs or actual outcomes.')
assert all(x>0 for x in D) and all(x==0 for x in D10)
print('RESULT: PASS')