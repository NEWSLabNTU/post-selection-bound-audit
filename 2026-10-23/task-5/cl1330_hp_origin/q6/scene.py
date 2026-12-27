"""Proposed in-process hooks. No production provider or filesystem discovery."""
import hashlib
from math import fsum
import io
import os
from collections import defaultdict
import numpy as np

SYSTEMS = (20261006, 20261007, 20261008)
ARMS = ('S0','C-med','N6','S','S_2','S_3','S_5')
PURPOSE = '第二次接标签，用于多对象分析及事后单次换入场景分组分析及单次替换相对C-med和N6的正负部与逐窗事后二选一总体描述，逐窗逐臂平均误差另签留存'

def require(ok):
    if not ok:
        raise ValueError('offline contract refused')

def serialize(loss,n):
    require(set(loss)==set(SYSTEMS))
    arrays={}
    for s in SYSTEMS:
        require(set(loss[s])==set(ARMS))
        for a in ARMS:
            v=np.asarray(loss[s][a])
            require(v.shape==(n,) and v.dtype.kind=='f' and np.isfinite(v).all() and (v>=0).all())
            arrays[f'{a}_{s}']=v
    b=io.BytesIO()
    np.savez(b,**arrays)
    return b.getvalue()

def pair(point, band=None):
    d={'E':float(point),'G':-float(point)}
    if band is not None:
        lo,hi=map(float,band)
        require(np.isfinite([lo,hi]).all() and lo<=hi)
        d.update(E_interval=[lo,hi],G_interval=[-hi,-lo])
    return d

def paired(cells, strata, replicates=10000):
    """One schedule across bins and columns, including the within-window mean."""
    rng=np.random.Generator(np.random.PCG64(20261021))
    indices={}
    for city in sorted(strata):
        n=len(strata[city])
        indices[city]=rng.integers(0,n,size=(replicates,n),dtype=np.int32)
    total=np.zeros((replicates,)+next(iter(cells.values())).shape[1:])
    counts=np.zeros_like(total)
    for city in sorted(strata):
        for j,day in enumerate(sorted(strata[city])):
            mat=cells[day]
            ii=np.where(indices[city]==j)[0]
            picks=rng.integers(0,len(mat),size=(len(ii),len(mat)),dtype=np.int32)
            v=mat[picks]
            cnt=np.isfinite(v).sum(axis=1)
            np.add.at(total,ii,np.nansum(v,axis=1)/np.maximum(cnt,1))
            np.add.at(counts,ii,cnt>0)
    return np.divide(total,counts,out=np.full_like(total,np.nan),where=counts>0)

def mean_rows(x):
    """Scalar or per-system fsum mean of a nonempty ordered support."""
    x=np.asarray(x,dtype=float)
    require(len(x)>0)
    if x.ndim==1:
        return fsum(x)/len(x)
    return np.array([fsum(col)/len(x) for col in x.T])

def hierarchical(rows,values,mask):
    daily={}
    for day in sorted(rows):
        means=[]
        for rec in sorted(rows[day]):
            ix=[i for i in rows[day][rec] if mask[i]]
            if ix:
                means.append(mean_rows(values[ix]))
        if means:
            daily[day]=mean_rows(means)
    return mean_rows(list(daily.values())),daily

