"""MTR 29N synthetic extensions. No data files or live entry."""
from pathlib import Path
import hashlib, importlib.util, sys
from math import fsum, isfinite
from collections import defaultdict
import numpy as np

D=Path(__file__).resolve().parent
M=D.parent
T=M.parents[3-1]
def need(ok,label):
    if not ok: raise ValueError(label)

def local(name,path,want):
    need(hashlib.sha256(path.read_bytes()).hexdigest()==want,'software-'+name)
    spec=importlib.util.spec_from_file_location(name,path)
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

j=local('join3',M/'join3.py','2a5e1e082a8d8d2ce0b0584e3b572938d4297af0bbb97959066b2afccb6487a9')
wf=local('wf20',T/'cl1331_wf_nuplan_142/pc_join_1226/three_join.py','4b69b0cfbbcc6bb1247853e83fbe1ff589d9f7ecc30571c47cb06bc8817741f0')
core=local('cl240_core',T/'wayformer_posttraining_ports/policy31/cl1206_7b/fit241/code/frozen/cl259/cl240_core.py','bcc8709adcda5cc2c3fe98326764340e065ba5968338b49ff849cf50bf54eb0e')
S=j.SYSTEMS
need(tuple(S)==wf.SEEDS,'seeds')
DEC=('x_N6_score','x_S_score','x_M2_score')
MASK=('N6_acted','S_acted','x_M2_acted')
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

def compare(lhs,rhs,why):
    need(lhs==rhs,why)

def pools(windows,speed,valid,ade,seed):
    """Full-axis rank and original WF active-subset remapping, checked independently."""
    keys=[w['window_id'] for w in windows]
    days=[w['vehicle_day'] for w in windows]
    n=len(keys)
    need(len(set(keys))==n==len(speed)==len(valid)==len(ade),'axis')
    order=sorted(range(n),key=lambda i:keys[i].encode())
    rank={i:k for k,i in enumerate(order)}
    active=[i for i in range(n) if valid[i] and isfinite(speed[i]) and speed[i]>=0]
    tiers={i:int(speed[i]>=.5)+int(speed[i]>=5) for i in active}
    base=core.donor_pools([core.speed_tier(speed[i]) for i in active],
             [days[i] for i in active],np.asarray(ade)[active],[keys[i] for i in active]) if active else []
    drawn=j.donor_draws(windows,speed,valid,ade,seed)
    out=[() for _ in range(n)]
    for idx,i in enumerate(active):
        cand=[k for k in active if tiers[k]==tiers[i] and days[k]!=days[i] and ade[k]>0]
        a=sorted(cand+[i],key=lambda k:(ade[k],keys[k].encode()))
        r=a.index(i)
        near=tuple(a[k] for d in range(1,len(a)) for k in (r-d,r+d) if 0<=k<len(a))[:20]
        pool=np.array([active[k] for k in base[idx]],dtype=np.int64)
        compare(near,tuple(pool),'pool')
        exp=tuple(map(int,wf._draw(S.index(seed),rank[i],pool))) if len(pool) else None
        compare(drawn[i],exp,'draw')
        out[i]=near
    need(all(drawn[i] is None for i in set(order)-set(active)),'masked')
    return tuple(out),drawn

def svalue(x):
    return float(x) if isfinite(x) else None

def facts(a,i):
    return dict(F0=[svalue(v) for v in a['F0'][i]],x_P_diff=svalue(a['x_P_diff'][i]),
                **{name:svalue(a[name][i]) for name in DEC})

def shift_origin(a,i,P,pack):
    return a['C_med'][i] if pack=='formal' else P-(a['S0'][i]-a['C_med'][i])

def physical(meta,i):
    return j.action_key(meta['actions'][i]) if i else None

def arm(pred,a,i,y,meta,k):
    flag={'S0':False,'C-med':True,'N6':a['N6_acted'][i],'S':a['S_acted'][i],
          'M1':a['N6_acted'][i],'M2':a['x_M2_acted'][i],'N6-1se':a['x_N6_1se_acted'][i] if 'N6_1se' in a else None,
          'n6u':np.isfinite(a['N6_step'][i]).all()}
    z=j.arm_metrics(pred,a,i,y,k)
    need(z is not None,'arm-unavailable')
    return dict(acted=bool(flag[k]),key=physical(meta,z['row']),**{x:z[x] for x in ERROR})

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

