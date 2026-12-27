"""Synthetic columns and independent analytic fits; all coordinates in mm.
Run python -B slope_scope.py. No user data. Training columns represent given
cross-fitted predictions, not a simulation of the underlying forecasting nets.
"""
import sys
import numpy as np
print('Python',sys.version,'numpy',np.__version__,'cmd',sys.argv)
seed=272762
rng=np.random.default_rng(seed)
draws=2000
print('seed',seed,'B',draws)
def eq(n,a,b):
    print(n,'observed',a,'expected',b)
    assert np.allclose(a,b,atol=1.e-10,rtol=1.e-11)
def gt(n,a,b):
    print(n,'observed',a,'expected >',b)
    assert a>b
def q(x):return np.quantile(x,[.025,.975])
def J(u):return np.linalg.norm(u,axis=-1).mean(axis=-1)
def A(e,x):
    r=np.linalg.norm(e,axis=-1)
    return np.where(r>0,(e*x).sum(-1)/np.where(r>0,r,1),-np.linalg.norm(x,axis=-1)).mean(-1)

# Inclusion of the frozen baseline in last round's example.
T=np.array([.95,1.05])
a=np.array([1,1,1,1.5,1.5])
def old(w):return np.hypot(T[:,None]-a*w,.1).mean()
def dot(t):return t/np.hypot(t,.1)
eq('old pooled 3-col scaled optimum: derivative',np.mean(a*dot(T[:,None]-.8*a)),0)
eq('old pooled 4-col baseline-only solution: radial and scale moments',
    [np.mean(dot(T-1)),np.mean(dot(T[:,None]-1)*a)],[0,0])
v=np.hypot(T-1,.1).mean()
print('old R0-V and Rplus-V',old(.8)-v,np.hypot(T-1,.1).mean()-v)
eq('old full rank common optimum via B',v,np.sqrt(.0125))
# One-sided slopes: base near but past optimum. Same residual all 30 frames.
s=np.array([-.25,.50])
c=np.eye(2)
x=np.array([c[0],c[1],c[0]+c[1]])
b=x.sum(0)
u=np.array([1.,1.9])
e=u-b
print('u X b d',u,x,b,s)
gt('S score at p=(1,1), gate=0',np.linalg.norm(x[2])-np.linalg.norm(x[2]-s),0)
print('slope S and full gain',A(e[None],s),J(e[None])-J((e-s)[None]))
gt('3 cheap own slopes all strictly negative',-max(A(e[None],xx) for xx in x),0)
print('3 slopes',[A(e[None],xx) for xx in x],'slope along -b',A(e[None],-b))
eq('S step is cheap reallocation',np.array([.75,1.5,1.0])@x,b+s)
eq('cheap optimum fits exactly',np.array([1.,1.9,0.])@x,u)

# Synthetic OOF procedure, fold index 0..4. Each outer fold has 2 speed
# groups x 300 cases. Inner predictions on each training fold have "a=.6"
# for the first 200 of 300, a=1 for the rest; no dependence on excluded
# labels. Held-out a=.6 in folds 0,1,2 and 1 in folds 3,4.
def opt(p):
    left=np.ones_like(p,dtype=float); right=np.ones_like(left)/.6
    for _ in range(72):
        t=(left+right)/2
        d=p*.6*dot(1-.6*t)+(1-p)*dot(1-t)
        left=np.where(d>0,t,left);right=np.where(d>0,right,t)
    return (left+right)/2
def risk(w,p):
    return p*np.hypot(1-.6*w,.1)+(1-p)*np.hypot(1-w,.1)
w=float(opt(2/3))
other=1/.98
print('OOF weights B',w,other,other,'and V',0,other,other,1)
eq('inner B derivative',2*.6*dot(1-.6*w)+dot(1-w),0)
eq('inner residual along columns using V coeffs',[.6*0+1,1*0+1,.98*other,.98*other],np.ones(4))
gt('inner non-tied training improvement',(risk(w,2/3)-.1)/3,1.e-6)
N=3000
print('5 held folds by 2 groups of 300, 3 identical seeds paired by case, 30 frames, all 3 columns independent')
u=np.empty((N,30,2));u[:]=[1,.1];u[:,10:20]=[.1,1]
X=np.zeros((N,3,30,2))
a=np.repeat([.6,.6,.6,1.,1.],600)
X[:,0,0:10,0]=a[:,None];X[:,1,10:20,1]=1;X[:,2,20:30,0]=1
s=np.zeros_like(u);s[:,:10,0]=1
p=X[:,0]+X[:,1]
gt('S gate open every case',min(J(p)-J(p-s)),0)
b=w*X[:,0]+other*(X[:,1]+X[:,2])
v=s+other*(X[:,1]+X[:,2])
e=u-b
eq('S exactly recoverable without query from fold and column',np.max(abs(s-X[:,0]/a[:,None,None])),0)
eq('V attainable by foldwise nonnegative direct weights',np.max(abs(v-X[:,0]/a[:,None,None]-other*(X[:,1]+X[:,2]))),0)
wp=float(opt(.6))
bb=J(e); vv=J(u-v)
rb=J(u-wp*X[:,0]-X[:,1]-X[:,2])
eq('4-col pooled opt equals formula since B is in pooled cone',rb.mean(),(risk(wp,.6)+.2)/3)
print('B V Rplus Rfold',bb.mean(),vv.mean(),rb.mean(),.1)
cheap=[A(e,X[:,j]) for j in range(3)]
As=A(e,s)
print('three cheap slopes, S slope',*[z.mean() for z in cheap],As.mean())
print('R9 A, absorbable by reweighting, strong gap, foldwise gap',np.mean(bb-vv),np.mean(bb-rb),np.mean(rb-vv),.1-vv.mean())
gt('positive pooled gap',np.mean(rb-vv),0)
gt('foldwise cheap wins',vv.mean()-.1,0)
gt('positive S slope',As.mean(),0)
gt('all cheap slopes negative',-max(t.mean() for t in cheap),0)
eq('change after reweighting at same support',np.mean(bb-vv)-np.mean(bb-rb),np.mean(rb-vv))
# Same scene draws for all arms and seeds, collapsed exactly to sufficient counts.
counts=rng.multinomial(N,[.3,.2,.3,.2],size=draws)
mass=counts.reshape(-1,2,2).sum(-1)
p=counts[:,::2]/mass
rplus=(((risk(opt(p),p)+.2)/3)*mass).sum(1)/N
def boot(x):
    eq('two types suffice '+str(round(x.mean(),7)),np.ptp(x[:1800])+np.ptp(x[1800:]),0)
    return (counts[:,::2].sum(1)*x[0]+counts[:,1::2].sum(1)*x[-1])/N
bboot=boot(bb);vboot=boot(vv)
diff=rplus-vboot
print('pooled point and interval',np.mean(rb-vv),q(diff),'foldwise point and interval',.1-vv.mean(),q(.1-vboot))
print('A R9 interval',q(bboot-vboot))
print('S slope band',q(boot(As)))
for i,z in enumerate(cheap):print('cheap slope band',i,q(boot(z)))
gt('every resample S+ pooled win',diff.min(),0)
gt('every resample 4-column bound B respected',min(bboot-rplus)+1.e-12,0)
gt('S slope lower',q(boot(As))[0],0)
gt('three individual upper ends below 0',-max(q(boot(z))[1] for z in cheap),0)
print('Costs and slopes in mm. Example tests claim scope, not prevalence.')
print('RESULT: PASS')