"""Standalone synthetic array-boundary checks. No production host or ledger."""
import sys
from pathlib import Path
from hashlib import sha256
import math, json
import numpy as np
import scipy
from scipy.stats import t
root = Path(__file__).resolve().parent
sys.path.insert(0,str(root.parents[1]))
from wf_k31_day_mt.secondary22 import secondary_r2 as s
if not __debug__:
    raise RuntimeError('assertions required')
day=s.day
seeds=day.SYSTEMS
meta=[]
for i in range(30):
    for j in range(1+i%3):
        meta.append(dict(key=f'{i}:{j}',day=f'd{i}',recording=f'r{i}',city=day.CITIES[i%5],
                         vehicle=f'v{i%6}',date=f't{i//6}',excess=1))
n=len(meta)
ix=np.arange(n)
valid=np.ones(n,bool)
valid[-1]=True
meta[2]['excess']=0
groups=[[k for k,row in enumerate(meta) if valid[k] and row['day']==f'd{i}'] for i in range(30)]
def source():
    a,b={},{}
    for k,seed in enumerate(seeds):
        pool=valid.copy()
        pool[1]=False
        x=(ix+2.)*(k+1)
        y=(ix%9+3.)*(3-k)
        x[2]=y[2]=0
        x[-1]=3.+k
        y[~pool]=np.nan
        a[seed]={'H':(x,y),'H_nat':(x+4,y+2),'pool':pool,'nonfinite_v0':0}
        b[seed]={}
        for j,m in enumerate(('pw','min6','fde')):
            b[seed][m]={'C-med':x*2+3,'N6':x+4,'S':x*.2+6,'H':x*(j+1)}
    return a,b

def digest(o):
    return sha256(json.dumps(o,default=lambda a:a.tolist(),sort_keys=True).encode()).hexdigest()

def daily(x):
    return np.array([np.nanmean(x[g]) for g in groups])

def one():
    a,b=source()
    before=digest([a,b,meta,valid])
    random=np.random.get_state()
    cov={'totals':dict(active_days=30,no_eval_days=213,requested=243,qualified=n,replaceable=n-1)}
    z=s.prepare(meta,valid,a,b,coverage=cov,v0=np.ones(n))
    assert len(z.series)==52
    common=z.series[0]
    other=common[:-1]
    bind=s.allocate(z.series+[common]*6+[other])
    assert len(bind)==2
    hashes=[b.bundle.sha256 for b in bind.values()]
    assert hashes==[q.bundle.sha256 for q in s.allocate([other]+z.series[::-1]).values()]
    out=z.finish(bind)
    assert out['counts']['valid']==n and out['counts']['no_valid_days']==213
    assert all(np.array_equal(x,y) for x,y in zip(random,np.random.get_state()))
    assert digest([a,b,meta,valid])==before
    json.dumps(out,allow_nan=False)
    H=out['a']['H']
    u=np.stack([daily(a[k]['H'][0]) for k in seeds])
    v=np.stack([daily(a[k]['H'][1]) for k in seeds])
    assert H[str(seeds[0])]['counts']['without_pool']==1
    assert math.isclose(H['mean_of_ratios']['point'],(v.mean(1)/u.mean(1)).mean())
    assert 'day' not in H['mean_of_ratios']
    assert not math.isclose(H['mean_of_ratios']['point'],H['daily_mean']['ratio']['point'])
    for k,t0,t1 in list(zip(map(str,seeds),u,v))+[('daily_mean',u.mean(0),v.mean(0))]:
        ratio=H[k]['ratio']
        th=t1.mean()/t0.mean()
        assert math.isclose(th,ratio['point'])
        assert math.isclose(H[k]['H_minus_H_prime_mm']['point'],(t0-t1).mean())
        assert ratio['day']['usable'] and ratio['cluster']['usable']
        assert ratio['day']['index_sha256']==bind[day.signature(common)].bundle.sha256
        # Independent matrix calculation of the three cluster corrections.
        x=((t1-th*t0)/t0.mean()).reshape(5,6)
        var=[len(q)/(len(q)-1)*np.sum(q**2)/900 for q in (x.sum(0),x.sum(1),x.ravel())]
        se=math.sqrt(var[0]+var[1]-var[2] if var[0]+var[1]>var[2] else max(var))
        assert math.isclose(ratio['cluster']['high'],th+t.ppf(.99375,4)*se)
        for j,m in enumerate(('pw','min6','fde')):
            for c,expect in [('N6-C-med',t0-1),('S-N6',.8*t0-2),('H',t0*(j+1))]:
                e=out['b'][m][c][k]
                assert math.isclose(e['point'],expect.mean())
                assert e['day']['usable'] and e['cluster']['usable']
    try:z.finish(bind)
    except day.IntegrityError:pass
    else:raise AssertionError('repeat')
    return dict(ratio_mean=H['mean_of_ratios']['point'],daily_ratio=H['daily_mean']['ratio']['point'],
                signatures=hashes, valid=int(valid.sum()),dual_effects=52)

