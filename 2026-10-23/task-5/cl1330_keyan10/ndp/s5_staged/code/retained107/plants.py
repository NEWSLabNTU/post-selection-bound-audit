"""S5 125705. Separate reader and independent factories. In-memory artificial futures only."""
from types import SimpleNamespace
from math import cos,sin,fsum,hypot
import numpy as np
from .fixed19 import check,same
from .k6_method18 import implants,SCALE,U30
from . import independent5 as ref
from s5_timing import counts,SEEDS
from source5 import Target

class Plants:
    """Cache only target-invariant geometry and the menu-matched physical increment."""
    def __init__(self,main,ordered,db):
        self.seed=db.seed
        self.raw={}
        tiers=main.r.cl243_core.stratum_p3(np.asarray([m['speed'] for m in ordered]))
        for src,tier in zip(ordered,tiers):
            m=counts(src)
            rows,o,r,native,_=main.prepare(m,db,main.r.MODELS['NDPNet'])
            z=native[rows[0][-1]]
            menu=(((xy[top]-o)@r).tolist() for key,xy,_,top in rows if key[0]=='R')
            d=implants(z.tolist(),menu)
            self.raw[m['id']]=SimpleNamespace(m=m,z=z,o=o,r=r,stratum=(m['fold'],int(tier),int(m['L']>0)),
                sign=d['sign'],match=d['physical_R_index'],mm=d['length_mm'],error=d['menu_error_mm'],
                p2=np.array(d['P2'][-1]),lex=int(m['lexical']))
        self.bins={}
        for lex,w in enumerate(sorted(self.raw.values(),key=lambda w:w.m['id'].encode())):
            check(w.lex==lex)
            self.bins.setdefault(w.stratum,[]).append(w)
        check(len(self.raw)==len(ordered))
        a=np.array([w.mm for w in self.raw.values()])
        errors=[w.error for w in self.raw.values() if w.error is not None]
        self.desc=dict(mean=float(a.mean()),empty=len(a)-len(errors),nonzero=int((a>0).sum()),
                       zero=int((a==0).sum()),quartiles=np.percentile(a,[25,50,75]).tolist(),
                       maximum=float(a.max()),menu_mean_mm=float(np.mean(errors)) if errors else None)

    def make(self,key):
        j,a,k,b=key
        si=SEEDS.index(self.seed)
        from .k6_method18 import DOSE
        def shift(w):
            if a=='P0':return np.zeros((30,2))
            if a=='P2':return w.p2*SCALE[k-1]
            return np.column_stack((np.zeros(30),w.sign*np.array(U30)*DOSE[k-1]))
        y=Target(self.seed)
        counts=[]
        donors={}
        for cell,group in self.bins.items():
            n=len(group)
            entropy=[125705,1268,2,j,si,*cell] if j else [125705,99,si,*cell]
            step=int(np.random.default_rng(entropy).integers(1,n)) if b and n>1 else 0
            changed=equal=mismatch=0
            for ix,w in enumerate(group):
                donor=group[(ix+step)%n]
                donors[w.lex]=donor.lex
                delta=shift(donor)
                changed+=int(not np.array_equal(delta,shift(w)))
                equal+=int(w.sign==donor.sign)
                mismatch+=int(a=='P2' and w.match!=donor.match)
                entropy=[125705,1268,1,j,si,w.lex] if j else [125705,si,w.lex]
                noise=np.random.Generator(np.random.PCG64(np.random.SeedSequence(entropy))).choice([-5.,5.],(30,2))
                noise[:,0]+=np.array(U30)*(-20.,0.,20.)[cell[1]]
                f=(w.z+noise/1000+delta/1000)@w.r.T+w.o
                f.setflags(write=False)
                y.y[w.m['id']]=f
            counts.append((cell,n,n if step else 0,changed,equal,int(n==1),mismatch))
        return y,donors,dict(strata=counts,windows=len(y.y),moved=sum(t[2] for t in counts),
                             effective=sum(t[3] for t in counts))

def independent_stream(raw,ordered,seed,key,primary,assign,info):
    """Separate byte decoder upstream. No primary outputs enter the generator."""
    j,axis,k,broken=key
    si=(20261006,20261007,20261008).index(seed)
    cells={}
    table={}
    for ix,m in enumerate(sorted(ordered,key=lambda x:x['id'].encode('utf8'))):
        check(ix==m['lexical'])
        g=ref.fold(m['id']),int(np.searchsorted([.5,5.],m['speed'],side='right')),int(len(m['outside'])>0)
        cells.setdefault(g,[]).append(ix)
    for g,indices in cells.items():
        u=[125705,99,si,*g] if not j else [125705,1268,2,j,si,*g]
        rng=np.random.Generator(np.random.PCG64(np.random.SeedSequence(u)))
        n=len(indices)
        r=int(rng.integers(1,n)) if broken and n>1 else 0
        table.update(zip(indices,indices[r:]+indices[:r]))
    check(table==assign)
    meta=[]
    deltas={}
    codes={}
    for original,rec in raw:
        m=counts(original)
        z,x,menu=ref.reconstruct(m,rec)
        sign=1 if z[29,1]>=0 else -1
        u=np.arange(1,31)/30
        displacement=(menu-z)*1000
        def cost(i):
            return fsum(hypot(dx-sign*300*t,dy) for (dx,dy),t in zip(displacement[i],u))/30
        best=min(range(len(menu)),key=cost,default=None)
        chosen=np.zeros_like(z) if best is None else displacement[best]
        if axis=='P1':
            inc=np.zeros_like(z)
            inc[:,1]=sign*u*(100/3,100,200,300)[k-1]
        elif axis=='P2':inc=chosen*(1/9,1/3,2/3,1)[k-1]
        else:inc=np.zeros_like(z)
        w=info.raw[m['id']]
        check(w.match==best and w.sign==sign and np.array_equal(w.p2,chosen))
        lex=m['lexical']
        check(lex not in deltas)
        deltas[lex]=inc
        codes[m['id']]=SimpleNamespace(m=m,keys=tuple(r[0] for r in rec))
        c,s=cos(m['heading']),sin(m['heading'])
        rot=np.array([[c,-s],[s,c]])
        native=(rec[0][1]-m['origin'])@rot
        dels=np.asarray([(p[t]-m['origin'])@rot for a,p,_,t in rec if a[0]=='D']).reshape(-1,30,2)
        meta.append((m,z,x,menu,rot,native,dels,rec[0][1][rec[0][3]].copy()))
    check([m['id'] for m,*_ in meta]==[m['id'] for m in ordered])
    for m,z,x,menu,rot,native,dels,baseworld in meta:
        ix=m['lexical']
        params=[125705,si,ix] if j==0 else [125705,1268,1,j,si,ix]
        rand=np.random.Generator(np.random.PCG64(np.random.SeedSequence(params)))
        eps=rand.choice(np.array([-5.,5.]),size=(30,2))
        eps[:,0]+=np.arange(1,31)/30*(-20 if m['speed']<.5 else 0 if m['speed']<5 else 20)
        future=(z+eps/1000+deltas[table[ix]]/1000)@rot.T+m['origin']
        check(np.array_equal(primary.y[m['id']],future))
        yield m,z,x,menu,(future-m['origin'])@rot,future,native,dels,baseworld,codes
