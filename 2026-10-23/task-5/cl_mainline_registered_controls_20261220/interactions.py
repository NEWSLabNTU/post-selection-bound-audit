"""T5: python -IB cl_mainline_registered_controls_20261220/interactions.py.
No account, new experiment or individual record. Mathematical examples, not a reconstruction."""
from pathlib import Path
from math import hypot,sqrt,isclose
from statistics import mean
import sys, hashlib, csv
import numpy as np
h=Path(__file__).resolve().parent
b=(h/'MEASURES.txt').read_bytes(); c=(h/'CELLS.tsv').read_bytes()
assert hashlib.sha256(b).hexdigest()=='75ac486466204a67628adb6871ec818fe727600d4b7c275b7e85e15f4dcf6337'
assert hashlib.sha256(c).hexdigest()=='a15be661b8e552d29cee8a1b2e8b65f5882ab506802f71650223a338e047c651'
r=[l.split() for l in b.decode().splitlines() if l.startswith('REG ')]
leg={s:{a[1]:[float(x) for x in a[3:]] for a in r if a[2]==s} for s in ['20261006','20261007','20261008','average']}
out=[]
def L(*a):out.append(' '.join(f'{v:.9f}' if isinstance(v,float) else str(v) for v in a))
L(sys.version,'numpy',np.__version__,'deterministic from released MEASURES rounded to 9 decimal places')
L('Complete-policy gains v C, pointwise comparison of global policies. Worst S of three gates versus best N of three. No choosing per window/day.')
mins=[]
for s,table in leg.items():
    def m(k):return table[k][0]
    x=m('S-C-med');y=m('N6-C-med');rank=m('S-A-S')
    sset=[x];nset=[y]
    for g in ['system','recording']:
        ds=m('S-W-S-'+g);dn=m('N6-W-N6-'+g)
        sset.append(x-ds);nset.append(y-dn)
        ar=x;au=x-rank;br=x-ds
        for bu in [-100.,0.,100.]: # algebra, independent of BU
            R=(ar-au+br-bu)/2;G=(ar-br+au-bu)/2
            assert abs(R-G-(br-au))<1e-8
        L('OBS',s,g,'AR AU BR; R-G; I=0 iff BU equals',ar,au,br,br-au,au+br-ar)
    diff=[a-b for a in sset for b in nset]
    L('FIXED',s,'S=',*sset,'N=',*nset,'min max',min(diff),max(diff),'positive',sum(v>0 for v in diff))
    if s!='average':mins.append(min(diff))
L('Mean minimum when choosing separate complete rules per seed',mean(mins))
L('Counterexample with fixed ranked menus, alternative target at window 2, S acts only on 1, W on 2. C=(0,0). Constant over frames.')
def gains(t,items):
    loss=lambda a:hypot(t[0]-a[0],t[1]-a[1])
    j=loss((0,0))
    v=[j-loss(a) for a in items]
    return j,max([0]+v),v[0],mean(v)
j1,h1,r1,u1=gains((1,0),[(1,0),(-1,0)])
for sign in [1,-1]:
    j2,h2,r2,u2=gains((0,sign),[(sqrt(3),0),(0,4)])
    assert (j1,j2,h1,h2)==(1,1,1,0)
    ar,au,br,bu=(v/2 for v in [r1,u1,r2,u2])
    L('SYNTHETIC',sign,'AR AU BR BU I',ar,au,br,bu,ar-au-br+bu)
    assert abs(ar-au-br+bu-sign/4)<1e-10
L('Observed H & d shape: per pair higher L minus lower L, k looks at consecutive L bins jointly')
cells=list(csv.DictReader(c.decode().splitlines(),delimiter='\t'))
for metric in ['H_native','S - N6']:
    tot=up=0
    for iq in range(1,6):
        triples=[]
        for s in list(leg)[:3]:
            a=[float(x[metric]) for x in cells if x['seed']==s and x['cell'].startswith('Q'+str(iq)+'|') and 'all' not in x['cell']]
            assert len(a)==3
            triples.append(a)
        mono=sum(a<b<c for a,b,c in triples)
        tot+=mono
        if iq>=3:up+=mono
        L('INCREASE',metric,iq,mono,'/3')
    L('MONOTONE',metric,'all',tot,'/15; Q3-Q5',up,'/9')
L('SHARED VEHICLE-DAY MOMENTS. The equality of within-recording and vehicle-day applies only to this sample.')
t=leg['average'];n=243
def root(A):
    s,Q=np.linalg.eigh(A)
    assert np.min(s)>0
    return (Q*np.sqrt(s))@Q.T
# R=original N6 minus W-N6 under recording match; S'=original N6 minus W-N6 under system match.
a,b,c=[t[k] for k in ['N6-W-N6-recording','N6-W-N6-system','N6-allocation']]
x,y,z=[d[-1] for d in (a,b,c)]
cov=(x+y-z)/2
C=np.array([[x,cov],[cov,y]])
m=np.array([a[0],b[0]])
L('means original less two alternatives',*m,'variances, covariance, correlation',x,y,cov,cov/sqrt(x*y))
for mean_,v in [(a[0],x),(b[0],y)]:
    best,k=max((sqrt((i/n)*(1-i/n)*v)-i/n*mean_,i) for i in range(n+1))
    ub=(sqrt(v+mean_**2)-mean_)/2
    assert best<=ub+1e-12
    L('one alternative cap, continuous, finite days, best k, remaining observed W2 at least',ub,best,k,t['S-N6'][0]-ub)
# Only match two pooled means + three unstratified empirical variances, not other estimands.
# The matrices below show why the pairwise bounds cannot be used as a simultaneous guarantee.
E=np.zeros((n,2))
E[:42,0]=1;E[42:100,1]=1
P=E-E.mean(axis=0)
R=root(C);Z=P@R@np.linalg.inv(root(R@(P.T@P/n)@R))@R
for sign in (1,-1):
    X=-m+sign*Z
    assert np.allclose(X.mean(axis=0),-m,rtol=0,atol=1e-10)
    assert np.allclose(X.T@X/n-np.outer(m,m),C,rtol=0,atol=1e-10)
    assert abs(np.var(X[:,0]-X[:,1])-z)<1e-9
    gain=np.maximum(X.max(axis=1),0).mean()
    L('SYNTHETIC 3-options',sign,'gain over N',float(gain),'S minus oracle',float(t['S-N6'][0]-gain))
    for cnt,j in ((42,0),(58,42),(143,100)):L('days',cnt,'deltas vs fixed N',*X[j])
L('These days are synthetic. They need not match the bootstrap, cluster decomposition beyond the day component, seed margins or menu constraints. Mixing system quotas by day need not preserve interventions.')
data=('\n'.join(out)+'\n').encode('utf8')
p=h/'INTERACTIONS.txt'
if p.exists():assert p.read_bytes()==data
else:p.write_bytes(data)
print(p.name,hashlib.sha256(data).hexdigest())
