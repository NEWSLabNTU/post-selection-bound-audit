"""WF R2 private tables. Frozen CL999G join_stats supplies ranks, AUC and weights.
No AutoBot thresholds, disclosures, readers or signed records are imported.
"""
import math
from collections import Counter, defaultdict
from itertools import combinations
import numpy as np
from .adapter import day, need
from . import join_stats as st

TAG='AutoBot 开发后设计，Wayformer 事前指定'
L_NAMES=('1-19','20-44','45+')
def group(a):
    return np.unique(a,return_inverse=True)[1].reshape(-1)

class Support:
    def __init__(self,sink):
        self.n=sink.n
        self.rows=sink.rows[day.SYSTEMS[0]]
        self.day=group([w['vehicle_day'] for w in self.rows])
        self.rec=group([w['recording'] for w in self.rows])
        self.L=np.array([w['L'] for w in self.rows])
        self.band=np.array([w['L_band'] for w in self.rows])
        self.all=np.ones(self.n,bool)
        self.r=self.L>0
        self.speed=sink.v0
        need(np.array_equal(self.band,np.where(self.r,np.searchsorted([19,44],self.L),-1)))
    def counts(self,m):
        return st.counts(self,m)
    def mean(self,x,m):
        g=defaultdict(lambda:defaultdict(list))
        for i in np.flatnonzero(m):
            g[self.day[i]][self.rec[i]].append(x[i])
        def mean(z):
            return math.fsum(z)/len(z)
        return mean([mean([mean(items) for items in recs.values()]) for recs in g.values()]) if g else None
    def stat(self,x,m,raw=False,display=False,finite_support=False):
        ok=m & np.isfinite(x)
        v=self.counts(ok if finite_support else m)
        missing=int((m & ~ok).sum())
        v.update(missing=missing,value=None)
        if not v['windows']:
            v['status']='empty'
        elif missing and not finite_support:
            v['status']='nonfinite required'
        elif display and not st.shown(v):
            v['status']='counts only'
        else:
            v.update(status='shown',value=float(x[ok].mean()) if raw else self.mean(x,ok))
        return v

def quant(x,m):
    ok=m & np.isfinite(x)
    q=np.full(len(x),-1,dtype=int)
    cuts=None
    status='empty'
    if ok.any():
        cuts=np.quantile(x[ok],[.2,.4,.6,.8],method='linear')
        q[ok]=np.searchsorted(cuts,x[ok],side='left')+1
        status='degenerate' if np.ptp(x[ok])==0 else 'defined'
    return q,dict(cuts=None if cuts is None else cuts.tolist(),status=status,
                  excluded=int((m & ~ok).sum()),members=int(ok.sum()))

def grid(p,q,margins=True):
    for i in range(1,6):
        for b,t in enumerate(L_NAMES):
            yield 'Q%d|%s'%(i,t),(q==i)&(p.band==b)
    if margins:
        for i in range(1,6):
            yield 'Q%d|all'%i,(q==i)&p.r
        for b,t in enumerate(L_NAMES):
            yield 'all|'+t,(p.band==b)&(q>=1)

def grouped(p,private,values,masks,show_H=True):
    x={k:values[k] for k in ('J','C-med-S0','N6-C-med','S-N6')}
    if show_H:x['H']=values['H']
    for k in ('CG(F0)','CG_S'):
        x['S-'+k]=values[k]-values['S']
    for k in ('N6','S','M1','M2','CG(F0)','CG_S'):
        for mode in ('raw','day'):
            x[k+'_'+mode]=np.asarray(private[k]['acted'],float)
    cells={}
    coverage={}
    for key,m in masks:
        cells[key]=dict(base=p.counts(m),metrics={})
        scope='margin' if 'all' in key else 'cell'
        for name,v in x.items():
            item=p.stat(v,m,name.endswith('_raw'),True,True)
            if name.endswith('_raw'):
                item['acted']=int(v[m].sum())
            cells[key]['metrics'][name]=item
            record=coverage.setdefault(scope,{}).setdefault(name,{})
            status=item['status']
            n,mask=record.get(status,(0,np.zeros(p.n,bool)))
            record[status]=(n+1,mask|(m&np.isfinite(v)))
    for report in coverage.values():
        for name,d in report.items():
            for status,(n,m) in d.items():
                d[status]=dict(cells=n,**p.counts(m))
    return dict(cells=cells,coverage=coverage)

def mean_cells(per):
    a,b,c=per.values()
    return {key:{name:st.mean_of_three([z['cells'][key]['metrics'][name] for z in (a,b,c)])
                 for name in item['metrics']} for key,item in a['cells'].items()}

