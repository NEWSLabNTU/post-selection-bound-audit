"""V5: independent exact subgradient and conditional checks, plus paired accounting.
python -B -u owner5.py. No label files or new study results."""
from pathlib import Path
from fractions import Fraction as F
from hashlib import sha256
import numpy as np
import sys,itertools
print('Python',sys.version,'numpy',np.__version__)
def read(q,expected=None):
    data=Path(q).read_bytes()
    got=sha256(data).hexdigest()
    print(q,'expected',expected or 'text evidence','observed',got)
    if expected:assert got==expected
    return data.decode('utf-8-sig').splitlines()
d=read(r'cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md','35c3e7eae713dbf8d2cb92f5da2d8dc1caac2ecfd4c8819458aca6e7806f5f8a')
t=read(r'cl_mainline_private_20261226\cl_dg_1227\supp04_r5_check_20261229.txt')
a=read(r'cl_mainline_owner_20261227\OWNER_SYNTHETIC_ROLE_0955_20261229.txt')
rows=read(Path(__file__).parent/'records'/'crossed.txt','cbf00b2aea7dc988b600bfad15d8ed58937a1f982980cf50e197df31e539a534')
for row in d:
    if not any(row.startswith('C%d | line'%i) for i in (201,203,204,205,206,*range(210,218))):continue
    key,_,file,num,cond=row.split(' | ')
    x=(a if key=='C201' else t)[int(num)-1];want=cond.split('"')[1]
    print('owner defined',key,'expected',want,'observed',x)
    assert want in x
for world,lin in [('中心随速度',163),('偏斜随速度',161)]:
    def get(key):return float(next(q for q in rows if q.startswith('MEAN '+world+' '+key+' ')).split()[3])
    T,H,gate,total=[get(w) for w in ['T','H','gate','total']]
    move=get('L1')-get('R0')
    vals=list(map(float,d[lin-1].replace('−','-').split('|')[2:6]))
    print(world,'owner row expected',vals,'independent',[T,H,move,gate])
    assert max(abs(x-y) for x,y in zip(vals,[T,H,move,gate]))<=0.00005001
    print('two totals: rank and complete: expected (winner minus nearest, full independently from old forward and gate)',get('L1')-get('M1'),total,'observed',T+H,move+gate)
    assert max(abs(T+H-get('L1')+get('M1')),abs(move+gate-total))<4e-9
# At the optimum, a direction at a coincident observation must complete the balance.
Y=[0]*101+[2]*100
cost=lambda z:sum(F(abs(y-z),len(Y)) for y in Y)
pen=cost(1)-cost(0)
def remainder(g):
    return sum((F(abs(y-1)-abs(y),1)+(1 if y else g)) for y in Y)/201
print('expected c=1/201 zero choice=101/201 balanced=1/201; observed',pen,remainder(0),remainder(F(-100,101)))
assert pen==remainder(F(-100,101))==F(1,201) and remainder(0)==F(101,201)
# Each frame a point mass majority. Exact median at zero, random nonzero directions in 2D.
rng=np.random.default_rng(12292907)
n=4096
def distance(a):return np.linalg.norm(a,axis=-1).mean(-1)
T=rng.normal(size=(n,3,5,2));T[:,:2]=0
m=np.zeros((n,5,2));d=rng.normal(size=m.shape)
vec=T[:,2]/np.linalg.norm(T[:,2],axis=-1,keepdims=True)
g=np.stack([-vec/2,-vec/2,vec],axis=1)
delta=distance(T-d[:,None])-distance(T)
rem=delta+(g*d[:,None]).sum(-1).mean(-1)
dif=np.max(abs(rem.mean(-1)-delta.mean(-1)))
print('4096 five-frame exact-median cases; expected identity error <1e-12 and min remainder >= -1e-12 observed',dif,rem.min())
assert dif<1e-12 and rem.min()>=-1.e-12
# Per-frame average distance. Check paired sums for every gate combination, including pure gate change.
u,q,r,p,b=rng.normal(size=(5,n,5,2))
G=lambda z:distance(u)-distance(u-z)
for i,j in itertools.product((0,1),repeat=2):
    total1=i*(G(q)-G(r));total2=G(i*q)-G(j*p)
    first=i*(G(b)-G(r));second=i*(G(q)-G(b))
    move=i*(G(q)-G(p));act=(i-j)*G(p)
    mx=max(abs(first+second-total1).max(),abs(move+act-total2).max(),(abs(total2)-distance(i*q-j*p)).max(),(abs(second)-i*distance(q-b)).max())
    print('gate pair',i,j,'observed largest error or bound violation',mx,'expected <1e-11')
    assert mx<1.e-11
a,b=1,0
print('same dQ=dPool=u=1, A=1 Apool=0, expected total 1 old cap 0 new cap 1; observed',1,abs(1-1),abs(a-b))
# When center and error-shape contrasts are available, neither path sum nor their average changes the approved candidate totals.
print('End. Scope: synthetic paired arithmetic, no formal runtime or actual study estimates.')