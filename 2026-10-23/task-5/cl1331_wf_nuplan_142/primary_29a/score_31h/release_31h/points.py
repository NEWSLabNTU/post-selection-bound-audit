"""WF plan 160-221. Private aggregate arithmetic following the unique join."""
from collections import Counter
from math import fsum,ceil,isfinite
import numpy as np
from .adapter import day, need, matches
from .strata import st, Support
from .fullpass import FullSink

def ratio(a,b):
    return a/b if b else None

def rate(p,act,m):
    n=int(m.sum())
    count=int((act&m).sum())
    return dict(acted=count,evaluated=n,raw=ratio(count,n),day=p.mean(act.astype(float),m))

def gate(a):
    meta=a['gate_meta']
    g,h=meta['n6'],meta['n6_1se']
    defined=bool(h['defined'].item())
    m=int(h['m'].item())
    need(defined==(a['N6_1se'] is not None)==(m>=2))
    def tau(t):
        f=float(t['tau'].item())
        need(not np.isnan(f))
        return f if isfinite(f) else ('+inf' if f>0 else '-inf')
    return dict(pair=[int(g['grid'].item()),int(h['grid'].item()) if defined else None],
                m=m,reason=int(h['reason'].item()),se_mm=float(h['se_mm'].item()) if defined else None,
                tau=[tau(g),tau(h) if defined else None],defined=defined)

def check_private(sink):
    p=Support(sink)
    for s,a0 in sink.packages.items():
        a=a0['private']
        need(tuple(a['window_id'])==tuple(r['window_id'] for r in p.rows))
        need(np.array_equal(a['v0'],p.speed,equal_nan=True))
        code=a['n6_pool_code']
        need(code.dtype==np.int8 and code.shape==(p.n,) and np.array_equal(code==0,~p.r))
        cnt=a['n6_pool_counts']
        need(cnt['all_replaceable']==p.r.sum()==sum(int((code==i).sum()) for i in range(1,5)))
        for j,k in enumerate(('empty_layer','nonfinite','signed_zero','finite_nonzero'),1):
            need(cnt[k]==int((code==j).sum()))
        need(set(a['first_round'])=={'H_cv','H_cv_tau0','P_del','G_direct','G_direct_forced'})
        need(a['s_nonfinite']==int((p.r&~np.isfinite(a['S']['score'])).sum()))
        gate(a)

def matching(p,a,k):
    act=a[k]['acted']
    base=set(np.flatnonzero(act))
    x=a['W_'+k]
    record=[r['recording'] for r in p.rows]
    out={}
    picks={}
    for name,(ids,ok) in matches(x,record):
        q=[x['system']] if name=='system' else list(x['recordings'].values())
        z={key:sum(int(row[key]) for row in q) for key in ('requested','available','shortfall')}
        z.update(available_match=ok,selected=len(ids),divergence=None,rates=None)
        if ok:
            need(len(ids)==len(base)==z['requested'])
            picks[name]=ids
            z.update(divergence=ratio(len(base-ids),len(base)),missed=len(base-ids),
                     intersection=len(base&ids),rates=rate(p,np.isin(np.arange(p.n),list(ids)),p.all))
        out[name]=z
    both=len(picks)==2
    n=len(picks['system']&picks['recording']) if both else None
    return dict(matched=out,intersection=n,quota=len(base) if both else None,
                share=ratio(n,len(base)) if both else None,identical=(n==len(base)) if both else None)