def b1(p,a,b):
    ja,jb,ha,hb=a['J'],b['J'],a['H'],b['H']
    m=p.r & np.isfinite(ja) & np.isfinite(jb)
    q,detail=quant((ja+jb)/2,m)
    both=m & np.isfinite(ha)&np.isfinite(hb)
    ok=both & np.isfinite(p.speed)
    counts=p.counts(ok)
    adj=st.rank_residual_corr(ha[ok],hb[ok],[v[ok] for v in (ja,jb,p.L,p.speed)],['Ja','Jb','L','v0']) if ok.any() else dict(value=None,reason='empty')
    raw=st.spearman(ha[ok],hb[ok])
    if not st.shown(counts):
        raw=None
        adj.update(value=None,reason='counts only')
    dropped=Counter()
    weighted=[]
    for key,t in grid(p,q,False):
        k=t&both
        n=int(k.sum())
        r=st.spearman(ha[k],hb[k]) if n>=30 else None
        if r is None:
            why='under30' if n<30 else 'constant'
            dropped[why+'_cells']+=1
            dropped[why+'_windows']+=n
        else:
            weighted.append((n,r))
    n=sum(w for w,r in weighted)
    return dict(pair_support=counts,original_replaceable=int(p.r.sum()),pair_J=detail,
                exclusions_before_grid=int((p.r&~both).sum()),missing_speed=int((both&~ok).sum()),
                adjusted=adj,unadjusted=raw,grid_windows=n,grid_exclusions=dict(dropped),
                grid_weighted=math.fsum(w*r for w,r in weighted)/n if n else None,
                development='no corresponding development-history value')

def tables(sink):
    need(sink.complete)
    p=Support(sink)
    out=dict(annotation=TAG,history='B1/B3 derived from unadjusted development analyses',actual_J_note='按结果分层，仅作描述',
             L0_excluded=p.counts(~p.r),P_diff={},actual_J={},speed={},O10={},B1={},B2={},B3={})
    for s in day.SYSTEMS:
        v=dict(sink.data[s])
        for arm in ('CG(F0)','CG_S'):
            v[arm]=sink.cg[s][arm][:,0]
        a=sink.packages[s]['private']
        pd,J,H=a['P_diff'],v['J'],v['H']
        for key,x in [('P_diff',pd),('actual_J',J)]:
            q,meta=quant(x,p.r)
            if key=='P_diff':
                sealed=a['cells']
                need(np.array_equal(q,sealed['quintile']) and meta['status']==sealed['status'])
                need(meta['cuts']==(None if sealed['cuts'] is None else list(sealed['cuts'])))
                need(meta['excluded']==sealed['unavailable'])
                need([int(m.sum()) for _,m in grid(p,q,False)]==list(sealed['counts'].ravel()))
            out[key][s]=dict(**grouped(p,a,v,grid(p,q)),**meta)
        finite=np.isfinite(p.speed)
        masks=[(k,finite&(p.speed>=lo)&(p.speed<hi)) for k,lo,hi in st.V_BANDS]
        out['speed'][s]=dict(**grouped(p,a,v,masks,False),missing=p.counts(~finite))
        blind=p.r&np.isfinite(pd)
        ok=blind&np.isfinite(J)
        c=p.counts(ok)
        out['O10'][s]=dict(blind=p.counts(blind),paired=c,excluded_score=int((p.r&~blind).sum()),
            excluded_J=int((p.r&~np.isfinite(J)).sum()),excluded_after_blind=int((blind&~ok).sum()),
            value=st.spearman(pd[ok],J[ok]) if st.shown(c) else None)
        out['B2'][s]={}
        for k,x in [('J',J),('P_diff',pd)]:
            ok=p.r&np.isfinite(x)
            weights=st.support_weights(p,ok)
            for arm in ('N6','S'):
                act=a[arm]['acted'][ok]
                out['B2'][s][arm+'|'+k]=dict(**p.counts(ok),excluded=int((p.r&~ok).sum()),
                    positives=int(act.sum()),value=st.weighted_auc(x[ok],act,weights[ok]))
        out['B3'][s]={}
        for k,x in [('J',J),('L',p.L)]:
            ok=p.r&np.isfinite(H)&np.isfinite(x)
            out['B3'][s][k]=dict(**p.counts(ok),excluded=int((p.r&~ok).sum()),value=st.spearman(x[ok],H[ok]))
    for name in ('P_diff','actual_J','speed'):
        out[name]['average']=mean_cells(out[name])
    out['O10']['average']=st.mean_of_three(list(out['O10'].values()))
    for left,right in combinations(day.SYSTEMS,2):
        out['B1'][str(left)+'-'+str(right)]=b1(p,sink.data[left],sink.data[right])
    return out
