"""Signed 29N fields on the original 29O axis."""
from math import fsum, isfinite
from collections import defaultdict
import numpy as np
import join3 as j
S=j.SYSTEMS
def need(ok,label):
    if not ok: raise ValueError(label)
DEC=('x_N6_score','x_S_score','x_M2_score','x_CG_F0_score','x_CG_S_score')
MASK=('N6_acted','S_acted','x_M2_acted','CG_F0_acted','CG_S_acted')
ERROR=('top1_ade_mm','minade_mm','weighted_ade_mm','top1_endpoint_3s_mm')
def feature(windows,a):
    need(tuple(x['window_id'] for x in windows)==tuple(a['axis']),'F0-axis')
    n=len(windows)
    x=a['F0']
    need(x.shape==(n,36) and x.dtype==np.float64,'F0')
    need(all(np.shape(a[k])==(n,) for k in (*DEC,*MASK,'x_P_diff')),'column')
    if 'N6_1se' in a: need(np.shape(a['x_N6_1se_acted'])==(n,),'1se')
    speed=x[:,20].copy()
    need(not np.any(np.isfinite(speed)&(speed<0)),'speed')
    return speed

def svalue(x):
    return float(x) if isfinite(x) else None

def facts(a,i):
    return dict(F0=[svalue(v) for v in a['F0'][i]],x_P_diff=svalue(a['x_P_diff'][i]),
                **{name:svalue(a[name][i]) for name in DEC})

def shift_origin(a,i,P,pack):
    return a['C_med'][i] if pack=='formal' else P-(a['S0'][i]-a['C_med'][i])

def physical(meta,i):
    return j.action_key(meta['actions'][i]) if i else None

def arm(a,i,meta,k,values):
    flag={'S0':False,'C-med':True,'N6':a['N6_acted'][i],'S':a['S_acted'][i],
          'M1':a['N6_acted'][i],'M2':a['x_M2_acted'][i],'N6-1se':a['x_N6_1se_acted'][i] if 'N6_1se' in a else None,
          'n6u':np.isfinite(a['N6_step'][i]).all()}
    row=int(a['S_best'][i]) if k=='S' and flag['S'] else 0
    key=j.j2.CG_KEYS.get(k)
    extra={}
    if key is not None:
        flag[k]=a[key+'_acted'][i]
        extra['score']=svalue(a['x_'+key+'_score'][i])
    need(all(isfinite(x) for x in values),'arm-unavailable')
    return dict(acted=bool(flag[k]),key=physical(meta,row),**dict(zip(ERROR,values)),**extra)

def action_cell(meta,z,bounds,r):
    # Exclude the 64 mode values, time series, and per-frame errors.
    return {'key':j.action_key(meta['actions'][r]),'bound':bounds[r],
      **{k:svalue(z[idx,r]) for k,idx in zip(ERROR,(0,1,2,5))},
      'native_winner_ade_mm':svalue(z[3,r]),
      'calibrated_ade_mm':svalue(z[4,r]) if meta['actions'][r]['kind']=='R' else None}

def exact_action(rec):
    need(set(rec)=={'key','bound','native_winner_ade_mm','calibrated_ade_mm',*ERROR},'whitelist')
    need(set(rec['bound'])<=set((*ERROR[:3],'native_winner_ade_mm')),'radii')
    need(all(x is None or (type(x) in (float,int) and isfinite(x)) for x in
        [rec[k] for k in set(rec)-{'key','bound'}]+list(rec['bound'].values())),'scalar')
    return rec

def retain(meta,pred,y,z):
    bound=j.strict_radii(pred,y,z)
    return [exact_action(action_cell(meta,z,bound,r)) for r in range(len(meta['actions']))]

def level(windows,values,chosen):
    if not chosen or any(values[i] is None for i in chosen):return None
    days=defaultdict(lambda:defaultdict(list))
    for i in chosen:
        w=windows[i]
        days[w['vehicle_day']][w['recording']].append(float(values[i]))
    return j.mean([j.mean([j.mean(xs) for xs in rec.values()]) for rec in days.values()])

def support(windows,allowed,replace,by):
    good=[i for i,v in enumerate(allowed) if v]
    live=[i for i in good if replace[i]]
    common=[i for i in live if all(by[s][i] is not None and by[s][i]['draw'] is not None for s in S)]
    missing={str(s):sum(by[s][i] is not None and by[s][i]['draw'] is None for i in live) for s in S}
    broken={str(s):sum(by[s][i] is None for i in live) for s in S}
    # A failed supplemental computation cannot be reclassified as a smaller donor set.
    chosen=[] if any(broken.values()) else common
    def agg(data,ids):
        vals={str(s):level(windows,data[s],ids) for s in S}
        cross=[j.mean([data[s][i] for s in S]) if all(data[s][i] is not None for s in S)
               else None for i in range(len(windows))]
        vals['average']=level(windows,cross,ids)
        return vals
    def field(k):
        return {s:[None if rec is None else rec[k] for rec in by[s]] for s in S}
    ratios={}
    for k in ('H','H_nat','H_C','AM'):
        a,b=agg(field(k),chosen),agg(field(k+'_prime'),chosen)
        ratios[k]={s:dict(base=a[s],donor=b[s],ratio=b[s]/a[s] if a[s] is not None and a[s]>0
                             and b[s] is not None else None) for s in a}
    ceiling={k:agg(field(k),good) for k in ('H','H_nat','H_C')}
    return dict(all_count=len(good),eligible_swaps=len(live),missing_pool=missing,
        missing_record=broken,n_common=None if any(broken.values()) else len(common),ratios=ratios,full=ceiling)
