"""Run from T5 with python -B. Only existing aggregate tables and a finite toy distribution."""
import sys, csv, platform, hashlib
from pathlib import Path
from decimal import Decimal as D
from itertools import product
from math import sqrt, hypot, isclose
from collections import defaultdict
print("Python",platform.python_version(),"deterministic arithmetic; no labels, random draws or project runtime")
p=Path('cl1303_keyan10_mainlines/paper')
def table(name):
    row=Path(name).read_bytes()
    print(str(name),hashlib.sha256(row).hexdigest())
    return list(csv.reader(row.decode('utf-8-sig').splitlines(),delimiter='\t'))[1:]
both=table(p/'BOTH.tsv')
band=table(p/'BANDS.tsv')
ctrl=table('cl1304_keyan10_execution/paper/CONTROL.tsv')
def one(a):
    values=list(a)
    assert len(values)==1
    return D(values[0])
def eq(a,b):assert abs(a-b)<D('1e-12'),(a,b)
def get(key,k='average'):return one(r[3] for r in band if r[:3]==['nuPlan held-out',k,key])
print('Fixed system averages (mm, point contrasts, no new sampling intervals)')
for row in both[:2]:
    assert row[0]=='AutoBot' and row[2]=='3'
    name=row[1]
    b,y,x,n,s,z=map(D,row[5:11])
    eq(b+y,n);eq(y+x,z);eq(n+x,s)
    if name=='WOMD':
        for k,v in [('W4',y),('W2',x),('W1',z),('C-eval-S0',b)]:eq(v,one(r[3] for r in band if r[:3]==[name,'pool',k]))
    elif name=='nuPlan held-out':
        eq(y,get('N6-C-med'));eq(x,get('S-N6'));eq(z,get('S-C-med'))
    else:raise ValueError()
    assert s>0 and z>0
    eq(2*n-s,n-x);eq(2*y-z,y-x);eq((n-x)-(y-x),b)
    print(name,'B W4 W2 S-C N6-S0 S-S0',*[f'{v:.6f}' for v in (b,y,x,z,n,s)])
    print('raw no-input share %, net-of-C N6 share %, raw majority margin, net-of-C majority margin (mm)',*[f'{v:.6f}' for v in (100*n/s,100*y/z,n-x,y-x)])
print('nuPlan S action-set comparison on fixed S windows. Whole evaluation weights, units mm.')
print('system N6-C S-N6 S-C S-AS AS-C AS-N6 W4-W2')
for k in ['20261006','20261007','20261008','average']:
    y=get('N6-C-med',k);x=get('S-N6',k);z=get('S-C-med',k)
    eq(y+x,z)
    a=one(r[2] for r in ctrl if r[:2]==['S-A-S',k])
    eq(x,one(r[2] for r in ctrl if r[:2]==['S-N6',k]))
    print(k,*[f'{v:.6f}' for v in (y,x,z,a,z-a,x-a,y-x)])
print('Toy geometry. 30 frame mean norm, unit mean shift at scale 1. Donor direction sampled independently at the same scale.')
# Known feature X=(axis z, sign cue h, scale r). Future direction equals the menu axis with
# probability 5/8. When axes coincide, the best arm is the one with correct sign.
def g(menu,action,axis,sign,r):
    return sum((t/15.5)*r*(1-hypot(action*(menu==0)-sign*(axis==0),
                                   action*(menu==1)-sign*(axis==1))) for t in range(1,31))/30
def example(q):
    total=oracle=donor=policy=0.
    # Enumerate all outcomes, then choose the best expected action conditional on X.
    visible=defaultdict(float)
    for z,h,r in product([0,1],[-1,1],[1,2]):
        post=[0.,0.,0.]
        for axis,sign in product([0,1],[-1,1]):
            prob=(5/8 if axis==z else 3/8)*(q if sign==h else 1-q)
            gains=[g(z,a,axis,sign,r) for a in (0,1,-1)]
            for i,v in enumerate(gains):post[i]+=prob*v
            oracle+=prob*max(gains)/8
            donor+=max(gains)/32
            total+=prob/8
            visible[(z,r,axis,sign)]+=prob/8
        policy+=max(post)/8
    assert isclose(total,1) and isclose(oracle,1.5*5/8) and isclose(donor,.75)
    target=1.5*max(0,(5/8)*(2*q-1)+(3/8)*(1-sqrt(2)))
    assert isclose(policy,target,abs_tol=1e-13)
    print('q',q,'E[H], E[Hdonor], rho, optimum conditional gain, gain/E[H]',*[f'{u:.9f}' for u in (oracle,donor,donor/oracle,policy,policy/oracle)])
    return visible
a=example(.5);b=example(.9)
err=max(abs(a[k]-b[k]) for k in a)
assert set(a)==set(b) and err<1e-13
print('maximum discrepancy in joint pmf (menu,scale,future), excluding the sign cue',err)
