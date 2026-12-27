"""No protected input. Review of five properties via independent hand cases.
Only existing aggregate used is table I of the cited Batch 2 report."""
from pathlib import Path
import sys,hashlib,numpy as np
from fractions import Fraction as F
print(sys.version,sys.argv,'numpy',np.__version__)
def eq(name,value,expected):
    print(name,'observed',value,'expected',expected)
    assert expected==value
def approx(name,value,expected):
    print(name,'observed',value,'expected',expected)
    assert abs(value-expected)<1.e-10
file=Path(r'cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md')
data=file.read_bytes()
eq('approved Batch 2 digest',hashlib.sha256(data).hexdigest(),'c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9')
rows=[r.split('|') for r in data.decode('utf-8-sig').splitlines()[203:218]]
def at(row,idx):return float(row[idx].split('，')[0].strip())
for s in [20261006,20261007,20261008]:
    z=[r for r in rows if int(r[1])==s]
    eq('seed '+str(s)+' folds',[int(r[2]) for r in z],list(range(5)))
    for k,name in [(3,'S'),(4,'CG'),(6,'N6')]:
        print(s,name,'multipliers',[at(r,k) for r in z])
    eq('S varies across folds '+str(s),len(set(at(r,3) for r in z))>1,True)
eq('same-scale count',sum(at(r,3)==at(r,4) for r in rows),0)
def gain(y,x):return abs(y)-abs(y-x)
def slope(d,b):
    # rounded rational evaluation of secant at positive step below any nonzero kink
    step=F(1,10000)
    return sum(gain(t-b,step*x) for t,x in zip([9,11,11],d))/(3*step)
for x,v in [([2,5,2],[F(5,3),F(-3)]),([1,1,1],[F(1,3),F(-1)])]:
    eq('P20 '+str(x),[slope(x,i) for i in (10,11)],v)
eq('P20 sign reversal',slope([-2,-5,-2],10),F(-5,3))
eq('P20 reversed sign at exact-fit frames still pays',slope([-2,-5,-2],11),F(-5,3))
# All distances are scalar on 30 identical frames, in mm. Ids in original order.
full=[0,1,4,8,12,16,20,24,28]
def greedy(vals):
    reps=[0]
    while len(reps)<min(8,len(vals)):
        unused=[i for i in range(len(vals)) if i not in reps]
        reps.append(max(unused,key=lambda i:min(abs(vals[i]-vals[j]) for j in reps)))
    return reps
rep=greedy(full)
print('P22 ids in greedy order',rep)
R=[full[i] for i in sorted(rep)]
eq('P22 membership',R,[0,4,8,12,16,20,24,28])
def chosen(p,menu,tau=0):
    d=max(menu[1:],key=lambda x:gain(p,x))
    return d if gain(p,d)>tau else 0
def H(y,menu):return max(gain(y,x) for x in menu)
off=ret=lost=0
for pi in range(-4,64):
    p=F(pi,2)
    for tau in [0,1,2,3,4,5]:
        d,b=chosen(p,full,tau),chosen(p,R,tau)
        if d==0:off+=1;assert b==0
        elif d in R:ret+=1;assert b==d
        else:lost+=1
eq('P22 total of unchanged off, retained, deleted '+str((off,ret,lost)),off+ret+lost,68*6)
eq('P22 threshold mutation on retained winner is detectable',(chosen(4,full),chosen(4,R,4)),(4,0))
eq('P22 tie: original id versus greedy order',(chosen(14,R),chosen(14,[full[i] for i in rep])),(12,16) if rep.index(full.index(16))<rep.index(full.index(12)) else (12,12))
eq('P21 negative replacements no-op omitted',max(gain(-1,x) for x in [3,4]),-3)
eq('P21 with no-op',H(-1,[0,3,4]),0)
p,y=1,4
d,b=chosen(p,full),chosen(p,R)
def split(RR):
    a=min(RR,key=lambda i:abs(d-i))
    return a,(gain(y,d)-gain(y,a),gain(y,a)-gain(y,b))
eq('P23 full nearest',split(R),(0,(1,0)))
eq('P23 nearest without no-op',split(R[1:]),(4,(-3,4)))
eq('P23 both totals',sum(split(R)[1]),sum(split(R[1:])[1]))
# Whole-menu H checked via P8. Compression bug: on S_R abstentions skip maximizing H_R.
rows=[]
for p,y in [(4,F(9,4)),(1,F(11,5))]:
    d,b=chosen(p,full),chosen(p,R)
    a=min(R,key=lambda i:abs(d-i))
    ha,hr,sa,sr=H(y,full),H(y,R),gain(y,d),gain(y,b)
    bad=hr if b!=0 else F(0)
    assert ha>=hr>=max(F(0),sr) and ha>=bad>=max(F(0),sr) and ha>=max(F(0),sa)
    rows.append([ha,hr,sa,sr,bad])
    print('p, y; d,b,n; HA HR SA SR HR_bad',p,y,d,b,a,rows[-1])
ha,hr,sa,sr,bad=[F(sum(col),2) for col in zip(*rows)]
eq('true Q',hr/ha*sa-sr,F(7,80))
eq('wrong HR Q',bad/ha*sa-sr,F(-1,16))
eq('any aggregate P21 flags',not (ha>=max(bad,hr,sa,0)),False)
# P24 for the previous 5-fold example: B only exact optimum, omitting B increases minimum.
x=np.array([1,1,1,1.5,1.5]);t=np.array([.95,1.05])[:,None]
err=t-.8*x; yy=err/np.hypot(err,.1)
approx('P24 pooled coefficient normal moment',np.mean(yy*x),0)
eq('P24 missing baseline column independently detectable using B moment',np.mean(yy)>0,True)
print('P24 omitted B moment',np.mean(yy))
print('RESULT: PASS')