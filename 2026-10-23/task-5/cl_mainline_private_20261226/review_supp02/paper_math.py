"""Paper-only examples from the supplementary plan, no project implementation imports."""
from math import isfinite, inf, nan
from fractions import Fraction as F
from statistics import quantiles
from hashlib import sha256
from pathlib import Path
import sys
from itertools import product

def check(n, observed, expected):
    print(n, 'observed', observed, 'expected', expected, flush=True)
    if observed!=expected:raise SystemExit(2)

p=Path(__file__).resolve().parents[2]/'cl1329_keyan11/b2_1226/pc_handover_1226_01/ACCEPTANCE_PLAN_WOMD_R5_20261226_SUPP02_GATE_QMIN.md'
check('plan',sha256(p.read_bytes()).hexdigest(),'df46bd1d33c495141389616a965ca10ef4c1828f8e0beb69a8237d2002c518b4')
print(sys.version.split()[0])
def gate(score, threshold):return int(isfinite(score) and score>threshold)
def gain(u,d):return abs(u)-abs(u-d)
def choose(p,menu):
    scores=[abs(p)-abs(p-d) for d in menu]
    k=max(range(len(menu)),key=lambda j:scores[j])
    return menu[k],scores[k]
check('P2 CG before/after',[(gate(2,t),gain(5,2),gate(2,t)*gain(5,2)) for t in (1,2)],[(1,2,2),(0,2,0)])
check('P2 corrupt h',0*gain(5,2)==2,False)
d,s=choose(4,[1,4])
check('P3 S', (d,s,gate(s,4)*gain(5,d)),(4,4,0))
check('P3 corrupt m',1*gain(5,d)==0,False)
check('P3 N6 open closed', [t*gain(5,t*2) for t in [1,0]],[2,0])
check('P3 corrupt h_o',0*gain(5,2)==2,False)
for arm in ['S','CG']:
    cases=[(2,1),(2,2),(2,-inf)]+list(product([inf,-inf,nan],[2,-inf]))
    check('P4 '+arm,[gate(score,t) for score,t in cases],[1,0,1]+[0]*6)
check('P4 equals mutation',int(2>=2)!=gate(2,2),True)
check('P4 finite mutation',int(inf>2)!=gate(inf,2),True)
check('P4 -infty mutation',int(isfinite(-inf) and 2>-inf)!=gate(2,-inf),True)
check('P4 zero old gain changes cell',[str(m)+'0:'+str(m*gain(1,2)) for m in (gate(2,1),0)],['10:0','00:0'])
rows=[]
for (name,p_s,menu,answer) in [
 ('甲',7,[4,7],(1,1,3,6,3,-4,True,True)),
 ('乙',6,[4,6],(1,1,3,5,2,-3,True,False)),
 ('丙',5,[2,5],(0,1,1,4,3,-2,False,True)),
 ('丁',5,[3,5],(0,1,2,4,2,-2,False,False))]:
    u=2;p_g=1;d,score=choose(p_s,menu);e=abs(u-p_g)
    q=abs(p_g-d);z=min(abs(p_g-j) for j in menu)
    val=(gate(score,5),gate(abs(p_g),0),z,q,q-z,gain(u,d)-gain(u,p_g),z>2*e,q-z>2*e)
    check('P15 '+name,val,answer)
    rows.append(val)
def aggregate(pool):
    z=[r[2] for r in pool];n=len(pool)
    vals=[(n,F(sum(z),n),F(sum(r[4] for r in pool),n),F(sum(k<=1 for k in z),n))]
    for test in [lambda a,b:a,lambda a,b:b,lambda a,b:a and b]:
        v=[r[5] for r in pool if test(*r[6:])]
        vals.append((len(v),F(len(v),n),F(sum(v),len(v))))
    return vals
check('P15 both',aggregate([r for r in rows if r[0] and r[1]]),[(2,3,F(5,2),0),(2,1,F(-7,2)),(1,F(1,2),-4),(1,F(1,2),-4)])
check('P15 eligible',aggregate(rows),[(4,F(9,4),F(10,4),F(1,4)),(2,F(2,4),F(-7,2)),(2,F(2,4),-3),(1,F(1,4),-4)])
check('P15 mutation winner would pass bounds but fail exhaustive', (6<=6 and 6-6<=2*abs(7-1),6==rows[0][2]),(True,False))
def demo(a):
    cuts=quantiles([F(x) for x in a],n=100,method='inclusive')
    return [cuts[j-1] for j in [10,25,50,75,90]]
check('example only, linear order statistic, tail tie',demo([r[2] for r in rows]),[F(13,10),F(7,4),F(5,2),3,3])
check('example only, distinct labels',demo([1,21]),[3,6,11,16,19])
def counter(h):
    # Same fold, tau_G=2, tau_S=-infty. Only gate bit association changes.
    vals=[]
    for (u,p_g,p_s,menu),b in zip([(1,2,1,[1]),(2,4,2,[5])],h):
        d,s=choose(p_s,menu)
        m=gate(s,-inf)
        x=m*gain(u,d);y=b*gain(u,p_g)
        vals.append((x,y,m*b*(x-y),m*(1-b)*x,m*b*(gain(u,b*p_g+d)-gain(u,b*p_g))))
    return (sum(h),[z[:2] for z in vals],tuple(F(sum(z[k] for z in vals),len(vals)) for k in [2,3,4]))
bits=[gate(z,2) for z in [2,4]]
check('correct CG count, (X,Y) each, D_I B_S add',counter(bits),(1,[(1,0),(-1,0)],(F(-1,2),F(1,2),F(-5,2))))
check('one permutation, same count, same (X,Y), opposite D_I B_S',counter(bits[::-1]),(1,[(1,0),(-1,0)],(F(1,2),F(-1,2),F(-1,2))))
# Additional signed diagnostic on an integer grid. The proof uses the reverse triangle inequality, not this grid.
counts=[0,0,0]; violations=0
for u,p,d,z in product(range(-4,5),repeat=4):
    e=abs(u-p);q=abs(p-d);r=min(q,abs(p-z))
    a=r>2*e;b=q-r>2*e;delta=gain(u,d)-gain(u,p)
    for i,t in enumerate([a,b,a and b]):counts[i]+=int(t)
    violations+=int((a or b) and delta>=0)
    violations+=int(a and not delta<-(q-r))
    violations+=int(b and not delta< -r)
    violations+=int((a and b) and not delta< -2*e)
print('synthetic grid only',counts)
check('each class nonempty',all(counts),True)
check('delta upper bound violations',violations,0)
print('End: calculations concern mathematical examples only.')
