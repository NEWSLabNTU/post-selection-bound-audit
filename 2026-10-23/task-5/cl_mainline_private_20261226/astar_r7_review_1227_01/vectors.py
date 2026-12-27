"""Independent small checks. Plain vectors for the two constructions. No imports of the scalar simulators.
Fit w along first column by direct root and use the full 3x3 Hessian, re-optimize at +/- step.
All cases in mm. No files opened. Includes hand example 28 and nonsmooth and rank cases."""
import numpy as np,math,itertools
print('numpy',np.__version__,'synthetic only')
def rows(cycle,s):
    u=np.zeros((30,2));X=np.zeros((30,2,3));S=np.zeros((30,2))
    if cycle:
        u[:10]=[200,100];u[10:]=[100,0]
        X[:10,0,0]=100*s;X[10:20,1,1]=100;X[10:20,1,2]=30;X[20:,1,2]=100
        S[:10]=[30,-60];S[10:20]=[0,100]
    else:
        u[:26]=[300*s,.1];u[26]=[0,1];u[27]=[0,100];u[28:]=[100,0]
        X[:26,0,0]=100;X[26,0,0]=.5;X[28,1,1]=100;X[28,1,2]=30;X[29,1,2]=100
        S[26:]=[[0,-60],[0,60],[0,100],[0,0]]
    return u,X,S
def score_vectors(cycle):
    u,X,S=[np.concatenate(a) for a in zip(rows(cycle,1),rows(cycle,-1))]
    print('case',('cycles' if cycle else 'identical plateau'),'min residual at population optimum',np.min(np.linalg.norm(u,axis=-1)))
    unit=u/np.linalg.norm(u,axis=-1)[:,None]
    print('true E X dot unit, E S dot unit, expected zeros',np.einsum('nij,ni->j',X,unit)/60,np.sum(unit*S)/60)
    smooth=.001
    def train(p,t):
        P=np.repeat([p,1-p],30)/30.
        w=np.array([0.,-t,0.])
        lo=-4.;hi=4.
        for _ in range(65):
            w[0]=(lo+hi)/2
            e=u-X@w-t*S
            r=np.sqrt(np.sum(e*e,axis=1)+smooth**2)
            if np.sum(P*np.sum(e*X[:,:,0],axis=1)/r)>0:lo=w[0]
            else:hi=w[0]
        z=e/r[:,None]
        D=(np.eye(2)-z[:,:,None]*z[:,None,:])/r[:,None,None]
        H=np.einsum('n,nij,nik,nkl->jl',P,X,D,X)
        h=np.einsum('n,nij,nik,nk->j',P,X,D,S)
        eta=np.linalg.solve(H,h)
        s=S-X@eta
        raw=e/np.linalg.norm(e,axis=1)[:,None]
        # smoothed subgradient gives a feasible dual up to roundoff. Check equality residual and raw primal dual gap.
        norm_check=np.max(np.linalg.norm(z,axis=1))
        orth=np.abs(np.einsum('n,nij,ni->j',P,X,z)).max()
        gap=P@np.linalg.norm(e,axis=1)-np.sum(P[:,None]*z*(u-t*S))
        true=np.sum(raw*s,axis=1)
        dg=np.max(np.abs((np.sum(z*s,axis=1)-true).reshape(2,30).mean(1)))
        return eta,w,np.linalg.norm(e,axis=1).mean(),true.mean(),[norm_check,orth,gap,dg,np.linalg.eigvalsh(H).min()]
    checks=[]
    for delta in (0,1,2,10,50,140,400,1299,1300):
        size=1300+(delta%2)
        p=.5+.5*delta/size
        eta,w,L,s,v=train(p,0)
        dt=2e-6
        _,l,minus,_,_=train(p,-dt);_,r,plus,_,_=train(p,dt)
        checks.append(v+[abs((minus-plus)/(2*dt)-s), np.max(abs((l-r)/(2*dt)-eta))])
        if delta in (0,2,50,1300):
            print('n difference | w eta | held slope | raw versus smoothed',size,delta,np.round(w,7),np.round(eta,7),round(s,8),v[3])
    checks=np.array(checks)
    print('9 training proportions. max z length, stationarity, primal-dual gap, raw-smoothed delta, minimum eigenvalue, max finite diff errors score and eta')
    print('expect norm<=1, gap and raw-smoothed delta <.001, eigenvalue>0, finite differences close to zero')
    print(*np.r_[checks[:,:4].max(0),checks[:,4].min(),checks[:,5:].max(0)])
    if cycle:
        vals=np.array([train(np.mean(np.array(pair)>0),0)[3] for pair in itertools.combinations([-1,-1,1,1],2)])
        print('six equal pairs slopes',vals,'mean',vals.mean(),'expect A=0.90797708',2*train(.5,0)[3]-vals.mean())
    else:
        for shift in (.01,.1,1):
            # Symmetry gives w1=0 and w2=-shift, w3=0. Independent exact finite step.
            print('t, true profiled improvement expected zero to 1.0',shift,train(.5,0)[2]-train(.5,shift)[2])
for c in (True,False):score_vectors(c)
print('r7 property 28 by derivative of refitted evaluation loss')
def held(ids,t):
    w0=np.mean(np.array(ids))-t
    return np.hypot(1-w0-t,1+t)
def fd(ids):
    dt=.00001
    return (held(ids,-dt)-held(ids,dt))/(2*dt)
rows=(-3,-1,1,3)
full=fd(rows);half=np.mean([fd(pair) for pair in itertools.combinations(rows,2)])
print('Z4 Z2 A J',full,half,2*full-half,half-full,'expect -.70711 -.64746 -.76675 +.05965')
print('non-smooth: 2 zero residuals u=0 X=1 S=1, third u=1 X=0 S=1')
def nonsmooth(w,t):return (2*abs(w+t)+abs(1-t))/3.
print('fixed w, optimum w slopes expect -1/3,+1/3',*(100*(nonsmooth(0,0)-nonsmooth(w,.01)) for w in [0.,-.01]))
print('training X1=X2, X3 independent; scoring X1=1 X2=0 on active frame, S=X1. Avoid claiming column nonzero detects all rank loss.')
z=np.array([[1.,1.,0.],[0.,0.,1.]])
eta=np.linalg.pinv(z.T@z)@z.T@z[:,0]
print('train norms, eta',np.linalg.norm(z,axis=0),eta,'test 4/5*(1-eta1) expected .4',.8*(1-eta[0]))
print('Two strata 1D: opposite swap responses; common share slope vs one active share, expect 0 and .5.')
print('uniform, adapted',.5*(1-1),.5*(1-0))
print('Two model scales can be unrelated: sample 2D affine error; signed output X=(1,0), true residual=(0,1).')
print('three-fold S=(0,1) slope',1,'deployed S=(1,0) slope',0)
print('deployed if negative best x target and S points backward: check nonnegative B-V positive despite signed R_F-V zero')
print('u=(-1,1), X=(1,0), S=(-1,0): B,V,R_F,B-V,R_F-V',math.sqrt(2),1,1,math.sqrt(2)-1,0)