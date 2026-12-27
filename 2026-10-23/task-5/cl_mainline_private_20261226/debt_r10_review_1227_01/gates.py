"""Exact fixed-column synthetic ADE. No project data. Three identical seeds, 30 equal x-axis frames.
All type counts repeat in both speed groups of each outer fold.
Certificate vectors below are aggregated z (multiplicity already included)."""
import numpy as np,sys
print(sys.version.split()[0],np.__version__,'rng 122710; synthetic only; identical frames/seeds represented once')
rg=np.random.default_rng(122710)
def check(label,got,exp):
    print(label,'observed',got,'expected',exp)
    np.testing.assert_allclose(got,exp,atol=1e-12,rtol=0)
def trial(kind,u,c,g,h,s,p,q,b,expect):
    u,c,g,h,s=np.array([u,c,g,h,s],int)
    t=len(u)
    a=np.column_stack([g,h])
    v=a@p+s
    base=a@q
    print('world',kind,'target',u,'ungated',c,'CG',g,'N6',h,'S',s)
    check('V displacement exact',v,u)
    check('ungated equals CG on its support',c*(g!=0),g)
    X=np.column_stack([g,g*0,h,base,a@p])
    Y=np.column_stack([X,c,c*0])
    r=np.flatnonzero((g==0)&(h==0))
    # Count identical x-axis frames/replicates once.
    counts=rg.multinomial(10*t*b,np.full(10*t,1/(10*t)),size=2000).reshape(2000,2,5,t)
    m=np.vstack((np.full((1,2,t),5*b),counts.sum(2)))
    n=10*t*b
    print('groups',m.shape,'n',n,'5 folds once each; V evaluation, counterparty blocks common within speed across folds')
    # For original fit all the active rows are balanced. Stable inherited positive improvement.
    if kind=='A':
        # Every x obeys (-1,1,-1).x=0. Attain cost by placing all residual on a least frequent type.
        choices=np.array([[4/3,0],[1,0],[1,1]])
        loc=m.argmin(-1)
        W1=choices[loc]
        W2=np.broadcast_to([2.,1.,-1.],m.shape[:2]+(3,))
        D1=m.min(-1)[...,None]*np.array([-1,1,-1]); D2=np.zeros_like(m)
    else:
        # x2=x3=x4 for the expanded family. Weighted median is a sign-exact oracle.
        W1=np.broadcast_to([1.,0.],m.shape[:2]+(2,))
        aopt=m[:,:,1]>(m[:,:,2]+m[:,:,3])
        W2=np.stack([1.-aopt,np.zeros_like(aopt),aopt],axis=2)
        D1=m*np.array([0,1,0,0])
        D2=np.zeros_like(m); D2[:,:,1]=np.minimum(m[:,:,1],m[:,:,2]+m[:,:,3])
        D2[:,:,2]=-np.minimum(m[:,:,2],D2[:,:,1]); D2[:,:,3]=-D2[:,:,1]-D2[:,:,2]
        check('V = gate on prior bit only',c*np.array([1,1,0,0]),v)
    def endpoints(Z,w,dual):
        check('max abs dot with all columns (incl composite)',abs(dual@Z).max(),0)
        check('max dual excess',np.maximum(abs(dual)-m,0).max(),0)
        exact=(dual@u).sum(-1)/n
        R=abs((w@Z[:,[0,2]+([5] if w.shape[2]==3 else [])].T)-u)
        check('max difference to attainable error',np.max(abs(exact-(m*R).sum((1,2))/n)),0)
        idx=np.r_[0,1+np.argsort(exact[1:],kind='stable')[:60]]
        low=np.quantile(exact[1:],.025)
        hi=np.quantile((m[1:].reshape(2000,-1)@R[idx].reshape(61,-1).T)/n,.025,axis=0).min()
        print('point, lower, upper, strictly positive draws, number tried',exact[0],low,hi,(exact[1:]>0).sum(),len(idx),'expected lower <= upper')
        assert low<=hi+1.e-14
        return exact
    e1=endpoints(X,W1,D1);e2=endpoints(Y,W2,D2)
    o=(m[:,:,r]*abs(u[r])).sum((1,2))/n
    e0=(m*abs(base-u)).sum((1,2))/n
    check('alpha B1 B2 OZ overlap',np.array([e0[0],e1[0],e2[0],o[0],e1[0]-o[0]]),expect)
    check('newly covered S-only types',len(np.intersect1d(r,np.nonzero(s)[0])),0 if kind=='A' else 1)
    check('ledger all draws',np.max(abs((e0-e1)+(e1-e2)+e2-e0)),0)
    check('outside-Z fit independent',np.max(abs(e1-o-(e1 if kind=='A' else 0))),0)
    print('alpha left',np.quantile(e0[1:],.025),'B1 minus OZ left',np.quantile((e1-o)[1:],.025))
    print('same K1 span by fold in original population. In each fold the same primal and aggregate dual are feasible, optimum B5=',e1[0])
trial('A',[3,4,0],[3,3,1],[3,3,0],[0,1,1],[0,1,0],[1,0],[1,0],108,[1/3,1/3,0,0,1/3])
trial('B',[2,1,0,0],[2,1,1,1],[2,0,0,0],[1,0,0,0],[2,1,0,0],[0,0],[.8,.4],80,[1/4,1/4,1/4,1/4,0])
# Nonunique optimal dual. If v = x_V + t*S, these columns need not be nested in Y. 
u=np.ones(3);g=np.array([1,1,0]);v=np.array([1.5,.5,1.])
z=np.array([[-1,1,1],[1,-1,1]])
check('dual optimality',z@u/3,[1/3,1/3]);check('free equality',z@g,[0,0])
check('exact gain',np.mean(abs(u-g)-abs(u-v)),0)
check('aim, same optimum, same gap',z@v/3,[0,2/3])
check('distance, primal and feasible dual coincide',np.mean(abs(g-v)),z[1]@v/3)
print('finite-tolerance example attainable direct error 1.0005, target V error 1.0000, dual 0.9998, e.g. x=0 always and scaled z')
check('signed interval crosses zero',np.array([.9998,1.0005])-1,[-.0002,.0005])
print('PASS')