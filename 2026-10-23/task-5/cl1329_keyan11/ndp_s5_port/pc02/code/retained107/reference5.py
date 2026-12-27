"""S5 independent E9 fits, paired cross-scoring and menu placebo components."""
from types import SimpleNamespace as NS
import numpy as np
from . import independent5 as ref
from .fixed19 import check,same
from s5_timing import target_id,key,VIEWS

def alt_cost(x):
    return np.hypot(x[...,0],x[...,1]).mean(-1)*1000

def ratios(seed,data):
    ids=[m['id'] for m,*_ in data]
    j0=np.array([1000*np.linalg.norm(base-world,axis=1).mean() for m,z,x,menu,t,world,nat,dels,base,_ in data])
    lex=[m['lexical'] for m,*_ in data]
    speed=[m['speed'] for m,*_ in data]
    residual=np.stack([z-t for m,z,x,menu,t,*_ in data])
    donors=list(ref.donor_draws(ids,lex,j0,speed,seed))
    out={}
    for i,(m,z,x,menu,t,world,native,dels,_,_) in enumerate(data):
        def best(options,y):
            if not len(options):return np.zeros(len(y))
            # Chunking over artificial targets avoids an all-menus-by-draw cube.
            return np.array([max(0.,float(alt_cost(z-a)-alt_cost(options-a).min())) for a in y])
        swap=best(menu,[t])[0]
        nat=best(native,[t])[0]
        deletion=best(dels,[t])[0] if len(menu) else 0.
        out.setdefault('H_over_E',[]).append((swap,j0[i]))
        out.setdefault('Hcomb_over_E',[]).append((max(swap,deletion),j0[i]))
        e=residual[i]
        left=e[:,::-1]*[-1,1]
        peers=residual[list(donors[i])]
        fields=dict(rot=np.stack([left,-left]),sign=-e[None],
                    donor=peers*(j0[i]/alt_cost(peers))[:,None,None])
        for kind,field in fields.items():
            for name,actions,den in (('native',native,nat),('swap',menu,swap)):
                u=best(actions,z-field).mean() if len(field) else np.nan
                out.setdefault(name+'_'+kind,[]).append((u,den))
    return donors,{k:np.array(v) for k,v in out.items()}

def verify_parts(p,parts,expected):
    donors,rat=expected
    check([tuple(x['donor_indices']) for x in p['scenes']]==donors)
    rng=np.random.Generator(np.random.PCG64(20261115))
    n=len(donors)
    check(set(parts)=={k for k,v in rat.items() if np.isfinite(v[:,0]).sum()>4})
    for start in range(-1,20000,100):
        # First iteration checks the original support and draws 0..98.
        if start<0:
            idx=np.vstack([np.arange(n),rng.integers(0,n,size=(99,n))])
        else:
            idx=rng.integers(0,n,size=(min(100,20000-start),n))
        for name,a in parts.items():
            sz=2001 if name.endswith('_over_E') else 20001
            if start>=sz-1:continue
            rows=idx[:sz-start-1]
            u,d=rat[name].T
            v=u[rows]
            b=a[start+1:start+1+len(rows)]
            check(np.array_equal(b[:,1],np.isfinite(v).sum(1)) and (b[:,3]==n).all())
            same(b[:,0]/n,np.nansum(v,axis=1)/n)
            same(b[:,2]/n,d[rows].mean(1))

def independent(seed,stream):
    data=list(stream)
    check(len(data)>4)
    ids=[]; speeds=[]; bases=[]; designs=[]; y=[]; menus=[]; cv=[]; stamps=[]; keys=[]
    for m,z,x,menu,t,world,*_ in data:
        h=m['history']
        cv.append(ref.check_cv(h['s0_obj_trajs'][0,:,:2],h['s0_obj_trajs_mask'][0],z,t))
        ids.append(m['id']); keys.append(key(m)); speeds.append(m['speed'])
        bases.append(z); designs.append(x); y.append(t); menus.append(menu); stamps.append(target_id(world))
    fits={v:ref.fit_view(ids,speeds,np.stack([x[i] for x in designs]),bases,y,menus.__getitem__)
          for i,v in enumerate(VIEWS)}
    return keys,(stamps,cv,fits),ratios(seed,data),NS(raw=data[0][-1])

def crossed(base,new):
    check(base.identity==new.identity)
    def score(fit,target):
        e=fit.err+(fit.y-target)
        c,n,s=(ref.length(x) for x in (e,e-fit.n6,e+fit.swap))
        return np.column_stack((c-n,n-s))
    def separately(fit,target):
        c,n,s=[alt_cost(path-target) for path in fit.reference['arms']]
        return np.stack((c-n,n-s),axis=1)
    cols=[]
    for f,t in ((new,new),(new,base),(base,new),(base,base)):
        live=score(f,t.y)
        expected=separately(f,t.reference['future'])
        same(live,expected)
        if f is t:same(live,f.diag)
        cols.append(live)
    return np.stack([new.diag,base.diag,*cols],axis=2)