def edge():
    a,b=source()
    r=a[seeds[0]]
    r['pool'][0]=False
    for k in ('H','H_nat'):r[k][1][0]=np.nan
    p=s.prepare(meta,valid,a,None)
    y=p.finish(s.allocate(p.series))['a']['H']
    assert y[str(seeds[0])]['counts']['days_without_pool']==1
    assert y[str(seeds[0])]['H_mm'] is not None and y['daily_mean']['ratio']['point'] is None
    assert y['mean_of_ratios']['point'] is None and y[str(seeds[1])]['ratio']['point'] is not None
    a,b=source()
    for k in seeds:a[k]['H'][0][:]=0
    p=s.prepare(meta,valid,a,None)
    y=p.finish(s.allocate(p.series))['a']['H']['daily_mean']
    assert y['ratio']['point'] is None and y['H_minus_H_prime_mm']['point']<0
    a,b=source()
    a[seeds[0]]['H'][1][1]=1
    p=s.prepare(meta,valid,a,b)
    assert p.result['a']['H'][str(seeds[0])]['error_info']['error']=='IntegrityError'
    assert len(p.series)==48
    try:s.prepare(meta,np.zeros(n,bool),a,b)
    except day.IntegrityError:pass
    else:raise AssertionError('post-score filter')
    p=s.prepare([],np.zeros(0,bool),{},None)
    assert not p.series and p.finish({})['b']['fde']['H']['daily_mean']['point'] is None
    a,b=source()
    b[seeds[0]]['fde']['S'][0]=np.nan
    speed=np.ones(n)
    speed[1]=np.nan
    for k in seeds:a[k]['nonfinite_v0']=1
    p=s.prepare(meta,valid,a,b,v0=speed)
    out=p.finish(s.allocate(p.series))
    assert out['a']['H'][str(seeds[0])]['counts']['nonfinite_v0']==1
    z=out['b']['fde']
    assert z['S-N6']['daily_mean']['point'] is None and z['S-N6'][str(seeds[1])]['point'] is not None
    assert z['N6-C-med']['daily_mean']['point'] is not None and z['H']['daily_mean']['point'] is not None
    assert out['b']['pw']['S-N6']['daily_mean']['point'] is not None
    flat=[day.Day(u['city'],u['day'],u['vehicle'],u['date'],1.) for u in [meta[g[0]] for g in groups]]
    bd=s.allocate([flat])
    z=s.effect(flat,bd)
    assert z['point']==1 and not z['day']['usable'] and not z['cluster']['usable']
    assert 'low' not in z['day']
    base=[day.Day(r.city,r.identity,r.vehicle,r.date,float(i==0)) for i,r in enumerate(flat)]
    z=s.effect(flat,bd,base)
    assert z['point']>0 and not z['day']['usable'] and z['day']['invalid_bootstrap_replicates']>0
    bad=flat.copy()
    bad[0]=day.Day('boston','wrong','v0','t0',1)
    try:s.effect(flat,{day.signature(flat):s.allocate([bad])[day.signature(bad)]})
    except day.IntegrityError:pass
    else:raise AssertionError('signature')
    return 'NA, integrity, common days, zero denominator, invalid draws, mismatch and one-use checked'

print(json.dumps(dict(synthetic=True,main=one(),edges=edge(),numpy=np.__version__,scipy=scipy.__version__,
                      python=sys.version.split()[0]),sort_keys=True,allow_nan=False))
