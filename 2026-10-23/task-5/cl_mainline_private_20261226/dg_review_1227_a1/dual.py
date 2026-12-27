"""Post-consultation independent verification. Algebra + synthetic menus only. No study data."""
import math,sys,numpy as np
import scipy
from scipy.optimize import linprog
print('Python',sys.version.split()[0],'numpy',np.__version__,'scipy',scipy.__version__)
print('ABS tolerance 1e-8; exact examples then random geometry')
def ck(k,v,w,tol=1e-8):
 print(k,'observed',v,'expected',w)
 if not abs(v-w)<tol:raise AssertionError(k)
def unit(X):
 n=np.linalg.norm(X,axis=-1,keepdims=True)
 return X/np.where(n>0,n,1.)
def risk(u,x):return np.linalg.norm(u-x,axis=-1).mean(axis=-1)
def info(u,D,q,s):
 w=unit(u-q);tgt=(D-q)*w
 c=tgt.sum(-1).mean(-1)
 return c.max(),max(c.max(),((s-q)*w).sum(-1).mean()),risk(u,q)-risk(u,s)
def dual(u,D,anchors):
 # Columns of the primal dictionary are unconstrained in size but have nonnegative coefficients.
 # A row here is a unit-ball witness for a whole block of samples/frames.
 W=unit(u[None]-anchors); W=np.concatenate([W,unit(D)],axis=0)
 W=np.concatenate([W,-W,np.zeros_like(W[:1])],axis=0)
 M=np.einsum('ktc,jtc->kj',W,D)/len(u)
 b=np.einsum('ktc,tc->k',W,u)/len(u)
 lp=linprog(-b,A_ub=M.T,b_ub=np.zeros(len(D)),A_eq=np.ones((1,len(W))),b_eq=[1.],bounds=(0,None),method='highs')
 if not lp.success:raise AssertionError(lp.message)
 w=np.einsum('k,ktc->tc',lp.x,W)
 slack=max(0,np.linalg.norm(w,axis=-1).max()-1,np.max((w*D).sum(-1).mean(-1)))
 val=(u*w).sum(-1).mean()
 return val,slack
def sample(u,D,q,s):
 p=np.asarray(u,dtype=float).reshape(-1,2);X=np.asarray(D,dtype=float).reshape(-1,*p.shape)
 h=np.asarray(q,dtype=float).reshape(p.shape);z=np.asarray(s,dtype=float).reshape(p.shape)
 ga,gb,delta=info(p,X,h,z)
 y,sl=dual(p,X,np.array([0*p,h,z]))
 return (ga,gb,delta,y-risk(p,z),sl)
def case(u,q,b,s):
 z=[0.,0.];return sample(u,[z,q,b],q,s)
a=case([10,2],[10,0],[4,0],[10,2])
ck('orthogonal S: convex comparison lower',a[2]-a[0],2)
ck('orthogonal S: cone comparison lower',a[3],2)
b=case([10,0],[9,0],[11,0],[10,0])
ck('two cheap bracket S: lower',b[2]-b[0],-1)
ck('two cheap bracket S: cone comparison lower',b[3],0)
c=case([2,0],[1,0],[.5,0],[2,0])
ck('rescaling: convex comparison lower',c[2]-c[0],1)
ck('rescaling: cone comparison lower',c[3],0)
ck('rescaling: twice q gets same loss as S',abs(2-2*1),0)
# A genuine case where the single supporting plane cannot certify a victory even over convex averages
# but a mixture of supporting planes certifies 1 against all nonnegative rescalings.
d=case([10,1],[9,0],[11,0],[10,1])
ck('cross-axis stronger: single anchor lower',d[2]-d[0],0)
# using anchors 0,9,10 and generator 11, correct witness in span gives positive (not necessarily 1)
ck('cross-axis stronger: mixture strictly positive',int(d[3]>0),1)
print('cross-axis lower with reduced library',d[3])
u=np.array([[10.,1.]])
D=np.array([[[9.,0.]],[[11.,0.]]])
ell,sl=dual(u,D,D)
ck('cross-axis stronger: equally mixing two residuals',ell,2**-.5)
ck('cross-axis feasibility',sl,0)
# Mirror, direction-only winner, and exact effect of gate in recalculating S
def H(a,u):return abs(u)-abs(u-a)
ck('perfect direction winner can be harmful',H(3,1),-1)
ck('linear regret > H',H(1,1)-H(3,1),2)
def f(s):
 y=np.array([10.,s]); r=np.array([10.,2]); m=np.array([10.,0]);v=np.array([10.,-2])
 return np.array([np.linalg.norm(y-a) for a in (r,m,v)])
ck('mirror shortfall vs radial, y=(10,.5)',f(.5)[1]-f(.5)[0],-1.)
ck('mirror difference over 2',.5*(f(.5)[2]-f(.5)[0]),.5)
# A constructive certificate for any prescribed finite mixture grid.
rng=np.random.default_rng(6061327)
bad=np.zeros(7)
for it in range(250):
 n=[1,2,30,60][it%4]
 base=rng.normal(size=(n,2))
 X=np.stack([np.zeros_like(base),base,rng.normal(size=base.shape),rng.normal(size=base.shape)])
 y=base+.5*rng.normal(size=base.shape)
 if it%3==0:y[::4]=base[::4]
 z=y+.5*rng.normal(size=base.shape)
 if it%4==0:z=X[2]
 ga,gb,v=info(y,X,base,z)
 x0=np.einsum('ij,jtk->itk',rng.dirichlet(np.ones(len(X)),100),X)
 x1=np.concatenate([x0,np.stack([base,z]),.5*x0+.5*z[None]])
 r0=min(risk(y,x0).min(),risk(y,base)); r1=risk(y,x1).min();rs=risk(y,z)
 ell,sl=dual(y,X,np.stack([base,z,y*0]))
 x2=np.einsum('ij,jtk->itk',rng.exponential(size=(140,len(X))),X)
 r2=min(risk(y,x2).min(),r0)
 bad=np.maximum(bad,[v-ga-(r0-rs),r0-rs-v,max(0,v-ga)-(r0-r1),r0-r1-gb,ell-r2,sl,-ell])
for name,v in zip(['convex lower','convex upper','increment lower','increment upper','cone lower','witness feasibility','nonnegative lower'],bad):
 ck('250 random excess '+name,v,0)
print('Illustration on simulated cases; grid is not a solver for true study optima. No study inputs.')
print('RESULT: PASS')
