"""Second synthetic witness, even under all pairwise nonnegative covariances.
No actual trajectories, no new factual claims about sampling. Pseudorandom permutations are of synthetic blocks only.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from coupling import *
def column(row,m):
    x,y,hs,hn,p,q,ci,ca,acted,top,xg,dg,da,toff,cut,M,Mg=row
    w=x-y;l=p+q+ci+ca
    A=int(acted);G=int(top)
    groups=[(G,dg,(l-toff)*G/A,2),(A-G,da-dg,(l-toff)*(A-G)/A,1),(m-A,w-da,toff,0)]
    # Each group's d has almost constant magnitude. Its sign frequency is rounded to a feasible integer.
    # Split the positive / negative d rows into same-positive, same-negative and mixed X,Y directions.
    # Relative masses of positive versus negative changes are fixed before choosing magnitudes of X,Y.
    fracs=[p/(p+q-(toff+w-da)/2),1-ca/(ci+ca-(toff-w+da)/2)]
    points=[]
    for count,net,mass,flag in groups:
        fpos=(net+mass)/(2*mass)
        assert 0<fpos<1
        pos=round(count*fpos)
        for j,num in enumerate((pos,count-pos)):
            level=n*(mass+net*(1-2*j))/(2*num)
            if flag:
                a=round(num*fracs[j]*.875);b=round(num*(1-fracs[j])*.875)
                ns=(a,b,num-a-b)
            else:ns=(0,0,num)
            for typ,ni in enumerate(ns):
                if ni:points.append((flag,level*(1-2*j),ni,typ))
    # Use one free variable for X on each block. Y = X - d. Identities are linear on each cone.
    jmax=len(points)
    obj=np.zeros(jmax+1);obj[-1]=1
    bounds=[];H=np.zeros((6,jmax+1));target=n*np.array([x,hs,hn,p,q,xg])
    topabs=np.zeros(jmax+1);restabs=np.zeros(jmax+1)
    Aineq=[];bineq=[]
    for j,(cat,d,mult,face) in enumerate(points):
        if cat==0:lo,hi=0.,0.
        elif face==0:lo,hi=max(d,0),1e3
        elif face==1:lo,hi=-1e3,min(d,0)
        else:lo,hi=min(d,0),max(d,0)
        if cat==1:
            lo=max(lo,-cut);hi=min(hi,cut)
        assert lo<=hi
        def formula(x):
            y=x-d;plus=lambda x:max(0,x)
            return np.array([x,plus(-x),plus(-y),plus(plus(x)-plus(y)),plus(plus(-y)-plus(-x)),x*(cat==2)])
        v=formula(lo)
        s=(formula(hi)-v)/(hi-lo) if hi>lo else np.zeros_like(v)
        H[:,j]=s*mult;target-=(v-s*lo)*mult
        bounds.append((lo,hi))
        sign=1 if lo>=0 else -1
        (topabs if cat==2 else restabs)[j]=sign*mult
        for a in (0.,d):
            for k in (-1.,1.):
                e=np.zeros(jmax+1); e[j]=k;e[-1]=-1;Aineq.append(e);bineq.append(k*a)
    # Additional slack variables for the minimum placement length inside the top group.
    ids=[j for j,(z,*_) in enumerate(points) if z==2]
    r=len(ids)
    obj=np.pad(obj,(0,r));H=np.pad(H,((0,0),(0,r)))
    Aineq=list(np.pad(Aineq,((0,0),(0,r))))
    for ii,j in enumerate(ids):
        e=np.zeros(len(obj));e[j]=np.sign(topabs[j]);e[jmax+1+ii]=-1;Aineq.append(e);bineq.append(0.)
    e=np.zeros(len(obj));e[jmax+1:]=[points[i][2] for i in ids];Aineq.append(e);bineq.append(n*Mg)
    Aineq.append(np.pad(restabs,(0,r)));bineq.append(n*(M-Mg))
    sol=linprog(obj,np.array(Aineq),bineq,H,target,bounds=bounds+[(0,None)]+[(cut+.01,None)]*r,method='highs')
    assert sol.success,(fracs,sol.message)
    arr=[]
    for j,(cat,d,mult,face) in enumerate(points):arr.extend([[sol.x[j],sol.x[j]-d,cat>0,cat==2]]*mult)
    return np.array(arr)
def stats(A):
    d=A[:,:,0]-A[:,:,1];g=d.mean(axis=1)
    return np.corrcoef(d.T)[np.triu_indices(3,1)],g.std()/math.sqrt(n)
def main():
    key,m,V,interval=read()[0]
    mat=np.zeros((n,3,4))
    for j,row in enumerate(V):mat[:m,j]=column(row,m)
    x=mat.copy()
    # Deliberate search on synthetic matrices only. Criterion is feasibility of a counterexample, no inference.
    rng=np.random.default_rng(1320)
    for rep in range(1000):
        for j in range(3):x[:m,j]=mat[rng.permutation(m),j]
        corr,sd=stats(x)
        if min(corr)>=0 and max(corr)<.06:break
    else:raise AssertionError('no realization')
    print('First synthetic permutation with all correlations in [0,.06):',rep+1)
    y=x.copy()
    for j in range(3):
        z=x[:m,j];y[:m,j]=z[np.argsort(z[:,0]-z[:,1],kind='stable')]
        assert sorted(map(tuple,x[:,j]))==sorted(map(tuple,y[:,j]))
    for label,full in [('WEAK',x),('STRONG',y)]:
        evaluate(key,m,V,full,label)
        assert stats(full)[0].min()>=0
    # Purely illustrative shared resampling. Synthetic row order of empty scenes is an arbitrary convention.
    # Same virtual PCG64 seed and prefix/suffix sequence in both worlds. No model initialization or intervention.
    g=np.stack([(a[:,:,0]-a[:,:,1]).mean(1) for a in (x,y)])
    gen=np.random.Generator(np.random.PCG64(20261115))
    sims=[]
    for k in range(100):
        M=gen.integers(0,n,size=(200,n))
        sims.append(np.array([r[M].mean(1) for r in g]))
    v=np.concatenate(sims,axis=1)
    assert v.shape==(2,20000)
    for j in range(2):
        ci=np.quantile(v[j],[.025,.975],method='linear')
        f('illustrative synthetic shared-index percentile interval',j,*ci,'SD of 20k means',v[j].std())
        assert (ci[0]>0)==(j==0)
    print('Pairwise correlations all nonnegative, same one-column synthetic values. Computed without any measured individual row.')
if __name__=='__main__':
    print('Script',sh(Path(__file__).read_bytes()),'numpy',np.__version__,'scipy',scipy.__version__)
    main()
