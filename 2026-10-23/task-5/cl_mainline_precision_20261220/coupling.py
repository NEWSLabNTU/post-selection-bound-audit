"""Synthetic witness, not data. LP over finite cone blocks. No observed records below aggregate level.
python -IB cl_mainline_precision_20261220/coupling.py
"""
from pathlib import Path
import sys, itertools
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import *
def scaffold(key,m,V):
    # row category 0 S abstains, 1 other active, 2 top; structural zeros outside the m rows.
    # Type encodes which of three cones describes (X,Y). Only signed gains are built.
    rng=np.random.default_rng(431)
    pattern=[]
    for col in V:
        a,t=map(int,col[8:10])
        pattern.append(rng.permutation([0]*(m-a)+[1]*(a-t)+[2]*t))
    labels=np.array(pattern).T
    signs=np.array(list(itertools.product([1,-1],repeat=3))[1:7])[rng.integers(0,6,size=m)]
    cones=rng.integers(0,3,size=(m,3))
    cones[labels==0]=2
    blocks,count=np.unique(np.column_stack([labels,signs,cones]),axis=0,return_counts=True)
    return blocks,count
def solve(key,m,V):
    blocks,count=scaffold(key,m,V)
    nb=len(count);k=nb*3*3+1
    w=np.mean(V[:,0]-V[:,1])
    A=[];b=[];U=[];v=[]
    def eq(coef,val):A.append(coef);b.append(val)
    def le(coef,val):U.append(coef);v.append(val)
    def mat(vec):
        rows=[];cols=[];vals=[]
        for i,dd in enumerate(vec):
            for j,x in dd.items():
                if x!=0:rows.append(i);cols.append(j);vals.append(x)
        return coo_matrix((vals,(rows,cols)),shape=(len(vec),k)).tocsr()
    # x,y,hX,hY,p,q,topX,topD,D_A,T_off. Contributions weighted on the full denominator.
    agg=[[{} for _ in range(10)] for _ in range(3)]
    diam=[{} for _ in range(3)]
    remaining=[{} for _ in range(3)]
    records=[]
    cones=np.array([[[1,0],[1,1]],[[0,-1],[-1,-1]],[[1,0],[0,-1]]])
    lim=[(0,None)]*k
    for t,(row,mult) in enumerate(zip(blocks,count)):
        drow={}
        for j in range(3):
            base=9*t+3*j
            cat,sgn,typ=row[j],row[3+j],row[6+j]
            xy=cones[typ][:,::sgn]
            records.append((j,cat,base,mult,xy))
            for ix,(x,y) in enumerate(xy):
                z=base+ix
                if not cat and x:lim[z]=(0,0)
                drow[z]=(x-y)
                components=[x,y,max(-x,0),max(-y,0),max(0,max(x,0)-max(y,0)),max(0,max(-y,0)-max(-x,0)),
                            x*(cat==2),(x-y)*(cat==2),(x-y)*(cat>0),abs(x-y)*(cat==0)]
                for h,u in enumerate(components):agg[j][h][z]=mult*u
            for z in (xy[:,0],xy[:,1],xy[:,0]-xy[:,1]):
                le({base:abs(z[0]),base+1:abs(z[1]),k-1:-1},0)
            if key=='AB' and cat:
                # require necessary displacement budgets at S, including group bounds
                if cat==1:
                    le({base:abs(xy[0,0]),base+1:abs(xy[1,0])},V[j,14])
                    for ix in range(2):remaining[j][base+ix]=mult*abs(xy[ix,0])
                else:
                    diam[j][base+2]=mult
                    le({base:abs(xy[0,0]),base+1:abs(xy[1,0]),base+2:-1},0)
                    lim[base+2]=(V[j,14]+.0001,None)
        eq(drow,3*w*n/m)
    for j,row in enumerate(V):
        values=[*row[:6],*row[10:14]]
        for h in range(10 if key=='AB' else 6):eq(agg[j][h],values[h]*n)
        if key=='AB':
            le(diam[j],row[16]*n)
            le(remaining[j],(row[15]-row[16])*n)
    goal=np.zeros(k);goal[-1]=1
    ans=linprog(goal,mat(U),v,mat(A),b,bounds=lim,method='highs')
    assert ans.success,ans.message
    print('blocks LP',nb,k,'abs. cap on X,Y,d',round(ans.fun,6))
    # path per unit: X,Y,active indicator,top indicator
    arc=np.zeros((nb,3,4))
    for j,cat,base,mult,xy in records:
        arc[base//9,j,:]=[*np.matmul(ans.x[base:base+2],xy),cat>0,cat==2]
    full=np.zeros((n,3,4));full[:m]=np.repeat(arc,count,axis=0)
    return full
def evaluate(key,m,V,full,desc):
    x,y,acted,top=full.transpose(2,0,1)
    d=x-y
    z=np.zeros_like(d)
    pos=lambda r:np.maximum(0,r)
    p=pos(pos(x)-pos(y));q=pos(pos(-y)-pos(-x))
    ci=pos(pos(y)-pos(x));ca=pos(pos(-x)-pos(-y))
    check(p+q,pos(d));check(ci+ca,pos(-d));check(x*(1-acted),0)
    check(full[m:],0)
    err=check(np.array([r.mean(0) for r in (x,y,pos(-x),pos(-y),p,q,ci,ca)]).T,V[:,:8])
    check(acted.sum(0),V[:,8]);check(top.sum(0),V[:,9])
    if key=='AB':
        err=max(err,check(np.array([r.mean(0) for r in (x*top,d*top,d*acted,abs(d)*(1-acted))]).T,V[:,10:14]))
        assert np.all(np.max(np.abs(x)*(acted-top),axis=0)<V[:,14]+1e-7)
        assert np.all((np.maximum(np.abs(x),V[:,14])*top).mean(0)<V[:,16]+1e-7)
        assert np.all((np.abs(x)*(acted-top)).mean(0)<V[:,15]-V[:,16]+1e-7)
    g=d.mean(axis=1);L=np.abs(d).mean();l=np.abs(g).mean()
    se=g.std()/math.sqrt(n);sd=d.std(0)/math.sqrt(n)
    c=np.cov(d.T,ddof=0)/n
    check(c.sum()/9,se**2)
    check((L**2*((l/L)**2*(1+np.var(abs(g))/l**2)-(g.mean()/L)**2))/n,se**2)
    f(desc,'max abs error',err,'same seed se',*sd,'joint signed W,L_g,L_marg',g.mean(),l,L,'joint SE*',se,'|W|/SE*',abs(g.mean())/se,'sum covariance approx',np.triu(c,1).sum())
    print('EMPIRICAL CORR',*[round(v,5) for v in np.corrcoef(d.T)[np.triu_indices(3,1)]])
    return se
def run(key,m,V,interval):
    print(key,m)
    full=solve(key,m,V)
    other=full.copy()
    for j in range(3):
        r=full[:m,j]
        other[:m,j]=r[np.argsort(r[:,0]-r[:,1],kind='stable')]
    s0=evaluate(key,m,V,full,'LOW'); s1=evaluate(key,m,V,other,'SORTED')
    w=np.mean(V[:,0]-V[:,1])
    check(s0,abs(w)*math.sqrt((n/m-1)/n))
    # Same multiset on each column, and all structural zeros are aligned across instances.
    for j in range(3):
        assert sorted(map(tuple,full[:,j]))==sorted(map(tuple,other[:,j]))
    assert s1>abs(w)/math.sqrt(3*n) and s1>s0
    print('PERMUTATIONS ONLY, seeds preserve every marginal row, verified.')
if __name__=='__main__':
    print('Synthetic constructed first moments. Not empirical estimates. Script',sh(Path(__file__).read_bytes()),'moments',sh((Path(__file__).parent/'moments.py').read_bytes()))
    print('Python',platform.python_version(),'numpy',np.__version__,'scipy',scipy.__version__)
    for args in read():run(*args)
