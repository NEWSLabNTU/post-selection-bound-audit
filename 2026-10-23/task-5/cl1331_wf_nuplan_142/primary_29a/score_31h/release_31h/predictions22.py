"""Postprocessing only of accepted, unrounded Registered.finish aggregate in memory.
No reader, label callback, selection, filtering, display-permission change, CI or publisher.
The parent authenticates the one ordered host result before use; JSON reimports excluded.
"""
from fractions import Fraction
from math import isfinite
from numbers import Real

SEEDS=(20261006,20261007,20261008)
COUNTS=('windows','recordings','days')


def finite(v):
    return isinstance(v,Real) and not isinstance(v,bool) and isfinite(v)


def exact(v):
    # Compare the full precision delivered point, not a rounded display string.
    return Fraction.from_float(float(v))


def point(tables,name):
    arm=tables[name]
    for k in (*map(str,SEEDS),'average'):
        e=arm[k]
        if e['status']!='defined' or e['integrity_error'] or not finite(e['point']):
            return None
    return exact(arm['average']['point'])


def contrast(x):
    if any(v is None for v in x):
        return {'hit':None,'why':'required common-support point unavailable'}
    return {'hit':sum(x)>0,'why':None}


def ratio(cell):
    # Within a positive L member, fullpass.py:81-88 makes finite H a subset
    # of finite J. Equal cardinality thus proves identical support in this host.
    h,j=[cell['metrics'][k] for k in ('H','J')]
    for v in (h,j):
        if v['status']!='shown' or v['windows']<30 or v['days']<5:
            return None,'not displayed'
        if not finite(v['value']):
            return None,'nonfinite'
    if any(h[k]!=j[k] for k in COUNTS):
        return None,'different support'
    if j['value']<=0 or h['value']<0:
        return None,'nonpositive denominator or invalid gain'
    return exact(h['value'])/exact(j['value']),None


def check(result):
    """Pure in-process check for the four recorded predictions, no new scientific claim."""
    t=result['bands']['tables']
    vs=point(t,'S-C-med')
    gs=point(t,'S-W-S-recording')
    gn=point(t,'N6-W-N6-recording')
    w2=point(t,'S-N6')
    minus_gs=-gs if gs is not None else None
    # W2 = V_S - V_N. D_S - D_N = W2 + G_N - G_S.
    ds=contrast([vs,minus_gs])
    order=contrast([w2,gn,minus_gs])
    strata=result['strata']['P_diff']
    wins=compared=0
    margins=[]
    reasons=[]
    for seed in SEEDS:
        cells=strata[seed]['cells']
        qmeans=[]
        for i in range(1,6):
            q='Q%d|'%i
            low,high,margin=[ratio(cells[q+suffix]) for suffix in ('1-19','45+','all')]
            for name,(value,why) in zip(('1-19','45+','all'),(low,high,margin)):
                if value is None:
                    reasons.append((seed,q+name,why))
            if low[0] is not None and high[0] is not None:
                compared+=1
                wins+=int(high[0]>low[0])
            qmeans.append(margin[0])
        if None in qmeans:
            margins.append(None)
        else:
            mean=sum(qmeans)/5
            margins.append(all(3*mean<=4*x<=5*mean for x in qmeans))
    return dict(recording_S_positive=ds,recording_N6_below_S=order,
                high_L=dict(wins=wins,comparable=compared,planned=15,
                            hit=(wins>=13 if compared==15 else None)),
                within_25=dict(per_seed=margins,hit=None if None in margins else all(margins)),
                missing_cells=reasons)
