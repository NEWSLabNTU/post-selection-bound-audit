"""Only synthetic, stationary axial books. All post-adapter lengths are in mm."""
import numpy as np
import math, json, hashlib
from functools import lru_cache
from exact16 import fit
from fractions import Fraction as Q

NAMES=('AutoBot','Wayformer','DenseTNT','NDPNet')
WORLDS=('blank','direct','move','both')
ARMS=('CG','N6','C','S','donor','direct_a','direct_b','direct_c')
RNG=28122026
def gate(score,t): return np.isfinite(score)&(score>t)
def bins(q,e): return (q*2>e).astype(int)+(q>e).astype(int)+(q>2*e).astype(int)
def axis_rule(rg,rs,cg,s,used,prior,off):
    # rows of the original point block only; grid stored in exact tenths
    same=np.all(rg==rs)
    ratio=all(int(x)*int(cg[0])==int(y)*int(s[0]) for x,y in zip(s,cg))
    zero=off or np.all(prior[~used]==0)
    return tuple(map(bool,(same,ratio,zero)))

def raw(cell,seed,world):
    assert cell in NAMES and world in WORLDS and seed in range(3)
    rows=[]
    a=(8+seed)/8
    for f in range(5):
        for j,(v,k) in enumerate([(v,k) for v in (1,5,8) for k in (0,1,-1)]+[(0,2)]):
            i=f*10+j
            native=8*a
            cal=native+a
            d=a*(k if k in (-1,1) else 1)
            actions=[('delete',0,native)]+[('replace',t,native-a*(5+t)) for t in range(1,8)]
            actions+= [('replace',8,native+d)]
            if v==8:
                actions[7],actions[8]=('replace',7,actions[8][2]),('replace',8,actions[7][2])
            donor=i
            if k==2: actions=actions[:1];donor=-1
            elif k==1 and v==5: donor=i+1
            elif k==-1 and v==5: donor=-1
            elif k==0: donor=((f+1)%5)*10+j
            u=(4*a if k==0 and world in ('direct','both') else
               k*a if abs(k)==1 and world in ('move','both') else 0.)
            # Original key, fold, stratum, type feature, P, C, y, actions,
            # donor key, independent representative identifiers, N6 residual.
            row=(i,f,v,int(k==0),native,cal,cal+u,tuple(actions),donor,
                 tuple(range(1,8)) if k!=2 else (),-a if v==8 and abs(k)==1 else 0.)
            rows.append(row)
    return tuple(rows)

def adapt(cell,rows):
    # Four independent wire layouts. This is not a reader for legacy data.
    if cell=='AutoBot': wire={r[0]:r[1:] for r in rows}; seq=[(k,)+wire[k] for k in sorted(wire)]
    elif cell=='Wayformer': wire=tuple(zip(*rows));seq=list(zip(*wire))
    elif cell=='DenseTNT': wire=rows[::-1];seq=sorted(wire,key=lambda r:r[0])
    elif cell=='NDPNet': wire=tuple(rows[i::5] for i in range(5));seq=sorted(sum(wire,()),key=lambda r:r[0])
    else: raise ValueError('not a synthetic cell')
    assert tuple(seq)==rows
    u=[];d=[];ids=[];reps=[]
    for i,r in enumerate(seq):
        assert i==r[0]
        menu=[(t,x-r[4]) for tag,t,x in r[7] if tag=='replace']
        if not menu:continue
        u.append(-(r[5]-r[6]));ids.append(i);d.append([b for _,b in menu])
        reps.append(r[9])
    idx={j:i for i,j in enumerate(ids)}
    col=lambda j:np.array([seq[i][j] for i in ids])
    links=col(8)
    assert all(t==-1 or t in idx for t in links)
    return dict(i=np.array(ids),f=col(1),v=col(2),x=col(3),u=np.array(u),d=np.array(d),
                rep=np.array(reps),donor=np.array([idx[t] if t!=-1 else -1 for t in links]),n=-col(10),nh=(col(2)==8)&(col(3)==0))

def choice(p,d,t):
    scores=np.abs(p[:,None])-np.abs(p[:,None]-d)
    j=scores.argmax(1)
    top=scores[np.arange(len(p)),j]
    return j,d[np.arange(len(p)),j],top,gate(top,t)

def fields(b,a):
    x,u,f=b['x'],b['u'],b['f']
    # F0 has a category contrast for direct correction; train on non-a/f only.
    pred=np.zeros(len(x));pred2=pred.copy()
    for j in range(5):
        active=(f!=a)&(f!=j)
        beta=(x[active]@(-u[active]))
        z=x[active]@x[active]
        pred[f==j]=-x[f==j]*(beta/z)
        pred2[f==j]=-x[f==j]*(beta/(z+1))
    return pred,pred2

