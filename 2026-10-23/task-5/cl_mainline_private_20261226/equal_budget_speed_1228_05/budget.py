"""Exact small calculations. Original precision here means the reported claim numbers. No case records."""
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
print('A. Native E, full H, Hm, mean N, per H and per E; own eligible cases')
vals={}
for i,j,name in ((762,818,'NDPNet'),(774,830,'AutoBot'),(786,842,'Wayformer')):
 n=readA(i,'n');E=readA(i,'E');H=readA(i+2,'H');L=readA(i+3,'nR')
 draws=[readA(j+k,'rm'+str(m)) for k,m in enumerate([1,3,7,15])]
 assert all((name+' own') in item(a,z) for z in [i,i+2,i+3,j,j+1,j+2,j+3])
 print(name,int(n),show([E,H,*draws,L]),'pct retained',show([100*d/H for d in draws]),'pct of native',show([100*d/E for d in [*draws,H]]))
 vals[name]=n,E,H,L,draws
N,E,H,L,draws=vals['NDPNet']
A,EA,HA,LA,da=vals['AutoBot']
assert 'same_set=yes' in item(b,167) and readA(899,'n')==A-N and readA(883,'n')==A-N
total=round(A*LA)
print('AB total action count',total,'integer check',float(A*LA-total),'expected abs < 1e-6')
assert abs(A*LA-total)<F(1,10**6)
lo,hi=readA(899,'nR_min'),readA(899,'nR_max')
size_range=[(total-(A-N)*x)/N for x in (hi,lo)]
extrema_range=[(total-(A-N-1)*x-y)/N for x,y in ((hi,lo),(lo,hi))]
print('AB excluded',int(A-N),'per-window min and max',lo,hi,'common N interval',show(size_range),'using at least one of each extreme',show(extrema_range))
print('Example if same pool and all swaps crossed, NOT measured',float(14*(L/31+17)))
proxy=(H-draws[-1])/E/math.log2(L/15)*100
print('unverified extrapolation slope pp',proxy,'old approx menu charge',proxy*math.log2(L/LA),'own gap pp',float(100*(H/E-HA/EA)),'same extrapolation if only change length to common bound, pp', sorted([proxy*math.log2(L/x) for x in extrema_range]))
print('proof subset W/N exact sizes but zero intersection',item(a,310).split('contains ')[1],item(a,313).split('contains ')[1])
# Rank budget calculation using combinations of gains, independent of production code
def h(G,m):
 n=len(G);m=min(n,m)
 return sum(max(0,x)*F(math.comb(n-j-1,m-1),math.comb(n,m)) for j,x in enumerate(sorted(G, reverse=True)))
# Exhaustive 4 -> 2 thinning on discrete menus, then 1, and 6 -> 3 -> 2, ties and losses allowed
print('uniform thinning test')
for n,k,m in ((4,2,1),(6,3,2),(6,4,3),(6,5,4)):
 err=[];best=0
 for G in itertools.combinations_with_replacement((-3,0,2,4),n):
    v=sum(h(g,m) for g in itertools.combinations(G,k))/math.comb(n,k)
    err.append(abs(v-h(G,m)))
    assert h(G,n)>=h(G,k)>=h(G,m)
 print('n,k,m',n,k,m,'enumerated sorted menus',len(err),'max exact abs error',max(err),'expected 0');assert not max(err)
# Minimal amount and accessibility examples; all outcomes are artificial
print('Synthetic with E=100, K=30. (H_K, H_15, H_15/H_K)')
for label,G in [('one gain of 20',[20]+[0]*29),('one gain of 10',[10]+[0]*29),('all gains of 20',[20]*30)]:
 print(label,show([h(G,30),h(G,15),h(G,15)/h(G,30)]))
