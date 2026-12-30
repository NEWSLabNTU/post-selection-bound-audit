"""Direction-score corollary, matching, scope of W3, and approved MTR summaries. All axes in the test have nonzero length."""
from pathlib import Path
from hashlib import sha256
import json,numpy as np,sys
print(sys.version,np.__version__)
def test(tag,x,y,tol=2e-11):
    print(tag,'observed',x,'expected',y,'tolerance',tol)
    assert np.allclose(x,y,atol=tol,rtol=0)
rng=np.random.default_rng(282024)
# Analytical product and residual worlds S=(1,Sigma), T=(1,Tau), q=sqrt(2).
sigma=np.array([1.,1.,-1.,-1.]);tau=np.array([1.,-1.,1.,-1.])
h=(sigma-tau)/np.sqrt(2);target=sigma/np.sqrt(2)
A=np.mean(h*target);C=np.mean(h*h);eta=max(A,0)/C
test("A,C,eta,exact decrease in weighted squared direction risk,conservative guarantee",[A,C,eta,np.mean(target**2-(target-eta*h)**2),A*A/4],[.5,1,.5,.25,.0625])
for tag,group in [('prior-product',sigma),('menu-signal',np.zeros(4))]:
    b=np.array([target[group==k].mean() for k in group])
    split=[np.mean(b*b),np.mean((target-b)**2)]
    test(tag+' prior vs added perpendicular squared energy',split,[.5,0] if tag=='prior-product' else [0,.5])
# 10000 synthetic probability measures over F x menus x outcomes, all operations weighted.
def dot(x,y):return (x*y).sum(-1,keepdims=True)
def unit(x):return x/np.sqrt(dot(x,x))
n=10000
def X(*s):return rng.normal(size=(n,)+s)
p=unit(X(3,1,1,2)); s=X(3,4,1,2); t=X(3,4,1,2)
q=np.minimum(np.sqrt(dot(s,s)),np.sqrt(dot(t,t)))
def perp(x):return x-p*dot(p,x)
h=perp(unit(s)-unit(t))
U=unit(X(3,4,5,2)+X(3,1,1,2)+s-t)
weight=q*rng.uniform(0,1,(n,3,4,5,1)); weight/=weight.sum((1,2,3),keepdims=True)
def E(x):return (weight*x).sum((1,2,3),keepdims=True)
def cond(x,ax):return (weight*x).sum(ax,keepdims=True)/weight.sum(ax,keepdims=True)
A=E(dot(U,h)); C=E(dot(h,h));eta=A.clip(0)/C;I=eta*A
b=cond(U,(2,3)); m=cond(U,(3,))
miss=E(dot(perp(b),perp(b))); fresh=E(dot(perp(m-b),perp(m-b)))
test("conservative lower and energy upper violations on 10000 measures",[(I+2e-11<A.clip(0)**2/4).sum(),(I>miss+fresh+2e-11).sum()],[0,0])
test("orthogonal decomposition accuracy",np.max(abs(miss+fresh-E(dot(perp(m),perp(m))))),0)
for tag,scalar in [('no move',0.),('arbitrary signed per record',X(3,4,5,1)),('nonnegative, gated',X(3,4,5,1).clip(0))]:
    e=U-scalar*p;w=e-eta*h
    test(tag+" max absolute risk identity deviation",np.max(abs(E(dot(e,e)-dot(w,w))-I)),0)
# Paired diagnostic, no distribution assumption needed for algebra. 
size=256
y=lambda:rng.normal(size=(size,30,2))
L=lambda x:np.linalg.norm(x,axis=2).mean(1)
u,d,db,s,t,s0,t0,f=[y() for _ in range(8)]
a,beta=[rng.uniform(0,1,(size,1,1)) for _ in range(2)]
V=L(u-d-a*s); W=L(u-db-beta*t); W1=L(u-d-a*t);W2=L(u-d-a*t0);W3=L(u-db-beta*s0);F=L(u-d-a*f)
ds=rng.multinomial(size,np.ones(size)/size,size=2000)/size
test("split, reverse, same-weight student and two-recipe interaction, max error for 2000 draws",
   max(np.max(abs(ds@x)) for x in [(W-V)-(W-W1)-(W1-W2)-(W2-V),(W-V)-(W-W3)-(W3-V),(W2-V)-(W2-F)-(F-V),(W2-V)-(W-W3)-(W2-W)-(W3-V)]),0)
p=Path(r'cl_mainline_private_20261226\mtr_womd_sc_resume_1227\tail.json')
dat=p.read_bytes(); observed=sha256(dat).hexdigest()
print('MTR supplied aggregate SHA observed',observed,'expected','946ad18ac665962d6b2af813a6dc263312f880969b12abeb9308ea75f8667cd8')
assert observed=='946ad18ac665962d6b2af813a6dc263312f880969b12abeb9308ea75f8667cd8'
j=json.loads(dat)
for scope,n,goal in [('all',5858,[.1221,.5903]),('own',3247,[.2203,1.0649])]:
    x=j['by_support'][scope];c=x['pairs']['CG|F0'];d=j['donor'][scope]
    test('MTR '+scope+' support',[x['n'],d['n']],[n,n])
    test('MTR '+scope+' S-CG and S-T rounded',np.round([c['point'],d['point']],4),goal)
    print('paired intervals CG',c['ordinary95'],'donor',d['A95'],'CG-T derived point only',d['point']-c['point'])
    test('intervals contain zero: CG yes, T no',[c['ordinary95'][0]<=0<=c['ordinary95'][1],d['A95'][0]<=0<=d['A95'][1]],[True,False])
print('RESULT: PASS')