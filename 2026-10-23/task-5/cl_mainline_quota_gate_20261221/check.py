"""Recompute from released aggregate tables only. No execution code imported."""
from pathlib import Path
from hashlib import sha256
import math, json
from statistics import mean
h=Path(__file__).resolve().parents[1]/'cl999_heldout_protected_build_prep/exec_glue/cl999h'
man=(h/'SHA256SUMS_SUMMARIES_CL999H_02.txt').read_text(encoding='utf-8-sig')
def read(f):
    raw=(h/'summaries/registered'/f).read_bytes()
    sha=sha256(raw).hexdigest()
    assert sha+' *registered/'+f in man
    print(f,sha)
    return json.loads(raw)
def show(*xs):
    print(*(f'{x:.10f}' if type(x)==float else x for x in xs))
def eq(x,y):
    assert math.isclose(x,y,rel_tol=0,abs_tol=2e-10),(x,y)
T=read('contrasts_theta.json.indexed')['tables']
R=read('action_rates.json')
Q=read('matching_rates.json')
O=read('o3_pairs.json')['systems']
C=read('coverage.json')
assert C['effective_days']==C['recordings']==243 and C['eligible']==4817
ss=sorted(R)
assert ss==['20261006','20261007','20261008']
both='average'
seeds=ss+[both]
X,Y,W,GS,GN,Z='S-C-med','N6-C-med','S-N6','S-W-S-recording','N6-W-N6-recording','S-A-S'
v=lambda s,k:T[k][s]['point']
for k in (X,Y,W,GS,GN,Z,'S-W-S-system','N6-W-N6-system'):
    eq(mean(v(s,k) for s in ss),v(both,k))
for s in seeds:
    x,y,w,gs,gn,z=[v(s,k) for k in (X,Y,W,GS,GN,Z)]
    eq(x-y,w)
    show(s,'V_S V_N W2',x,y,w)
    for rule in ('recording','system'):
        a,b=v(s,'S-W-S-'+rule),v(s,'N6-W-N6-'+rule)
        ds,dn=x-a,y-b
        eq(ds-dn-(b-a),w)
        show(s,rule,'G_S D_S G_N D_N Dgap GNgap',a,ds,b,dn,ds-dn,b-a)
        assert b>a>0 and ds>0
    for k in [GS,GN]:
        show(s,k,*(T[k][s][t][p] for t in ('day','cluster') for p in ('low','high')))
    d=x-gs
    u=x-z
    show(s,'U0 S-A G_S contrast interaction_const qmin qmax',u,z,gs,z-gs,gs-u,u-z,d-gs)
    for q in (-20.,0.,20.):
        rank=(z+d-q)/2
        select=(gs+u-q)/2
        eq(rank-select,z-gs)
        eq(rank+select,x-q)
    for t in ('day','cluster'):
        lo=lambda k:T[k][s][t]['low']
        hi=lambda k:T[k][s][t]['high']
        show(s,t,'joint-membership only: D_S low, D_N low/high, Dgap low, Z-GS low',lo(X)-hi(GS),lo(Y)-hi(GN),hi(Y)-lo(GN),lo(W)+lo(GN)-hi(GS),lo(Z)-hi(GS))
B=C['effective_days']*20
D=B-C['eligible']
terms=[]
for s in ss:
    ranges=[]
    mass=[]
    for arm,k in [('S',GS),('N6',GN)]:
        r=R[s][arm]
        c=R[s]['W-'+arm+'-recording']
        assert c['acted']==r['acted']==Q[s][arm]['recording']['acted']
        eq(c['day_equal_rate'],r['day_equal_rate'])
        lost=Q[s][arm]['recording']['not_selected']
        extra=B*r['day_equal_rate']-r['acted']
        assert 0<=extra<=D
        lower=lost/B
        upper=(lost+min(extra,D-extra))/B
        g=v(s,k)
        ranges.append((g/upper,g/lower))
        mass.append((lower,upper))
        show(s,arm,'acts rate exchanges extra tlo thi gainpair_lo hi',r['acted'],r['day_equal_rate'],lost,extra,lower,upper,*ranges[-1])
    assert ranges[1][0]>ranges[0][1]
    gs,gn=v(s,GS),v(s,GN)
    # With G>0, the symmetric exchange-mass component increases in tN/tS.
    mn=lambda ratio:((1-1/ratio)*gn+(ratio-1)*gs)/2
    a,b=mn(mass[1][0]/mass[0][1]),mn(mass[1][1]/mass[0][0])
    lc,uc=gn-gs-b,gn-gs-a
    assert lc>b
    terms.append((a,b,lc,uc))
    show(s,'Gdiff mass_lo hi value_lo hi min_value_share',gn-gs,a,b,lc,uc,lc/(gn-gs))
a,b,lc,uc=map(mean,zip(*terms))
show('mean by seed Gdiff mass_lo hi value_lo hi min_value_share',v(both,GN)-v(both,GS),a,b,lc,uc,lc/(v(both,GN)-v(both,GS)))
for i,j in [(0,1),(0,2),(1,2)]:
    f=lambda k:v(ss[i],k)-v(ss[j],k)
    show('contrast',i+6,j+6,'dW dVS -dVN dGS dDS dGN dDN',f(W),f(X),-f(Y),f(GS),f(X)-f(GS),f(GN),f(Y)-f(GN))
cov=lambda a,b:mean((v(s,a)-v(both,a))*(v(s,b)-v(both,b)) for s in ss)
eq(cov(X,W)-cov(Y,W),cov(W,W))
show('three-point descriptive covariance split',cov(X,W)/cov(W,W),-cov(Y,W)/cov(W,W))
s=ss[1]
rate=lambda a:R[s][a]['day_equal_rate']
x,y,z=map(rate,('S','N6','N6-1se'))
assert 0<z<x<y
vs,vn,vt=v(s,X),v(s,Y),O[s]['N6-1se - C-med']['value']
a,b=x-z,y-x
avg=(vn-vt)/(a+b)
delta=3.1852250056378315
lo,hi=vs-vt-a*avg,vs-vn*x/y
coef=a*b/(a+b)
show('07 rates S N strict strictV middleV middlemean',x,y,z,vt,vn-vt,avg)
show('07 matched t, Wlo Whi, gap coefficient, gap to Delta, selected mean to Delta',a/(a+b),lo,hi,coef,(lo-delta)/coef,(vs-vt-delta)/a)
for top in (2.,-5.,-8.):
    bottom=(vn-vt-a*top)/b
    wt=vs-vt-a*top
    eq(wt,lo-coef*(top-bottom))
    show('illustrative middle strata only: top bottom W',top,bottom,wt)
print('All accounting identities and bounds passed.')