print('same marginal uniform Bernoulli 0 or 1, all perfectly dependent vs independent, m=15',.5,1-2**-15)
print('B. Read the full-precision decimal values bound by the two documents.')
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
var=dot(e,[(u-mu)**2 for u in z])/N
var_t=dot(g,[(u-mu)**2 for u in t])/N
factor=math.sqrt(2*var*(N/g[0]+N/g[2]))
print('using all digits, gap',float(t[2]-t[0]),'factor',factor,'minimum V from contrast',float(t[2]-t[0])/factor,'necessary V from three means',math.sqrt(var_t/(2*var)))
# Exact weighted Euclidean projection with active-set candidate fixed from rounded diagnostic,
# verify primal equality, feasibility, duality + sign exactly for these full-precision inputs
xs=[g[j]*e[k]/N for j in range(3) for k in range(10)]
bound=[26,12,15]
rows=[[F(k==i%10) for i in range(30)] for k in range(10)]
rows+=[[F(j==i//10) for i in range(30)] for j in range(2)]
rows+=[[z[i%10]*int(j==i//10) for i in range(30)] for j in range(2)]
rows+=[[F(k==i) for i in range(30)] for k in bound]
bvec=e+g[:2]+[g[j]*t[j] for j in range(2)]+[F(0)]*len(bound)
q=len(rows)
rhs=[v-dot(x,xs) for v,x in zip(bvec,rows)]
Z=[[sum(a*b*x for a,b,x in zip(A,B,xs)) for B in rows]+[res] for A,res in zip(rows,rhs)]
for j in range(q):
 pivot=Z[j][j];assert pivot
 Z[j]=[x/pivot for x in Z[j]]
 for i in range(q):
    if i!=j:
        Z[i]=[x-Z[i][j]*a for x,a in zip(Z[i],Z[j])]
lam=[zrow[-1] for zrow in Z]
dx=[dot(col,lam) for col in zip(*rows)]
T=[x*(1+u) for x,u in zip(xs,dx)]
primal=sum((v-x)**2/x for v,x in zip(T,xs))
dual=2*dot(rhs,lam)-dot(xs,[x*x for x in dx])
conditions=[min(T)>=0,min(lam[-len(bound):])>=0,all(dot(y,T)==b0 for y,b0 in zip(rows,bvec)),dot(T[20:],z)==g[2]*t[2],primal==dual]
print('nonnegative counts, multipliers, constraints, last mean, exact primal=dual',conditions,'expected all True');assert all(conditions)
print('continuous nonnegative table minimum',float(primal),'V',math.sqrt(primal/(2*N)),'minimum count',float(min(T)),'active cells',bound,'dual multipliers',show(lam[-3:]))
print('fractional table, abstract conditional mixture only',np.array(show(T)).reshape(3,10))
print('C. Counterexample to use of V=0.25 as a sufficient condition, or as an implication of an adjusted contrast.')
# At contrast-only least V, the untested middle group would remain at mu. Conversely, endpoint means can
# be equal within each stratum while the third group carries other differences. Use a small shift only.
# fractional table with nearly independent menu and speed margins, z and t fixed; force adjusted endpoints to tie
p=[v/N for v in g]
hshift=F(1,20)
M=list(xs)
# add hshift of layer count to the high cell at peak v2 and subtract from v6, with low cells opposite
for j,sg in [(0,-1),(2,1)]:
 for k,s in [(2,1),(6,-1)]:
    M[10*j+k]+=sg*s*hshift*min(e)
# choose common fixed endpoint conditional means y_k, then compute the middle values needed for z
wgt=(g[0]*t[0]+g[2]*t[2])/(g[0]+g[2])
y=[wgt]*10
r=g[2]*(t[2]-wgt)/(2*hshift*min(e));y[2]+=r;e6shift=r*e[2]/e[6];y[6]-=e6shift
# revise r so the two perturbed terms sum to the correct gap, given layers of unequal size
r=g[2]*(t[2]-wgt)/(hshift*min(e)*(1+e[2]/e[6]))
y[2]=wgt+r;y[6]=wgt-r*e[2]/e[6]
mid=[(e[k]*z[k]-(M[k]+M[20+k])*y[k])/M[10+k] for k in range(10)]
yy=y+mid+y
sim=[dot(M[i:i+10],yy[i:i+10])/g[i//10] for i in (0,10,20)]
print('simulated tier means',show(sim),'expected',show(t),'V',math.sqrt(sum((v-x)**2/x for v,x in zip(M,xs))/(2*N)),'min cell',float(min(M)),'equal endpoints true, middle different, conditional means range',min(show(yy)),max(show(yy)))
assert sim==t and all(dot(M[k::10],yy[k::10])==e[k]*z[k] for k in range(10)) and min(M)>0
print('RESULT: PASS')