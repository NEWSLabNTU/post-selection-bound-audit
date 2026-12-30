"""Deterministic geometrical and gate examples, no labels, models or network.
Run from T5 using python -B -u cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_06\\rank.py. Units mm per frame. No randomness."""
from pathlib import Path
import hashlib,math,sys,itertools,json
from collections import Counter
from statistics import mean
root=Path(__file__).resolve().parent.parents[2]
ref=[["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_PAIRED_FUTURES.md","6eebddec317da4e93e16edc61ce9fc9c290352b4b4c5021f279eb1dfe669c314"],["cl_mainline_private_20261226\\mainline_board6_1228_merge_10\\MAINLINE_BOARD_6_20261228_r7_4.md","456a1af2a49cb2598ba682e4417f3534cc8206c8b3c8ef4418b0425f80ffd7a2"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md","437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md","f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md","7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md","5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9"],["cl_mainline_private_20261226\\mainline_board6_1228_merge_10\\icml_audit45_review_05\\PAIRED_FUTURES_REVIEW.md","3819152ae5d37e1be0c8d752c6b5edf7a2eea731eef3ca0b4b3cde66ce254b5f"],["cl_mainline_private_20261226\\mainline_board6_1228_merge_10\\icml_audit45_review_05\\records\\bridge.txt","e711467f574587361baff88f813ec383066cdd3eef366a4b7a4b3a74e62b4fa3"],["cl_mainline_second_use_20261226\\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_PAIRED_FUTURES_2.txt","b723b61d443c4a0811dfbc3195436efb59f0030990992e6fc7c274ba0af79fe4"]]
print('Python',sys.version,'standard library. No draws.')
receipts=[ref[-1][0],r'cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_05\CLAIMS_PAIRED_FUTURES_REVIEW.txt']
for i,n in zip([0,6],receipts):
    txt=(root/n).read_text(encoding='utf-8-sig').strip()
    print(n,'expected RESULT: PASS and matching hash observed',txt.splitlines()[-1],ref[i][1] in txt, hashlib.sha256((root/n).read_bytes()).hexdigest())
    assert txt.endswith('RESULT: PASS') and ref[i][1] in txt
for k,hh in ref:
    obs=hashlib.sha256((root/k).read_bytes()).hexdigest()
    print('REF',k,'expected',hh,'observed',obs)
    assert obs==hh
b=(root/ref[1][0]).read_text(encoding='utf-8-sig').splitlines()
for i in [84,85,95,114,123,161,162,163]:print('Board display row',i,b[i-1])
counter=0
def expect(tag,observed,answer):
    global counter
    print(tag,'observed',observed,'expected',answer)
    assert observed==answer,tag
    counter+=1
D=math.dist
a=lambda x,y:tuple(i+j for i,j in zip(x,y))
times=lambda s,x:tuple(s*v for v in x)
def dist(law,x):return math.fsum(D(z,x)*w for z,w in law)
def centered(m,dx):
    return [(a(m,times(s,dx)),p) for s,p in [(-1,.4),(0,.2),(1,.4)]]
def opt(M,fn):return min(range(len(M)),key=lambda i:fn(M[i]))
zero=(0,0);m=(2,2)
A=(3,2);B=(2,2.8)
M=[A,B]
Qx=centered(m,(1,0));Qy=centered(m,(0,1)); Q2=centered(m,(2,0))
md=opt(M,lambda d:D(m,d))
def summary(Q,real):
    k=opt(M,lambda d:dist(Q,d))
    qb=M[md]; qa=M[k]
    return (k,dist(Q,zero)-dist(Q,qa),dist(Q,qb)-dist(Q,qa),D(m,qa)-D(m,qb),dist(real,qb)-dist(real,qa),D(qa,qb))
print('Examples: choice 0=A,1=B, gate score, model reward b, center sacrifice h, real Z, distance cap')
for name,q in [('x',Qx),('y',Qy),('x2',Q2)]:
    print(name,summary(q,q))
expect('2D point choice',md,1)
expect('shapes horizontal,vertical,wide horizontal', [summary(z,z)[0] for z in [Qx,Qy,Q2]],[0,1,0])
# Window target support can have the same subgroup proportions, replicated 200 times if desired.
def merge(L1,L2):return [(x,w/2) for x,w in L1+L2]
def world(tag,Q,P):
    data=[summary(q,p) for q,p in zip(Q,P)]
    pooled=merge(*P)
    fixed=opt(M,lambda d:dist(pooled,d))
    Z=mean(row[4] for row in data)
    gp=mean(dist(p,M[fixed])-dist(p,M[row[0]]) for row,p in zip(data,P))
    print(tag,'real Z',Z,'model b',mean(row[2] for row in data),'best constant action',fixed,'excess over best constant',gp)
    return Z,fixed,gp
u=world('matched',[Qx,Qy],[Qx,Qy])
v=world('one common true law',[Qx,Qy],[Qx,Qx])
w=world('swapped',[Qx,Qy],[Qy,Qx])
expect('identical positive Z, opposite advantage over best common action',(u[0]==v[0],u[0]>0,u[2]>0,v[2]<0),(True,True,True,True))
expect('wrong shape turns predicted gain into loss',w[0]<0,True)
# Identical Q predictions and 2 subgroups. Cross-use the shapes with the same m and same gate.
for lab,p in [('matched',[Qx,Qy]),('common',[Qx,Qx]),('swapped',[Qy,Qx])]:
    diff=mean(summary(q,pi)[4]-summary(qbad,pi)[4] for q,qbad,pi in zip([Qx,Qy],[Qy,Qx],p))
    print('centered-shape exchange',lab,diff)
    expect('shape exchange sign '+lab,(diff>0)-(diff<0),{'matched':1,'common':0,'swapped':-1}[lab])
# Actual gate vs forced. A constant true displacement per window; toy threshold is a score already present.
z=[summary(q,[(y,1.)]) for q,y in [(Qx,A),(Q2,B),(Q2,B)]]
tau=z[1][1]
opens=[int(row[1]>tau) for row in z]
expect('fixed gate with strict >',opens,[1,0,0])
zo=mean(o*row[4] for o,row in zip(opens,z))
zc=mean((1-o)*row[4] for o,row in zip(opens,z))
zf=mean(row[4] for row in z)
print('gate threshold',tau,'open contribution',zo,'closed contribution',zc,'forced',zf,'center score constant',D(m,zero)-D(m,B))
expect('gate sign reversal',(zo>0,zf<0,abs(zo+zc-zf)<1e-13),(True,True,True))
# Analytical scalar countercheck: strictly worse at center but preferred under nonzero spread.
# Expected norm loss is additive, hence identical across trajectory couplings with same per-time marginal.
def seqcost(laws,d):
    return sum(w*mean(D(x,y) for x,y in zip(t,d)) for t,w in laws)
coupling1=[((x,x),p) for x,p in Qx]
coupling2=[((x,a(m,times(-1,(x[0]-m[0],x[1]-m[1])))),p) for x,p in Qx]
expect('equal marginal laws all four two-frame action costs paired or reversed',
    max(abs(seqcost(coupling1,t)-seqcost(coupling2,t)) for t in itertools.product(M,repeat=2))<1.e-12,True)
# 200 vs 100, constructed with same empirical center. At a 50/50 shape mixture the full scoring chooses B.
Z200=merge(Qx,Qy)
expect('odd-only sensitivity can differ in deterministic order',[summary(z,z)[0] for z in [Z200,Qx]],[1,0])
# Family of geometric checks, symmetric pairs plus positive center atom ensure unique framewise medians.
def svec(r):
    l=math.hypot(*r)
    return tuple(i/l for i in r) if l else (0,0)
def sub(x,y):return tuple(i-j for i,j in zip(x,y))
V=[(0,0),(-1,0),(1,0),(0,.8),(.6,-.8),(2,0),(.01,0),(-.3,.2)]
mx=Counter();cases=sw=ties=0
for x,y,opts in itertools.product(V,V,itertools.combinations(V,3)):
    law=merge(centered(zero,x),centered(zero,y))
    L=[D(d,zero) for d in opts]
    R=[dist(law,d) for d in opts]
    j=min(range(len(L)),key=L.__getitem__);k=min(range(len(R)),key=R.__getitem__)
    r=dist(law,zero)
    q=L[j]; b=R[j]-R[k]; h=L[k]-L[j]; gap=D(opts[j],opts[k])
    sw+=int(j!=k);ties+=int(j!=k and (abs(b)<1e-12 or abs(h)<1e-12))
    # joint certificate by triangle and reverse triangle, per frame
    rhs=2*sum(w*min(gap,D(t,zero)) for t,w in law)
    for outcome in V:
        gain=D(outcome,opts[j])-D(outcome,opts[k])
        proj=sum(xi*yi for xi,yi in zip(svec(sub(outcome,opts[j])),sub(opts[k],opts[j])))
        for label,vv in [('pred nonnegative',-b),('sac nonnegative',-h),('pred<=q',b-q),
                             ('b+h<=2r',b+h-2*r),('tight local bound',b+h-rhs),('real abs',abs(gain)-gap),
                             ('D<=g',gain-proj),('real triangle',gain+h-2*D(outcome,zero))]:
            mx[label]=max(mx[label],vv)
        cases+=1
print('checks include ties. combinations / action changes / changes with ties:', cases//len(V),sw,ties)
for key,v in mx.items():print(key,'max positive violation observed',v,'expected <=1e-11');assert v<=1e-11
expect('number of instances',cases,8*8*56*8)
print('PASS',counter,'core checks plus',len(mx),'inequality checks')