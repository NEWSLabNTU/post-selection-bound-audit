"""Synthetic outcomes only. Native float64 retained in a sealed anonymous bank."""
import numpy as np
import math
from .fixed19 import check
from .k6_method18 import implants,U30,SCALE

class Window:
    def __init__(self,main,m,db,tier,bank):
        self.m=m
        rows,self.origin,self.rot,*_=main.prepare(m,db,main.r.MODELS['DenseTNT'])
        self.bank,self.index=bank,bank.add(rows)
        def local(i):
            _,xy,scores,top=rows[i]
            return (xy[top]-self.origin)@self.rot
        self.base=local(0)
        self.stratum=m['fold'],int(tier),int(bool(m['outside']))
        check(tier in (0,1,2))
        self.lex=int(m['lexical'])
        self.reader=main.r
        menu=(local(i).tolist() for i,k in enumerate(self.keys) if k[0]=='R')
        self.info=implants(self.base.tolist(),menu)
    @property
    def keys(self):
        return tuple(self.reader.menu(self.m['slots'],self.m['outside'],self.reader.MODELS['DenseTNT']))
    def local(self,i):
        data=self.bank.get(self.index)[i]
        top=max(range(6),key=data[360:366].__getitem__)
        check(top==data[366])
        return (data[:360].reshape(6,30,2)[top]-self.origin)@self.rot
    def background(self,si,j):
        p=[125706,1268,1,j,si,self.lex] if j else [125706,si,self.lex]
        noise=np.random.Generator(np.random.PCG64(np.random.SeedSequence(p))).choice([-5.,5.],size=(30,2))
        noise[:,0]+=np.array(U30)*(-20.,0.,20.)[self.stratum[1]]
        return self.base+noise/1000
    def shift(self,axis,k):
        return np.zeros((30,2)) if axis=='P0' else np.array(self.info[axis][k-1])

class Cache:
    def __init__(self,main,ordered,db,stack):
        from .bank19 import Bank
        bank=Bank(stack)
        self.seed,self.checkpoint=db.seed,db.checkpoint
        tier=main.r.cl243_core.stratum_p3(np.asarray([m['speed'] for m in ordered]))
        self.raw={m['id']:Window(main,m,db,g,bank) for m,g in zip(ordered,tier)}
        check(len(self.raw)==5858 and len(set(w.lex for w in self.raw.values()))==5858)
        bank.seal()
        self.bins={}
        for w in sorted(self.raw.values(),key=lambda x:x.lex):
            self.bins.setdefault(w.stratum,[]).append(w)
        a=np.array([w.info['length_mm'] for w in self.raw.values()])
        check(a.mean()>0)
        err=[w.info['menu_error_mm'] for w in self.raw.values() if w.info['physical_R_index'] is not None]
        self.desc=dict(zero=int((a==0).sum()),nonzero=int((a>0).sum()),mean=float(a.mean()),
                       quartiles=np.percentile(a,[25,50,75]).tolist(),maximum=float(a.max()),
                       empty=len(a)-len(err),menu_mean_mm=float(np.mean(err)))
    def window(self,m):
        w=self.raw[m['id']]
        check(m is w.m)
        return [(k,row[:360].reshape(6,30,2),row[360:366],int(row[366])) for k,row in zip(w.keys,w.bank.get(w.index))]
    def source(self,si,j,axis,k,broken):
        y={}
        tally=[]
        signed=np.zeros(2)
        for key,group in self.bins.items():
            n=len(group)
            p=[125706,1268,2,j,si,*key] if j else [125706,99,si,*key]
            rng=np.random.Generator(np.random.PCG64(np.random.SeedSequence(p)))
            step=int(rng.integers(1,n)) if broken and n>1 else 0
            equal=effective=0
            for i,w in enumerate(group):
                v=group[(i+step)%n]
                delta=v.shift(axis,k)
                effective+=int(not np.array_equal(delta,w.shift(axis,k)))
                equal+=int(v.info['sign']==w.info['sign'])
                signed+=delta.mean(0)
                y[w.m['id']]=(w.background(si,j)+delta/1000)@w.rot.T+w.origin
            tally.append((key,n,n if step else 0,effective,equal,int(n==1)))
        return Target(self.seed,y),dict(strata=tally,signed_mm=(signed/len(y)).tolist(),
             windows=len(y),moved=sum(t[2] for t in tally),effective=sum(t[3] for t in tally))

class Target:
    def __init__(self,s,y): self.seed,self.y=s,y
    def read(self,s,w):
        check(self.seed==s)
        return s,w,np.ones(30,dtype=bool),self.y.pop(w)
