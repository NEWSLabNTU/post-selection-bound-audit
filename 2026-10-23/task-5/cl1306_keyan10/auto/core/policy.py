"""Offline in-memory adapter for the *bound* greedy and regression functions.
No caller with data privileges. Cohort order, parameter names, active code digests and
read authority are preconditions of the separate custody adapter.
"""
import numpy as np
from .pair import need, stamp, singles, combos, historical
from .fields import DECISION
KS=(1,2,3,5)
EXPECTED={20261006:(9969,3521,10232,3104),20261007:(6984,2455,7134,2056),20261008:(9756,3463,10093,3100)}

def policy(m,a,ws,menus,speed):
    idx=[i for i,w in enumerate(ws) if w.L>0]
    n=len(ws)
    y=np.stack([np.asarray(u[0][0],np.float64) for u in menus])
    f=np.column_stack([np.stack([ws[i].ctx18 for i in idx]),
                       np.array([ws[i].meta['N_w'] for i in idx],float)/100,
                       np.array([ws[i].L for i in idx],float)/100,speed[idx],
                       np.stack([menus[i][1] for i in idx])])
    need(f.shape==(4081,36) and np.isfinite(f).all() and np.isfinite(y).all())
    need(set(a)==set(DECISION))  # verified in fields.validated_projection before any GPU work
    corr,b,_,_=m.ACT.cmed(a,speed)
    base=y-corr
    field=np.full_like(y,np.nan)
    field[idx]=m.ACT.ridge(a,'n6',f)
    axis=a['n6.V'][b]
    ip=m.K9.n6_inner(field,axis)
    valid=(a['n6.layer_occupied'][b]!=0)&np.isfinite(ip)&(ip!=0)
    active=np.zeros(n,bool);active[idx]=True
    valid &= active
    step,score,ok=m.K9.n6_corr(np.where(valid,ip,0.0),axis,a['n6.b_mm'][b],valid,a['n6.kappa'][0])
    tau=a['n6.tau'][0]
    need(not np.isnan(tau) and not np.isnan(a['s.tau'][0]))
    on=ok & (score>tau)
    reg=m.ACT.ridge(a,'s',f)
    d=m.W.Decision(y,base,reg,a['s.lam'][0],a['s.tau'][0],idx)
    for j,i in enumerate(idx):
        sw=ws[i].kind==m.C.A_REP
        need(sw.sum()==m.C.K*ws[i].L and m.C.K==14)
        Y=np.asarray(menus[i][0][...],dtype=np.float64,order="C")
        d.select(i,Y,sw,np.flatnonzero(sw),ws[i].L)
        [(g,p)]=m.K9.pick_dhat(Y,0,sw,reg[j:j+1]*a['s.lam'][0])
        ps,gs=d.sel[i]
        need(p[0]==ps[0] and g[0]==gs[0] and np.isfinite(gs).all())
        need((np.isfinite(g[0]) and g[0]>d.tau)==((1,i) in d.rows))
    return dict(d=d,step=step,on=on,score=np.where(valid,score,np.nan),tau=tau,menus=menus)

def choices(p,i):
    d=p['d']
    picks,gains=d.sel.get(i,(None,None))
    return dict(n6_on=bool(p['on'][i]),n6_score=p['score'][i],n6_tau=p['tau'],
                step=p['step'][i],path=picks,gain=gains,tau=d.tau,
                keys={k:d.keys.get((k,i)) for k in KS},
                rows={k:tuple(d.rows.get((k,i),())) for k in KS})

def finish(m,p,i,choice,real):
    d=p['d']
    # N6 fixed = hold the H gate AND signed correction. Never re-use H prediction as U.
    out={'N6':d.baseline[i]-np.where(choice['n6_on'],choice['step'],0.0)}
    for k in KS:
        r=choice['rows'][k]
        z=d.baseline[i].copy()
        if r:
            v=np.asarray(p['menus'][i][0][r[0]],np.float64) if len(r)==1 else real[choice['keys'][k]]
            z=m.W.shifted(z,d.native[i],v)
        out['S' if k==1 else k]=z
    need(all(x.shape==(30,2) and x.dtype==np.float64 and np.isfinite(x).all() for x in out.values()))
    return out

def anchor(w,i,h,p):
    # Read-only, independently authorized projection of original N6, S and prelabel fields.
    z=w.hist
    real={}
    if w.L:
        need(stamp(z['picks'])==stamp(h['path']) and stamp(z['predicted_gain_mm'])==stamp(h['gain']))
    else:
        need(np.all(z['picks']==-1) and np.isnan(z['predicted_gain_mm']).all())
    need(h['n6_on']==z['n6_acted'] and tuple(z['s_rows'])==h['rows'][1])
    for k in KS:
        r=h['rows'][k]
        need(z['acted_'+str(k)]==bool(r))
        if r:
            t=z['action_top1_'+str(k)]
            v=np.asarray(p['menus'][i][0][r[0]],np.float64) if len(r)==1 else real.setdefault(h['keys'][k],t)
            need(stamp(t)==stamp(v))
    return real

def preflight(m,seed,ws,a):
    need(seed in EXPECTED and len(ws)==4817 and len({w.key for w in ws})==4817)
    need(all(w.system==seed and w.L==len(w.meta['cand_ids']) and
             np.array_equal(w.kind,w.single['a_type']) for w in ws))
    need(sum(len(w.kind) for w in ws)==3139908)
    speed=np.array([w.speed for w in ws],float)
    hp=policy(m,a,ws,[historical(m,w) for w in ws],speed)
    plans=[]
    n=b=t=s=extra=0
    for i,w in enumerate(ws):
        h=choices(hp,i)
        old=hp['d'].need(i)
        n+=len(old);b+=int(bool(old));s+=int(bool(h['rows'][1]))
        t+=sum(len(r)>=2 for r in h['rows'].values())
        true_old=anchor(w,i,h,hp)
        need(sorted(true_old)==old)
        H=finish(m,hp,i,h,true_old)
        need(set(H)==set(w.hist['final']) and all(stamp(H[k])==stamp(w.hist['final'][k]) for k in H))
        need(stamp(H['S'])==stamp(w.hist['output_1']))
        for k in old:
            m.M.combo_ids(w.meta['slot_ids'],w.meta['cand_ids'],k)
        plans.append((h,old,true_old,H))
    need((n,b,t,s)==EXPECTED[seed])
    return plans

def execute(m,ad,seed,ws,a,plans,sink):
    need(len(plans)==len(ws)==4817 and all(w.system==seed for w in ws))
    speed=np.array([w.speed for w in ws],float)
    streams=[singles(m,ad,w,sink) for w in ws]
    P={k:policy(m,a,ws,[v[k] for v in streams],speed) for k in 'OU'}
    extra=0
    for i,w in enumerate(ws):
        h,old,true_old,H=plans[i]
        o,u=(choices(P[k],i) for k in 'OU')
        ch={'H':h,'O':o,'U':u}
        new=P['U']['d'].need(i)
        extra+=len(set(new)-set(old))
        need(extra<=3*4081)
        c=combos(m,ad,w,old,new,sink)
        fixed={x:finish(m,P[x],i,h,c[x]) for x in 'OU'}
        U=finish(m,P['U'],i,u,c['U'])
        # O-reselected can only be evaluated on keys already observed in O.
        natural_old=P['O']['d'].need(i)
        O=finish(m,P['O'],i,o,c['O']) if set(natural_old)<=set(old) else None
        sink.window(seed,w.key,ch,H,fixed['O'],fixed['U'],U,O,true_old,c)
    return extra
