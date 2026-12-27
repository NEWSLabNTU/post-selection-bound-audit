"""Only synthetic trajectories. Independent checks of the one-page definitions."""
import math,random,datetime
from statistics import fmean as mean
rng=random.Random(133022)
z=((0.,0.),)*30
def v(x,y=0):return ((x,y),)*30
def randomv():return tuple((rng.uniform(-17,17),rng.uniform(-11,11)) for i in range(30))
def add(a,b,k=1):return tuple((x+k*u,y+k*w) for (x,y),(u,w) in zip(a,b))
def J(a):return mean(math.hypot(*p) for p in a)
def same(a,b):assert abs(a-b)<1e-9,(a,b)
def split(e,deltas):
    J0=[J(x) for x in e]
    def gain(i,j):return J0[i]-J(add(e[i],deltas[i][j]))
    a,b=[max(range(len(m)),key=lambda j:gain(i,j)) for i,m in enumerate(deltas)]
    def M(i,j):return J(add(e[i],deltas[j][a]))-J(add(e[i],deltas[j][b]))
    ss,st,ts,tt=[M(i,j) for i in range(2) for j in range(2)]
    de=((ts-ss)+(tt-st))/2
    dd=((st-ss)+(tt-ts))/2
    R=gain(0,a)-gain(0,b)+gain(1,b)-gain(1,a)
    d=J(add(e[0],e[1],-1))
    same(de+dd,R);same(tt-ss,R)
    assert R>=-1e-10 and abs(de)<=2*d+1e-10 and max(R-2*d,0)<=max(dd,0)+1e-10<=abs(dd)+1e-10
    if e[0]==e[1]:same(de,0.)
    if deltas[0]==deltas[1]:same(dd,0.)
    return de,dd,R,d
assert split((z,z),([z,v(2)],[z,v(1)]))[:3]==(0.,0.,0.)
assert split((v(1),v(4)),([z,v(-1),v(-4)],)*2)[:3]==(6.,0.,6.)
assert split((v(1),v(1)),([z,v(-1),v(2)],[z,v(2),v(-1)]))[:3]==(0.,6.,6.)
rows=[split((v(1),v(2)),([z,v(-1)],[z,v(-7)])),split((v(3),v(1)),([z,v(-5)],[z,v(-4)]))]
assert rows[0][0]==-1 and rows[1][1]==-1
for i in range(500):
    es=(randomv(),randomv())
    ms=tuple([z]+[add(randomv(),es[k],-1) for _ in range(4)] for k in range(2))
    w=split(es,ms)
    for x,y in zip(w,split(es[::-1],ms[::-1])):same(x,y)
    rows.append(w)
for k in (0,1):
    assert min(w[k] for w in rows)<0<max(w[k] for w in rows)
    same(sum(mean(w[k] if i%5==g else 0 for i,w in enumerate(rows)) for g in range(5)),mean(w[k] for w in rows))
assert mean(max(w[2]-2*w[3],0) for w in rows)<=mean(abs(w[1]) for w in rows)
def donor(A,draws,swaps):
    if A:assert swaps
    if not draws or len(draws)!=20:return (None if A else 0,None,None,None)
    best=[max((J(e)-J(add(e,m)) for m in swaps),default=0) for e in draws]
    h=mean(max(0,b) for b in best)
    return A*mean(best),(1-A)*h,A*h,h
assert donor(1,[z]*20,[v(2),v(5)])==(-2.,0.,0.,0.)
assert donor(1,[z]*19,[v(-1)])[0] is None and donor(0,None,[])[0]==0
ds=[donor(i%2,[v(1),v(-1)]*10,[v(-1)]) for i in range(15)]
same(mean(x[1]+x[2] for x in ds),mean(x[3] for x in ds))
ratio=lambda a,b:a/b if b>0 else None
assert ratio(1,0) is ratio(1,-1) is None and ratio(-2,1)==-2 and ratio(3,2)>1
print(datetime.datetime.now().astimezone().isoformat(),'PASS synthetic only 500 random pairs plus two negative examples; pure paths, abstentions, negative components, strata, inequalities, AM-prime, missing draws and nonpositive denominators')
