"""Check physical donor supports and the order of aggregation from the same authorized parts."""
import numpy as np
from .fixed19 import check,same

def verify(row,x,band,bad):
    pt=float(x[0]) if np.isfinite(x[0]) else None
    if pt is None: check(row['point'] is None)
    else: same(row['point'],pt)
    count=int((~np.isfinite(x[1:])).sum())
    check(row[bad]==count)
    if count: check(row[band] is None)
    else: same(row[band],np.quantile(x[1:],[.025,.975]))

def seed_ratios(main,p,parts):
    rows=p['scenes']
    n=len(rows)
    donor=np.asarray([len(row['donor_indices']) for row in rows])
    check(set(donor.tolist())<={0,20})
    all_keys={a+'_'+b for a in ('native','swap') for b in ('rot','sign','donor')}
    check(set(p['placebos'])==all_keys)
    expect={'H_over_E','Hcomb_over_E'}
    rng=np.random.Generator(np.random.PCG64(main.common.MATRIX_SEED))
    counts=[int((donor>0).sum())]
    for _ in range(200):
        ix=rng.integers(0,n,size=(100,n))
        counts.extend((donor[ix]>0).sum(1).tolist())
    for name,row in p['placebos'].items():
        u=counts[0] if name.endswith('_donor') else n
        check(row['support']==[u,n] and row['empty_pool']==n-u)
        if min(u,n)>main.common.SUPPRESS_AT: expect.add(name)
        else: check(row['state']=='suppressed')
    check(set(parts)==expect)
    out={}
    for name,z in parts.items():
        size=2001 if name.endswith('_over_E') else 20001
        check(z.shape==(size,4))
        sx,nx,sy,ny=z.T
        check(np.isfinite(z).all() and np.all(ny==n))
        if name.endswith('_donor'):check(np.array_equal(nx,counts))
        else: check(np.all(nx==n))
        live=(nx>0)&(sy!=0)
        vals=np.full(size,np.nan)
        vals[live]=(sx[live]/nx[live])/(sy[live]/ny[live])
        if name in all_keys:
            verify(p['placebos'][name],vals,'interval','undefined_draws')
        out[name]=vals
    return out

def check_pool(ratios,good,summary):
    if len(good)<2:
        check('mean_of_ratios' not in summary)
        return
    joint=summary['mean_of_ratios']
    check(set(joint)==set.union(*(set(ratios[s]) for s in good)))
    for name,row in joint.items():
        if any(name not in ratios[s] for s in good):
            check(row['state']=='incomplete')
            continue
        # Seed means of each paired ratio, never a pooled denominator.
        series=sum(ratios[s][name] for s in good)/len(good)
        verify(row,series,'band','undefined')
