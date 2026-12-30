"""Independent oracle and synthetic fixtures. No imports from either implementation. Never opens data.
The small-ledger oracle is exact in its stated one-dimensional, balanced fixture, not a general ridge solver.
Quantities in the fixture oracle use metres in and mm out. Hand examples use the signed example unit.
"""
import math
import hashlib
from types import SimpleNamespace as NS
import numpy as np

def scalar_field(x):
    x=np.asarray(x,dtype=float)
    y=np.zeros(x.shape+(30,2))
    y[...,0]=x[...,None]
    return y

def balanced_ledger():
    # Every fold has 40 pairs. All complete three-fold pools have 240 donors.
    ids=[];fold=[];filled=[0]*5
    for i in range(100000):
        key=f'tiny-{i:05d}'
        f=int(hashlib.sha256(('womd-fold-v1|'+key).encode()).hexdigest(),16)%5
        if filled[f]<80:
            ids.append(key);fold.append(f);filled[f]+=1
        if len(ids)==400:break
    signs=np.empty(400)
    f=np.array(fold)
    for a in range(5):signs[f==a]=np.tile([-1.,1.],40)
    X=np.zeros((400,36));X[:,0]=signs
    # Deliberate edge cases. Delete row offers a perfect displacement, best legal row duplicated.
    acts={}
    for i in range(400):
        v=signs[i]
        y=scalar_field([0.,v/16,v/32,v/8,v/32,-v/16])
        acts[i]=dict(Y=y,kind=np.array([0,1,2,2,2,2]),M6=scalar_field(np.zeros(6)),k0=0)
    ix=np.arange(400)
    d=NS(n=400,day=ix,rec=ix,window_id=ids,fold=f,v0=np.ones(400),repl=np.ones(400,bool),L=np.ones(400,int))
    return NS(d=d,acts=acts,X=X,E=scalar_field(-signs/16),Y0=scalar_field(np.zeros(400)),
              donor=np.maximum(ix-1,0)+np.where(ix==0,1,0))

