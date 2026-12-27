"""PC-only assertions on substitutes. No production host, source or output."""
import sys
from pathlib import Path
from math import fsum
from hashlib import sha256
from unittest.mock import patch
import json
import numpy as np

root = Path(__file__).resolve().parent
sys.path.insert(0,str(root.parents[1]))
from wf_k31_day_mt.cosine22 import bands as m
if not __debug__:
    raise RuntimeError('assertions required')


def digest(ds):
    return {sig:tuple(sha256(x.tobytes()).hexdigest() for x in e.bundle.indices.values())
            for sig,e in ds.items()}


def test():
    day=m.day
    meta=[dict(key=str(i),city=day.CITIES[i%5],day=f'd{i:02}',recording=f'r{i:02}',
               vehicle=f'v{i%7}',date=f't{i//7}') for i in range(50)]
    n=len(meta)
    keep=np.ones(n,bool)
    i=np.arange(n)
    g=-2.0-(i%11)**2/10
    h=5.0+(i%3)
    G=m.daily(meta,g,keep)
    H=m.daily(meta,h,keep)
    old=m.v2.allocate([G.rows,H.rows])
    original=digest(old)
    old_repr=repr(day.signature(G.rows))
    # Two genuinely new signatures, one sorting before the full roster.
    short=m.daily(meta,g,i!=49)
    other=m.daily(meta,g,i!=4)
    assert repr(day.signature(short.rows))<old_repr
    no_city=m.daily(meta,g,i%5!=0)
    singleton=m.daily(meta,g,(i%5!=0)|(i==0))
    missing=m.daily(meta,g,~keep)
    # Same counts by city do not identify a day bundle.
    assert len(short.rows)==len(other.rows) and day.signature(short.rows)!=day.signature(other.rows)
    expected=m.v2.allocate([other.rows,short.rows,no_city.rows,singleton.rows])
    state=np.random.get_state()
    bindings=m.bind(old,[G,H,short,short,other.rows,no_city,missing,singleton])
    after=np.random.get_state()
    assert state[0]==after[0] and np.array_equal(state[1],after[1]) and state[2:]==after[2:]
    assert digest(bindings)=={**original,**digest(expected)}
    assert all(bindings[k] is old[k] for k in old)
    assert len(bindings)==5 and len(old)==1
    # Insertion into the old allocation would have changed the old stream.
    assert m.v2.allocate([short.rows,G.rows])[day.signature(G.rows)].bundle.sha256!=old[day.signature(G.rows)].bundle.sha256
    z=m.effect(G,bindings,H,required=H)
    assert z['point']==fsum(g)/fsum(h)<0 and z['day']['usable'] and z['cluster']['usable']
    ref=m.v2.effect(G.rows,old,H.rows)
    for arm in ('day','cluster'):
        for k in ('low','high','se'):
            assert abs(ref[arm][k]-z[arm][k])<1e-12
    assert z['cluster']['df']==6 and z['support']['B']==dict(windows=n,recordings=n,days=n)
    assert digest(old)==original
    # No donor for one day. Conditional support vs full-day estimands.
    assert m.effect(short,bindings,required=H)['reason']=='missing required day'
    assert m.effect(short,bindings,H)['reason']=='missing required day'
    assert m.effect(m.subtract(H,short),bindings)['reason']=='missing required day'
    assert m.effect(short,bindings)['point'] is not None
    assert m.effect(missing,bindings)['reason']=='no support'
    assert m.effect(no_city,bindings)['cluster']['usable'] and not m.effect(no_city,bindings)['day']['usable']
    assert not m.effect(singleton,bindings)['day']['usable']
    assert m.effect(m.merge3([G,G,None]),bindings)['reason']=='missing seed'
    assert m.effect(m.merge3([G,short,G]),bindings)['reason']=='missing required day'
    pooled=m.merge3([G,H,H])
    assert abs(m.effect(pooled,bindings,bands=False)['point']-(fsum(g)+2*fsum(h))/(3*n))<1e-14
    # Two recordings on one day must receive equal weight, even if one has two windows.
    many=meta+[dict(meta[0],key='51'),dict(meta[0],key='52',recording='second')]
    multi=m.daily(many,list(g)+[4.,10.],np.ones(n+2,bool))
    assert multi.counts==dict(windows=52,recordings=51,days=50)
    assert multi.rows[0].value==((g[0]+4)/2+10)/2
    assert m.effect(multi,bindings,H)['day']['usable']
    reversed_G=m.daily(meta[::-1],g[::-1],keep)
    assert m.effect(reversed_G,bindings,H,required=H)==z
    # Zero denominators invalidate ratios alone. Signed contributions are retained.
    zero=m.daily(meta,np.zeros(n),keep)
    assert m.effect(G,bindings,zero)['reason']=='zero denominator'
    assert m.effect(G,bindings)['point']<0
    assert m.effect(m.subtract(zero,G),bindings)['point']==-fsum(g)/n
    flat=m.effect(zero,bindings)
    assert flat['point']==0 and not flat['day']['usable'] and not flat['cluster']['usable']
    assert flat['cluster']['fallback']
    sparse=m.daily(meta,(i==1).astype(float),keep)
    bad_draw=m.effect(G,bindings,sparse)
    assert bad_draw['point']==fsum(g) and not bad_draw['day']['usable']
    assert 0<bad_draw['day']['invalid_bootstrap_replicates']<10000
    assert bad_draw['cluster']['usable']
    invalid=m.daily(meta,np.where(i==3,np.nan,g),keep)
    assert 'nonfinite' in m.effect(invalid,bindings)['reason']
    assert m.daily(meta,np.where(i==3,np.nan,g),i!=3).reason is None
    # A failed band must not invalidate either the point or the other band.
    with patch.object(m.stat,'analyze_effect',side_effect=ArithmeticError):
        a=m.effect(G,bindings,H)
    assert a['point']==z['point'] and a['cluster']==z['cluster'] and not a['day']['usable']
    with patch.object(m.v2,'cluster',side_effect=ArithmeticError):
        a=m.effect(G,bindings,H)
    assert a['point']==z['point'] and a['day']==z['day'] and not a['cluster']['usable']
    with patch.object(m.stat,'analyze_effect',side_effect=AssertionError),patch.object(m.v2,'cluster',side_effect=AssertionError):
        a=m.effect(G,None,H,bands=False)
        assert a['point']==z['point'] and a['day']['reasons']==a['cluster']['reasons']==['point only']
    one=m.daily([dict(r,vehicle='only') for r in meta],g,keep)
    a=m.effect(one,bindings)
    assert a['point']<0 and a['day']['usable'] and not a['cluster']['usable']
    try:
        m.effect(one,bindings,H)
    except day.IntegrityError:
        pass
    else:
        raise AssertionError('identity conflict')
    # Full n contribution and conditional n are distinct.
    group=i%3==0
    b=m.daily(meta,np.where(group,g,0.),keep)
    c=m.daily(meta,g,group)
    assert m.effect(b,bindings,bands=False)['point']==fsum(g[group])/n
    assert m.effect(c,bindings,bands=False)['point']==fsum(g[group])/group.sum()
    assert digest(old)==original
    print(json.dumps(dict(synthetic=True,ok=True,old=len(old),added=len(bindings)-len(old),
         index=z['day']['index_sha256'],ratio=z['point'],df=z['cluster']['df'],
         invalid_draws=bad_draw['day']['invalid_bootstrap_replicates'],
         checks=['old_stream','sorted_difference','signed','paired_ratio','conditional','zero_extension',
                 'multi_recording','missing_day','empty_support','missing_seed','invalid_day',
                 'singleton','absent_city','zero_denominator','degenerate','one_cluster',
                 'band_isolation','point_only','identity']),sort_keys=True,allow_nan=False))


if __name__=='__main__':
    test()