def teacher(b,a):
    u,f,d,n=b['u'],b['f'],b['d'],b['n']
    pp,alt=fields(b,a)
    train=f!=a
    I=b['donor']>=0
    dd=np.zeros_like(d);dd[I]=d[b['donor'][I]]
    # All synthetic arms retain full candidate utilities until independent selection.
    grid={}; picks={}; pool={}
    for arm in ARMS:
        opts=[]
        for reg,p in enumerate((pp,alt)):
            for scale in (10,5):
                for th in ((-1.5,0.) if arm in ('S','donor') else (2.,) if arm=='CG' else (None,)):
                    g=p*(scale/10)
                    if arm in ('S','donor'):
                        _,w,_,m=choice(g,d if arm=='S' else dd,th)
                        z=w*m*(I if arm=='donor' else True)
                    elif arm=='CG': z=g*gate(np.abs(g),th)
                    elif arm=='N6': z=n
                    elif arm=='C': z=g
                    else: z=g*dict(direct_a=.25,direct_b=.75,direct_c=1.5)[arm]
                    val=float(np.mean((np.abs(u)-np.abs(u-z))[train]))
                    opts.append([reg,scale,th,val])
        grid[arm]=opts
        k=0
        for j,r in enumerate(opts):
            if r[-1]>opts[k][-1]+1e-6:k=j
        picks[arm]=[k,*opts[k]]
        pool[arm]=(pp,alt)[opts[k][0]]*(opts[k][1]/10)
    def action(name,menu):
        return choice(pool[name],menu,picks[name][3])
    j,dstar,s,m=action('S',d)
    _,td,_,tm=action('S',dd)
    _,ds,_,dm=action('donor',dd)
    _,reverse,_,rev=action('donor',d)
    pg=pool['CG']; h=gate(np.abs(pg),picks['CG'][3])
    return dict(pg=pg,ps=pool['S'],c=pool['C'],h=h,m=m,j=j,dstar=dstar,s=s,S=dstar*m,
                G=pg*h,N=n,nh=b['nh'],T=td*tm*I,D=ds*dm*I,R=reverse*rev,td=td,ds=ds,
                I=I,dd=dd,threshold=np.full(len(m),picks['S'][3]),
                rg=np.full(len(m),picks['CG'][1]),rs=np.full(len(m),picks['S'][1]),
                cg=np.full(len(m),picks['CG'][2]),ss=np.full(len(m),picks['S'][2])),picks,grid

def features(b,p):
    return np.column_stack([b['x'],np.tile(np.column_stack([p,np.zeros(len(p))]),(1,30)),b['v']])
@lru_cache(512)
def regress(train,test):
    data=np.array(train); X=data[:,:-1]; y=data[:,-1]
    sd=X.std(0);sd[sd==0]=1
    t=(np.array(test)-X.mean(0))/sd
    X=(X-X.mean(0))/sd
    rng=np.random.default_rng(RNG)
    f=rng.standard_normal((X.shape[1],24));phase=rng.uniform(0,2*np.pi,24)
    i,j=np.triu_indices(len(y),1)
    bw=np.median(np.linalg.norm(X[i]-X[j],axis=1))
    assert bw>0
    best=None
    for factor in (.5,1.,2.):
        phi=lambda x: np.cos((x@f)/(factor*bw)+phase)*math.sqrt(2/24)
        H=phi(X)
        for lam in (.1,1.):
            w=np.linalg.solve(H.T@H+lam*np.eye(24),H.T@y)
            loss=np.mean((y-H@w)**2)
            if best is None or loss<best[0]:
                best=(loss,phi(t)@w,(factor,lam))
    return best[1],best[2]

def student(X,target,f,a):
    z=np.zeros(len(f));cfg=[]
    for j in range(5):
        keep=(f!=a)&(f!=j)
        train=tuple(map(tuple,np.column_stack([X[keep],target[keep]])))
        z[f==j],par=regress(train,tuple(map(tuple,X[f==j])))
        cfg.append(par)
    return z,cfg

def combine(b,t,H,a,three=False):
    f,v,u=b['f'],b['v'],b['u']
    group=np.digitize(v,[3,7] if three else [3])
    base=[t['G'],np.zeros(len(u)),t['N']]
    design={'B':base,'V':base+[t['S']],'W':base+[t['D']],'J':base+[H],'K':base+[H,t['S']]}
    result={};log=[]
    for label,cols in design.items():
        X=np.column_stack(cols)
        coeff=np.zeros_like(X);initial=np.zeros_like(X);opt=np.zeros_like(X)
        for j in range(1+int(group.max())):
            mask=(group==j); train=mask&(f!=a)
            if label!='B':
                parent='J' if label=='K' else 'B'
                initial[mask,:-1]=result[parent+'w'][mask]
            start=initial[mask][0]
            w,_,proof=fit(X[train],u[train],[False]*len(cols),start=start,closest=True)
            assert proof.gap<=Q(1,1000) and min(w)>=0
            opt[mask]=w
            log.append([label,j,proof.path,float(proof.gap)])
        # Inherit across the joint objective (not a separate cutoff per group).
        loss=lambda W:np.mean(np.abs(u-(X*W).sum(1))[f!=a])
        coeff=initial if label!='B' and loss(initial)-loss(opt)<=1e-6 else opt
        result[label+'w']=coeff
        result[label]=(X*coeff).sum(1)
    return result,log

def learn(b):
    f=b['f']
    output={}; audit=[]; grids=[]
    for a in range(5):
        t,picks,grid=teacher(b,a)
        H,cfg=student(features(b,t['ps']),t['S'],f,a)
        c,log=combine(b,t,H,a)
        alt,log3=combine(b,t,H,a,True)
        audit.append(dict(arms=picks,student=cfg,proofs=log+log3))
        grids.append(grid)
        for k,v in {**t,**c,'H':H,**{'three'+k:v for k,v in alt.items()}}.items():
            if k not in output:output[k]=np.empty_like(v)
            output[k][f==a]=v[f==a]
    return output,audit,grids