def diagnostic(p,x):
    if not np.isfinite(x).all() or not p.n:
        return dict(reason='missing required full-population value')
    daily=[p.mean(x,p.day==d) for d in np.unique(p.day)]
    weights=st.support_weights(p,p.all)
    c=weights*np.maximum(x,0.)
    order=sorted(range(p.n),key=lambda i:(-c[i],p.rows[i]['window_id'].encode('utf8')))
    total=fsum(c)
    cuts={str(k):ratio(fsum(c[i] for i in order[:(k*p.n+99)//100]),total) for k in (1,5,10)}
    drop=[fsum(daily[:i]+daily[i+1:])/(len(daily)-1) for i in range(len(daily))] if len(daily)>1 else []
    return dict(top=cuts,zero_denominator=int(total==0),positive_days=sum(x>0 for x in daily),days=len(daily),
                omit_min=min(drop) if drop else None,omit_max=max(drop) if drop else None)

def points(sink):
    need(sink.complete)
    p=Support(sink)
    per={}
    for s,v in sink.data.items():
        a=sink.packages[s]['private']
        meta=gate(a)
        rates={k:rate(p,a[k]['acted'],p.all) for k in ('N6','S','M1','M2','CG(F0)','CG_S')}
        rates['N6-1se']=rate(p,a['N6_1se']['acted'],p.all) if meta['defined'] else None
        for k,ref in a['first_round'].items():
            rates[k]=rate(p,ref['acted'],p.all)
        x={'N6-C-med':v['N6-C-med'],'S-N6':v['S-N6'],'S-C-med':v['C-med']-v['S'],
           'C-med-S0':v['C-med-S0'],'N6-S0':v['J']-v['N6'],'S-S0':v['J']-v['S'],
           'N6-1se-C-med':v['C-med']-v['N6-1se'],'N6-1se-N6':v['N6']-v['N6-1se']}
        for arm in ('CG(F0)','CG_S'):
            x['S-'+arm]=sink.cg[s][arm][:,0]-v['S']
        full={k:p.stat(y,p.all) for k,y in x.items()}
        if not meta['defined']:
            for k in ('N6-1se-C-med','N6-1se-N6'):
                full[k]=dict(**p.counts(p.all),value=None,status='undefined N6-1se',m=meta['m'],reason=meta['reason'])
        q=[full[k]['value'] for k in ('N6-S0','N6-C-med','C-med-S0')]
        code=a['n6_pool_code']
        pool={i:rate(p,code==i,p.r) for i in (1,2,3,4)}
        pool.update(nonempty=int((code>1).sum()),S_nonfinite=int(a['s_nonfinite']),N=int(p.r.sum()),
                    zero_conditional=ratio(int((code==3).sum()),int((code>=3).sum())))
        per[s]=dict(full=full,rates=rates,O3=meta,O16=pool,O19={k:int(z) for k,z in a['M2']['counts'].items()},
                    matches={k:matching(p,a,k) for k in ('N6','S')},diagnostic=diagnostic(p,x['N6-C-med']),
                    O11_residual_mm=None if None in q else q[0]-(q[1]+q[2]),
                    issues=dict(Counter(t for t in sink.issues[s] if t)))
    avg={k:st.mean_of_three([r['full'][k] for r in per.values()]) for k in x}
    avg_rates={k:{mode:st.mean_of_three([(r['rates'][k] or {}).get(mode) for r in per.values()])
                  for mode in ('raw','day')} for k in rates}
    d=[r['diagnostic'] for r in per.values()]
    diag={k:st.mean_of_three([z.get(k) for z in d]) for k in ('positive_days','days','omit_min','omit_max')}
    diag['top']={str(k):st.mean_of_three([z.get('top',{}).get(str(k)) for z in d]) for k in (1,5,10)}
    c=avg['C-med-S0']
    return dict(support=p.counts(p.all),systems=per,average=avg,average_rates=avg_rates,diagnostic=diag,
        O3_pairs=[r['O3']['pair'] for r in per.values()],O3_note='no band was specified for this contrast',
        O11_note='Native-relative totals are context; the former AutoBot endpoint on these quantities was withdrawn. On identical support N6 − S0 = (N6 − C-med) + (C-med − S0).',
        O11_sentence='The calibration baseline did not have lower error than the native prediction on these recordings.' if c is not None and c<=0 else None)