def oracle(z,outer,odd=False):
    """Rebuild directly from the small ledger, including both donor kinds. No fitted fields enter.
    P10 and P3 corrections are identically zero by pair balance. After standardization X is ±1.
    The only nonzero ridge coefficient is -(n/16)/(n+alpha), for train size n.
    """
    d=z.d
    x=z.X[:,0]
    assert np.all(z.X[:,1:]==0) and np.array_equal(z.E,scalar_field(-x/16))
    assert np.all(d.v0==1) and np.all(d.repl) and d.n==400
    for f in range(5):
        assert sorted(x[d.fold==f])==[-1.]*40+[1.]*40
    actions=[]
    for i in range(d.n):
        a=z.acts[i]
        y=a['Y'][a['kind']==2]-a['Y'][a['kind']==0][0]
        assert np.array_equal(y,scalar_field(y[:,0,0]))
        actions.append(y[:,0,0])
    actions=np.stack(actions)
    rank=sorted(range(d.n),key=lambda j:d.window_id[j].encode())
    borrowed=np.empty(d.n,int)
    for i,who in enumerate(rank):borrowed[who]=rank[i-1 if i else 1]
    menus=[actions,None,actions[borrowed]]
    tr=d.fold!=outer
    te=np.flatnonzero(~tr)
    count=np.where(tr,240,320)
    neighbor=np.array([[j for j in rank if d.fold[j] not in (outer,d.fold[i])][:201] for i in range(d.n)])
    if odd:neighbor=neighbor[:,::2]
    rows=[[] for _ in range(3)]
    # Each candidate stores unrounded inner utility, order fields and its own full outer outputs.
    for k in [0,1]:
        for alpha in (.1,10.,1e3,1e5,1e7):
            for lam in (.1,.2,.3,.5,.7,1.,1.5,2.):
                prior=lam*x*count/(16*(count+alpha))
                dn=(count-80)[:,None]
                e=x[neighbor]/16-lam*x[neighbor]*dn/(16*(dn+alpha))
                t=prior[:,None]+k*e
                base=abs(t).mean(1)
                for b,M in enumerate(menus):
                    if b==1:
                        winner=np.full(d.n,-1)
                        choice=np.sort(t,axis=1)[:,t.shape[1]//2]
                    else:
                        losses=np.stack([abs(t-v[:,None]).mean(1) for v in M.T],axis=1)
                        winner=np.argmin(losses,axis=1)
                        choice=M[np.arange(d.n),winner]
                    score=1000*(base-abs(t-choice[:,None]).mean(1))
                    value=1000*(abs(x/16)-abs(x/16-choice))
                    sorted_train=sorted(score[tr])
                    def quant(q):
                        pos=q*(len(sorted_train)-1)
                        a,b=math.floor(pos),math.ceil(pos)
                        return sorted_train[a]+(pos-a)*(sorted_train[b]-sorted_train[a])
                    tau=[math.inf]+[quant(1-p) for p in (.01,.02,.05,.10,.15,.25,.35,.50,.75)]+[-math.inf,0.]
                    for no,g in enumerate(tau):
                        act=score>g
                        U=math.fsum(value[tr & act])/tr.sum()
                        key=(k,lam,-alpha,np.count_nonzero(act & tr),no)
                        rows[b].append((U,key,g,choice[te],score[te],winner[te],act[te]))
    result=[]
    for arm in rows:
        assert len(arm)==960
        best=max(v[0] for v in arm)
        result.append(min((v for v in arm if best-v[0]<=1e-6),key=lambda v:v[1]))
    return te,result

def certificate(t,x):
    """Independent L237 per-frame subgradient at the supplied, possibly approximate solution.
    Inputs [J,T,2] and [T,2] in metres. Returns dimensionless v and mean gap in mm.
    """
    v=[];gap=[]
    for a,cloud in zip(x,t.swapaxes(0,1)):
        dif=[(float(a[0]-p[0]),float(a[1]-p[1])) for p in cloud]
        nonzero=[(u,w,math.hypot(u,w)) for u,w in dif if u or w]
        n=len(dif)-len(nonzero)
        sx=math.fsum(u/r for u,w,r in nonzero)
        sy=math.fsum(w/r for u,w,r in nonzero)
        length=math.hypot(sx,sy)
        scale=(1-n/length)/len(dif) if length>n else 0
        vx,vy=scale*sx,scale*sy
        v.append([vx,vy])
        gap.append(max(vx*u+vy*w for u,w in dif))
    return np.asarray(v),1000*math.fsum(gap)/len(gap)

def lengths(z):
    return np.hypot(z[...,0],z[...,1]).mean(-1)
def envelope(t,x,menu):
    """L242 at actual x. Never truncate a negative cost. Units mm.
    Independently derived B for e=x-t and h=d-x. Triangle inequality bounds the
    remainder by 2|h|. Concavity of sqrt gives |h|^2/(2|e|) where e!=0.
    At hits use 2|h| with the balancing subgradient of norm at most one.
    """
    v,delta=certificate(t,x)
    h=menu-x
    r=1000*lengths(t-x).mean()
    q=1000*lengths(h).min()
    cost=1000*min(lengths(t-d).mean() for d in menu)-r
    dist=np.hypot(*(t-x).transpose(2,0,1))
    upper=[]
    for a in h:
        l=np.hypot(a[:,0],a[:,1])
        quad=np.divide(l*l,2*dist,where=dist>0,out=np.full_like(dist,np.inf))
        remainder=np.minimum(2*l,quad).mean()
        upper.append(1000*(remainder+np.sum(v*a,axis=-1).mean()))
    return NS(v=v,delta=delta,c=cost,q=q,r=r,lo=max(-delta,q-2*r),hi=min(q,min(upper)))

def verify_accounting(cols):
    """One vector per quantity. Supply window vectors, seed means or the paired draw matrix."""
    z=cols
    diffs={
        '46_i':z['F1']-(z['old']+z['F2']-z['F3']),
        '46_ii':z['F1']-(z['mismatch']+z['negative_cost']+z['retuning']),
        '49_i':z['question1']-z['scoring']-z['shape'],
        '49_ii':z['question2']-z['change']-z['gate']}
    return {**{k:np.max(np.abs(v)) for k,v in diffs.items()},
            '49_shape':np.max(np.abs(z['shape'])-z['shape_limit']),
            '49_second':np.max(np.abs(z['question2'])-z['second_limit'])}

