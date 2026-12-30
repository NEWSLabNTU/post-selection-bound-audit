"""Fixed-prior reflection in the two coordinates of each ADE frame. Synthetic, no model calls.
Python -B, same local shell as pairing.py. The reflection is a geometric comparison only.
"""
import sys,numpy as np
print(sys.version, np.__version__)
def check(desc,seen,exp,eps=2e-12):
    err=np.max(abs(np.asarray(seen)-np.asarray(exp)))
    print(desc, 'seen max difference',err, 'expected <=',eps)
    assert err<=eps
def dot(a,b):return np.sum(a*b,axis=-1)
def N(x):return np.linalg.norm(x,axis=-1)
def div(a,b):
    return np.divide(a,b,out=np.zeros_like(a,dtype=float),where=b!=0)
def hat(x):return div(x,N(x)[...,None])
def proj(p,x):return hat(p)*dot(hat(p),x)[...,None]
def perp(p,x):return np.where((N(p)>0)[...,None],x-proj(p,x),0.)
def refl(p,x):return x-2*perp(p,x)
def score(p,x):return N(p)-N(p-x)
def d(p,x,u):
    left=N(u-refl(p,x));right=N(u-x)
    diff=left-right
    g=dot(hat(u),x-refl(p,x))
    check('exact finite mirror difference',diff,div(4*dot(perp(p,u),perp(p,x)),left+right))
    check('tangent projection difference',g,2*dot(perp(p,hat(u)),perp(p,x)))
    return diff,g
# a two-window population. s,t can each be the unique pre-gate action in their corresponding menu.
p=np.array([[4.,0.],[5.,0.]])
signed=np.where(p[:,0]>4.5,1.,-1.)
s=np.column_stack((np.full(2,4.),3*signed));t=refl(p,s)
u=s.copy()
g_s=dot(hat(u),s);g_t=dot(hat(u),t)
print('prior-only deterministic branch', 'x prior',p[:,0], 'scores',score(p,s),score(p,t))
check('same score',score(p,s),score(p,t))
check('both gates open, threshold 0',(score(p,s)>0).astype(int)+(score(p,t)>0).astype(int),[2,2])
check('equal movement',N(s),[5,5]);check('same movement',N(t),N(s))
a,b=d(p,s,u)
print('mirror difference in mm',a,'projection difference in mm',b,'unit gap',b/N(s))
check('mirrored actual gap',a,6.)
check('unit projection difference',b/N(s),.72)
check('all signs from prior only',u[:,1],3*np.where(p[:,0]>4.5,1.,-1.))
check('actual difference minus linear difference',a-(g_s-g_t),2.4)
check('reverse target while holding scores',N(t-t)-N(t-s),-6.)
# Same gates equal lengths, initial slope positive and matched full difference negative
u=np.array([[.1,0.],[10.,0.]])
s=np.array([[1.,0.],[0.,1.]])
t=np.array([[-1.,0.],[1.,0.]])
lift=dot(hat(u),s-t).mean()
delta=(N(u-t)-N(u-s)).mean()
print('matched slope vs full equal-length difference',lift,delta)
check('slope',lift,.5)
check('finite',delta,(.2+9-np.sqrt(101))/2)
# 60 independent artificial batches, 3 fits, 30 frames, 7 distinct legal displacements per source
r=np.random.default_rng(131402)
shape=(60,3,30,2)
p=r.normal(size=shape)*4;p[::5,:,:,1]=0;p[::5,:,1,:]=0
u=r.normal(size=shape)*5;u[::7,:,2]=0
def table():
    candidates=r.normal(size=(60,3,7,30,2))*2
    candidates[::4,:,1]=candidates[::4,:,0] # exact ties
    candidates[::6,:,:,0,:]=0 # exact zero frame movement
    v=p[:,:,None]
    m=refl(v,candidates)
    score0=score(v,candidates).mean(-1);score1=score(v,m).mean(-1)
    check('motion lengths',N(m),N(candidates))
    check('zero prior convention',np.where((N(v)==0)[...,None],m-candidates,0),0)
    check('pre-gate menu scores',score0,score1)
    j=np.argmax(score0,-1);k=np.argmax(score1,-1)
    check('first winners',j,k,0)
    gate=np.max(score0,-1)>-.5
    check('threshold decisions',gate.astype(int),(np.max(score1,-1)>-.5).astype(int),0)
    print('synthetic gates on',int(gate.sum()),'of',gate.size)
    ind=np.arange(len(j))[:,None]
    a=candidates[ind,np.arange(3),j]
    b=m[ind,np.arange(3),k]
    check('reflection at fixed winners',refl(p,a),b)
    d(p,a,u)
    return a
s=table();t=table();q=np.minimum(N(s),N(t))
U=hat(u);vs=hat(s);vt=hat(t);whole=q*dot(U,vs-vt)
ref=q*dot(U,refl(p,vs)-refl(p,vt))
lateral=q*dot(perp(p,U),perp(p,vs-vt))
axial=q*dot(proj(p,U),proj(p,vs-vt))
at_zero=np.where(N(p)==0,whole,0.)
check('same-prior identity',whole,lateral+axial+at_zero)
check('antisymmetric term',lateral,.5*(whole-ref))
check('zero-prior + axial',axial+at_zero,.5*(whole+ref))
ds=N(u-q[...,None]*vs);dt=N(u-q[...,None]*vt)
check('paired exact length-matched difference',dt-ds,div(2*N(u)*whole,ds+dt))
print('RESULT: PASS')