def summarize(pop,binding,loss,stats,primary,*,registered):
    keys,g=binding
    require(tuple(pop.keys)==keys and pop.n==len(g))
    E=np.stack([loss[s]['S']-loss[s]['N6'] for s in SYSTEMS],axis=1)
    L,V=pop.L,pop.v0
    require(E.shape==(pop.n,3) and np.isfinite(E).all() and (E[L==0]==0).all())
    require((L>=0).all() and np.isfinite(V).all())
    rows=defaultdict(lambda:defaultdict(list))
    cities={}
    require(len(pop.vday)==len(pop.recording)==len(pop.city)==pop.n)
    for i,(day,rec,city) in enumerate(zip(pop.vday,pop.recording,pop.city)):
        require(cities.setdefault(day,city)==city)
        rows[day][rec].append(i)
    require(sum(len(ix) for rs in rows.values() for ix in rs.values())==pop.n)
    strata=defaultdict(list)
    streams=np.column_stack((E,[fsum(v)/len(SYSTEMS) for v in E]))
    cells={}
    for d,rs in rows.items():
        strata[cities[d]].append(d)
        cells[d]=np.full((len(rs),3,streams.shape[1]),np.nan)
        for r,rec in enumerate(sorted(rs)):
            for k in range(3):
                ix=[i for i in rs[rec] if g[i]==k]
                if ix:
                    cells[d][r,k]=mean_rows(streams[ix])
    def shown(mask):
        return int(mask.sum())>=stats.SHOW_W and len({pop.vday[i] for i in np.flatnonzero(mask)})>=stats.SHOW_D
    masks=[g==k for k in range(3)]
    full=np.ones(pop.n,bool)
    coverage=[dict(windows=int(z.sum()),days=len(set(np.asarray(pop.vday)[z])),
                   recordings=len(set(np.asarray(pop.recording)[z]))) for z in masks]
    out={'units':'mm','all':hierarchical(rows,streams,full)[0].tolist(),'bins':[],
         'columns':[*SYSTEMS,'mean'],'coverage':coverage}
    # Keep the full-support identities internal, including when display is blocked.
    contributions=[hierarchical(rows,streams*z[:,None],full)[0] for z in masks]
    for j,system in enumerate((*SYSTEMS,'average')):
        overall=out['all'][j]
        require(abs(fsum(c[j] for c in contributions)-overall)<=1e-9)
        require(abs(overall+registered['S-N6'][str(system)]['point'])<=1e-9)
    def sparse(z):
        return z.any() and not shown(z)
    # Main E is already public. Even masses inferred from counts in equal-weight
    # populations would allow a missing contribution to be reconstructed.
    if any(not shown(z) or sparse(z&(L>0)) or sparse(z&(L==0)) for z in masks):
        return {'coverage':coverage}
    suppress=set()
    D=paired(cells,strata)
    def estimates(pt,boot):
        result=[]
        for p,draws in zip(pt,boot.T):
            interval=None if not np.isfinite(draws).all() else np.quantile(draws,[.00625,.99375],method='linear')
            result.append(pair(p,interval))
        return result
    pts=[]
    dayvalues=[]
    for k,mask in enumerate(masks):
        point,by_day=hierarchical(rows,E,mask)
        scalar,_=hierarchical(rows,streams[:,-1],mask)
        pts.append(np.append(point,scalar))
        dayvalues.append(by_day)
        p=hierarchical(rows,L>0,mask)[0]
        entry=dict(p=p,conditional=(pts[k]/p).tolist() if p and shown(mask&(L>0)) else None,
                   paired=estimates(pts[k],D[:,k]),primary=primary(dayvalues[k]),
                   original_mass=hierarchical(rows,mask,full)[0],
                   contribution=contributions[k].tolist())
        for name,vec,bands in [('L',L,stats.L_BANDS),('speed',V,stats.V_BANDS)]:
            bins=[(vec>=a)&((vec<=b) if name=='L' else (vec<b)) for _,a,b in bands]
            if name=='L':
                bins.insert(0,L==0)
            if any(sparse(mask&z) for z in bins):
                suppress.add(name)
            entry[name]=[hierarchical(rows,z,mask)[0] if shown(mask&z) else None for z in bins]
        entry['original_weight_mean']=(np.array(entry['contribution'])/entry['original_mass']).tolist()
        out['bins'].append(entry)
    if out['bins'][0] and out['bins'][2]:
        out['high_low']=estimates(pts[2]-pts[0],D[:,2]-D[:,0])
        common=sorted(dayvalues[2].keys() & dayvalues[0].keys())
        same=np.isin(pop.vday,common)
        if shown(same&masks[0]) and shown(same&masks[2]):
            out['common_day']=primary({d:dayvalues[2][d]-dayvalues[0][d] for d in common})
    # Remove the entire affected composition across bins, never its last cell alone.
    for entry in out['bins']:
        for field in suppress:
            entry.pop(field)
    return out

def primary_adapter(tab,m,pop):
    # Give each included day its own constant E. Equal recording/window
    # averaging leaves it invariant, including paired common-day differences.
    def primary(values):
        local=m.W.Tables(pop,m)
        local.win=[r for r in tab.win if r['vehicle_day'] in values]
        grouped={}
        for j,s in enumerate(SYSTEMS):
            errors={r['key']:{'b':float(values[r['vehicle_day']][j]),'t':0.} for r in local.win}
            grouped[s]=m.PA.daily({'windows':local.win,'unavailable':set()},errors,'S-N6')
        grouped['average']=m.DB.shared_mean([grouped[s] for s in SYSTEMS])
        entries=local.bands({'E':grouped})['E']
        expected=mean_rows(list(values.values()))
        out=[]
        for s,pt in zip((*SYSTEMS,'average'),[*expected,mean_rows(expected)]):
            entry=entries[str(s)]
            require(abs(entry['point']-pt)<=1e-9)
            bands={}
            for k in ('day','cluster'):
                band=entry[k]
                bands[k]=dict(pair(entry['point'],(band['low'],band['high']) if band['usable'] else None),
                              usable=band['usable'],reasons=band['reasons'])
            out.append(bands)
        return out
    return primary

