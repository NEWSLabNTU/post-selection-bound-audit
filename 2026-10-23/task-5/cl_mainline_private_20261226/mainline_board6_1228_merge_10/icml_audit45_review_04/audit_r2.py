"""Display-value arithmetic, exact finite-law checks, no random seed or evaluation records."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
from collections import defaultdict
from itertools import combinations,product
import re,sys,json
here=Path(__file__).resolve().parent
root=here.parents[2]
refs=[["cl_mainline_private_20261226\\cl_dg_1227\\JUDGEMENT_STRENGTHEN_CEILING_20261228.md","b44cffb499a44b3a25ef6d57739499a2590fad9d3f39f41949ee216db236a603"],["cl_mainline_private_20261226\\mainline_board6_1228_merge_10\\icml_audit45_review_03\\FOUR_TERM_HINDSIGHT_S45.md","f6b053e7249298d6050e1f38e9b974b3ffbc2dff8bae7ddbc94fca8320754e9e"],["cl_mainline_private_20261226\\mainline_board6_1228_merge_10\\MAINLINE_BOARD_6_20261228_r7_4.md","456a1af2a49cb2598ba682e4417f3534cc8206c8b3c8ef4418b0425f80ffd7a2"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md","7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md","5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9"],["cl1329_keyan11\\da29\\e2e_02\\fit29\\k6_cells.py","d23889c26c0eb86951979f91bc371b0450771456391db4a9b5fd41dbe1efebe6"],["cl_mainline_board_dense_20261222\\MAINLINE_BOARD_DENSE_20261222.md","7319f78c11320798ed697062124839089bc4d5f1682ee20f9e3b9a5894c77c09"],["cl_mainline_private_20261226\\cl_dg_1227\\CLAIMS_JUDGEMENT_STRENGTHEN_CEILING_20261228.txt","6a4b0546719750f19e80b8dcc6c219ebc67ed980d01ede5de1d2750ac67a0bb7"],["cl_mainline_operations_20261222\\DENSE_T1_ADMIN_RECEIPT_20261222_r2.md","13dad8ae9b6e5527af915127e9005e4132588b71ecbdad063441e0122c7836fa"],["cl_mainline_operations_20261222\\DENSE_FOUR_RECEIPT_20261222_r2.md","8ff6ad15c48c623792e2ed6ad2268946b510eadff9738fd96e7c7d031dbcc49d"],["cl1329_keyan11\\deep_1225\\sec4\\deep_sec4_01.py","e441bec0d7a96128c22b547147cb01e51491ba190ac3eb5081b2a6ecaf29d5e0"],["cl1329_keyan11\\deep_1225\\deep_02.py","72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md","437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e"],["cl1329_keyan11\\deep_1225\\sec4\\deliv\\DELIV_SEC4_20261226_r4.md","d89388875b31763a09f91fcb7fbbe91cd49a1a4342097dab4fbf200faef2e013"],["cl_mainline_private_20261226\\mainline_board6_1228_merge_10\\icml_audit45_review_04\\basis.py","9d29d1ef72c762d32502802914ca5df695ecea99f5534fc0ecd1715a3b96a169"],["cl_mainline_private_20261226\\mainline_board6_1228_merge_10\\icml_audit45_review_04\\records\\basis.txt","293893bd6e0fe5039fb6f9e3cdaaa907f688b0aef3450f15c1bd871fc667a52a"]]
print(sys.version,"standard library, exact rational enumeration")
checks=0
def chk(tag,got,want):
    global checks
    print(tag,"observed",got,"expected",want)
    if got!=want:raise ValueError(tag)
    checks+=1
for idx,(path,digest) in enumerate(refs,1):
    chk("C%02d"%idx,sha256((root/path).read_bytes()).hexdigest(),digest)
t=['']+(root/refs[2][0]).read_text('utf-8-sig').splitlines()
def row(n):return [s.strip() for s in t[n].split('|')[1:-1]]
def val(n,j):return [F(s) for s in re.findall(r'[+-]?\d+(?:\.\d+)?',row(n)[j].replace('−','-'))]
def fmt(v):return [round(float(x),8) for x in v]
chk('own eligible headers',row(82)[1:],['NDPNet','Wayformer','AutoBot','DenseTNT','MTR'])
chk('DenseTNT five folds',row(205)[5],'都是 CG')
chk('cross-check fixed vs other-fold point, DenseTNT',val(204,5)[0],val(123,5)[0])
print('Model H, delta, percent, numerator-endpoints-divided-by-fixed-H (not joint CI); positive 7% slack mm for displayed upper')
pct=[]
for j,c in enumerate([1,2,3,5,6],1):
    h=val(85,j)[0]
    delta=val(204 if c==5 else 123,c)
    z=[100*x/h for x in delta]
    print(row(82)[j],float(h),fmt(delta),fmt(z),'slack',float(h*F(7,100)-delta[2]))
    pct.append(round(float(z[0]),1))
chk('rounded points',pct,[.8,2.2,3.1,-121.1,.3])
print('AutoBot H at 7% using numerator upper only',float(val(123,3)[2]/F(7,100)))
# Same numerator and denominator marginals. 3% of draws on each upper or lower tail.
def q975(xs):
    xs=sorted(xs)
    a=F(39,40)*(len(xs)-1)
    i=int(a)
    return xs[i]+(xs[i+1]-xs[i])*(a-i)
abH=val(85,3)[0]
hi=val(123,3)[2]
base=val(123,3)[0]
deltas=[hi]*3+[base]*97
h1=[F('87.5')]*3+[abH]*94+[F('89.478')]*3
def ratios(hh):return q975([v/h for v,h in zip(deltas,hh)]*200)
chk('same margins, opposite decisions',(ratios(h1)>F(7,100),ratios(h1[::-1])>F(7,100)),(True,False))
print('toy 97.5% quantiles, in %',fmt([100*ratios(h1),100*ratios(h1[::-1])]))
g=val(118,5)[0];h=val(85,4)[0];v=val(91,4)[0]
frac=(g-h)/(g-h*v)
print('display values: G,H,S^P and remaining gap fraction',fmt([g,h,v*h,frac]))
chk('percent, one decimal',round(float(frac*100),1),38.0)
# Check sensitivity to rounded displays. No claim on private precision.
corners=[(x-y)/(x-y*z) for x,y,z in product([g-F(5,1000),g+F(5,1000)],[h-F(5,10000),h+F(5,10000)],[v-F(5,10000),v+F(5,10000)])]
print('if nearest displayed bins, percent endpoints',fmt([100*min(corners),100*max(corners)]))
print('S replay minus CG, NDPNet / AutoBot, rounded mm',fmt([val(302,2)[0]-val(118,1)[0],val(303,2)[0]-val(118,3)[0]]))
# 1-D ADE, repeat along time or place on x-axis. Two actions. Gain for keeping native 0 equals 0.
def expected(p,f):return sum(w*f(y) for y,w in p.items())
def gain(y,a):return abs(y)-abs(y-a)
def dist(p,a):
    chk('mass',sum(p.values()),1)
    law=defaultdict(F)
    for y,w in p.items():law[gain(y,a)]+=w
    return dict(law)
def curve(p,a,q,n):
    d=dist(p,a)
    mean=expected(p,lambda y:gain(y,a))
    V=max(0,mean);G=expected(p,lambda y:gain(y,q))
    z={0:F(1)}; U=[];L=[]
    for m in range(1,n+1):
        b=defaultdict(F)
        for old,w in z.items():
            for v,w2 in d.items():b[old+v]+=w*w2
        z=b
        # Training-panel maximum and true independent test value, ties keep native.
        U.append(sum(max(0,k)*w for k,w in z.items())/m)
        L.append(sum((w*mean if k>0 else F(0)) for k,w in z.items()))
    chk('all m cross-test <= optimum <= train and nonincreasing',all(l<=V<=u for l,u in zip(L,U)) and all(i>=j for i,j in zip(U,U[1:])),True)
    return U,L,V,G
def mix(pm,pp):return {v:(pm.get(v,0)+pp.get(v,0))/2 for v in set(pm)|set(pp)}
def mixcurves(a,b):
    return tuple([(v+w)/2 for v,w in zip(j,k)] if isinstance(j,list) else (j+k)/2 for j,k in zip(a,b))
def show(n,k):
    U,L,V,G=k
    print(n,'m=1,2,5,10,20 U',fmt(U[i-1] for i in (1,2,5,10,20)),'L',fmt(L[i-1] for i in (1,2,5,10,20)))
    print('  V, G, V-G, foresight, [U1-U20,U1-L10]',fmt([V,G,V-G,U[0]-V,U[0]-U[19],U[0]-L[9]]))
pm={0:F(3,5),1:F(1,5),4:F(1,5)}
pp={2:F(3,5),1:F(1,5),-2:F(1,5)}
pooled=mix(pm,pp)
chk('conditional and global means',[expected(p,lambda y:y) for p in (pm,pp,pooled)],[1,1,1])
proxy=curve(pooled,2,1,20)
conditional=mixcurves(curve(pm,2,1,20),curve(pp,2,1,20))
for label,k in [('independent true = pooled donor in either world',proxy),('informative true',conditional)]:show(label,k)
chk('same observed H, q',[(a[0][0],a[3]) for a in [proxy,conditional]],[(F(4,5),F(1,5))]*2)
chk('opposite gaps with correct mean prior',[a[2]-a[3] for a in (proxy,conditional)],[F(-1,5),F(1,5)])
chk('donor curve crosses between 10 and 20, true informative never below CG',(proxy[0][9]>proxy[3]>proxy[0][19],min(conditional[0])>conditional[3]),(True,True))
print('first crossing on all 1..20, donor',next(i for i,u in enumerate(proxy[0],1) if u<proxy[3]))
# One real outcome + m-1 draws from Q: same expected curve here because real marginal identical; the donor uses no X.
rare=curve({100:F(199,200),0:F(1,200)},199,0,20)
show('rare catastrophic loss',rare)
chk('rare set: no residual advantage even though high retained', (rare[2],rare[0][19]==F(199,200)**20,rare[0][19]/rare[0][0]>F(9,10)),(0,True,True))
print('rare retention %',float(100*rare[0][19]/rare[0][0]))
# Merely exchangeable: copy a single draw repeatedly, each marginal correct.
chk('identical copies U_20 vs true optimum', (expected(pooled,lambda y:max(0,gain(y,2))),proxy[2]),(F(4,5),0))
# For a fixed 20 scenario set uniform over all m-subsets, finite panel upper vs its empirical optimum.
# For m<20 test the chosen action on complement. Check this bracket on a smaller finite population.
panel=[0,0,0,1,1,1,1,2,2,2,2,2]
d=[gain(y,2) for y in panel];total=sum(d);n=len(d);vstar=F(max(0,total),n)
prev=None;fail=0
for m in range(1,n+1):
    sums=[sum(k) for k in combinations(d,m)]
    u=F(sum(max(0,k) for k in sums),m*len(sums))
    l=F(sum(total-k for k in sums if k>0),(n-m)*len(sums)) if m<n else None
    fail+=int(u<vstar or (prev is not None and u>prev) or (l is not None and l>vstar))
    prev=u
chk('finite panel uniform subset means violations and endpoint',(fail,prev),(0,vstar))
# Signed condition proxy. Direction loss bound at q. Average of unit residuals; zero at zero.
def sgn(x):return (x>0)-(x<0)
chk('at q=1 pooled directional mean',expected(pooled,lambda y:sgn(y-1)),0)
# Fixed realized prefix can go up. Known sign D(2)=+2 on Y=2.
chk('prefix nonmonotone', [max(0,F(sum(gain(y,2) for y in (0,2,2)[:m]),m)) for m in (1,2,3)], [0,0,F(2,3)])
print('fraction is not a capture ratio, toy y=10 native d=1, C=4 S=5 q=2: ratio',(gain(10,5)-gain(10,2))/gain(10,1))
print('m=20 is a mean over panels, not the decision limit')
out=here/'records'/'synthetic.json'
with out.open("x",encoding="utf-8") as f:
    json.dump({k:{'U':list(map(float,r[0])),'L':list(map(float,r[1])),'V':float(r[2]),'G':float(r[3])} for k,r in [('donor',proxy),('stratified',conditional),('rare',rare)]},f,ensure_ascii=True)
print('synthetic.json',sha256(out.read_bytes()).hexdigest())
print('RESULT: PASS',checks,'comparisons. No real futures or per-scene data.')
