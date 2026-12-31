"""Candidate numerical fit of deployed nonnegative combinations, not a bound for the ledger."""
from itertools import combinations
import numpy as np
from scipy.optimize import minimize
from student28c import error,INHERIT

def predict(x,weights,group):
    return np.einsum('ntdk,nk->ntd',x,weights[group])

def nearest_rep(X,at,origin):
    """For aliased columns, project onto the nonnegative fiber at the same fitted field.
    Small dimension permits enumerating boundary faces. Collinear loss plateaux with
    different fitted fields are handled separately by the loss-constrained projection.
    """
    matrix=X.reshape(-1,len(at))
    if np.linalg.matrix_rank(matrix)==len(at):return at
    y=matrix@at
    best=at
    cols=range(len(at))
    for n in range(1,len(at)+1):
        for use in combinations(cols,n):
            j=list(use)
            C=matrix[:,j]
            if np.linalg.matrix_rank(C)==0:continue
            p=np.zeros_like(at)
            p[j]=origin[j]+np.linalg.lstsq(C,y-C@origin[j],rcond=None)[0]
            if (p>=0).all() and np.array_equal(matrix@p,y) and np.linalg.norm(p-origin)<np.linalg.norm(best-origin):
                best=p
    return best

def solve(y,X,start):
    if not len(y) or not X.any():return start.copy()
    # Keep the original unscaled weight coordinates for the distance criterion.
    def fun(z):
        d=np.einsum('ntdk,k->ntd',X,z)-y
        lengths=np.hypot(d[:,:,0],d[:,:,1])
        normal=np.divide(d,lengths[:,:,None],out=np.zeros_like(d),where=lengths[:,:,None]>0)
        return lengths.mean(),np.einsum('ntdk,ntd->k',X,normal)/lengths.size
    bounds=[(0.,None)]*len(start)
    opt=dict(maxiter=1000,ftol=1.e-12)
    m=minimize(fun,start,method='SLSQP',jac=True,bounds=bounds,options=opt)
    if not m.success or not np.isfinite(m.x).all():raise ArithmeticError('primary-weight-fit')
    z=m.x
    loss=fun(z)[0]
    if loss>=fun(start)[0]:return start.copy()
    # If nonzero residuals span all directions transverse to the columns,
    # the Hessian is positive definite, hence the optimizer is unique.
    delta=np.einsum('ntdk,k->ntd',X,z)-y
    perp=X[:,:,0]*delta[:,:,1,None]-X[:,:,1]*delta[:,:,0,None]
    if np.linalg.matrix_rank(perp.reshape(-1,len(z)))==len(z):return z
    z=nearest_rep(X,z,start)
    if np.linalg.matrix_rank(X.reshape(-1,len(z)))>np.linalg.matrix_rank(perp.reshape(-1,len(z))):
        def distance(v):return ((v-start)**2).sum(),2*(v-start)
        inside=dict(type='ineq',fun=lambda v:loss-fun(v)[0],jac=lambda v:-fun(v)[1])
        d=minimize(distance,z,method='SLSQP',jac=True,constraints=[inside],bounds=bounds,options=opt)
        if not d.success:raise ArithmeticError('secondary-weight-fit')
        if fun(d.x)[0]<=loss and distance(d.x)[0]<distance(z)[0]:z=d.x
    return z

def fit(u,cg,n6,s,donor,q,speed,train):
    """Inputs live only. No held-out rows in fit or in the inheritance decision."""
    g=(speed>=3).astype(np.int64)
    ux=cg.copy();ux[:,:,1]=0.
    uy=cg.copy();uy[:,:,0]=0.
    common=(ux,uy,n6)
    output={}; weights={}
    for name,extra,parent in [('B',(),None),('V',(s,),'B'),('W',(donor,),'B'),
                             ('J',(q,),'B'),('joint',(q,s),'J')]:
        X=np.stack(common+extra,axis=-1)
        start=np.zeros((2,X.shape[-1]))
        if parent:start[:,:-1]=weights[parent]
        z=start.copy()
        for j in (0,1):
            m=train & (g==j)
            z[j]=solve(u[m],X[m],start[j])
        if not (np.isfinite(z).all() and (z>=0).all()):raise ArithmeticError('coefficients')
        trial=predict(X,z,g)
        if parent and (error(u[train],output[parent][train])-error(u[train],trial[train])).mean()<=INHERIT:
            z=start
            trial=output[parent].copy()
        weights[name]=z
        output[name]=trial
    output['direct']=predict(np.stack(common,axis=-1),weights['V'][:,:3],g)
    output['alpha']=weights['V'][g,3]
    output['F']=output['direct']+output['alpha'][:,None,None]*q
    return weights,output
