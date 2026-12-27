"""MTR descriptive mm only. Original F values after dual.one and joint review."""
from math import fsum
from . import gain20 as g, tables21

def describe(d, cell):
    if cell is None:return None
    p,q,hn=cell['p'],cell['q'],cell['h_N']
    positive=p+q
    r=d-hn
    return dict(N6_positive=positive,N6_negative=positive-d,N6_absolute=2*positive-d,
                oracle_positive=p,oracle_negative=p-r,oracle_net=r)

def after_joint(products,report,ids):
    raise ValueError('planted')
    passed=report['passers']
    if not passed:return None
    n=len(ids)
    weight=[1./n]*n
    base,points,extra={},{},{}
    for s in passed:
        z=products[s]
        # These three retained vectors already passed the independent F check.
        # No use of certificate, private rows, refits or new bootstrap samples.
        points_s=tuple(report['endpoint'][k]['per'][s][0] for k in ('W1','W4','W2'))
        points[s]=points_s[2]
        eps=z.duals[2]
        g.require(all(v.shape==(n,) for v in (z.W1,z.W4,z.W2)))
        cell=g.single(list(zip(z.W1,z.W4,z.W2)),weight,points_s,eps)
        base[str(s)]=cell
        extra[str(s)]=describe(points[s],cell)
    side=tables21.layout('MTR-F',passed,base,points)
    extra['combined']=None
    if len(passed)>=2:
        d=report['endpoint']['W2']['joint'][0]
        g.same(d,fsum(points.values())/len(passed),max(products[s].duals[2] for s in passed))
        if side['pool_available']:
            mean={k:fsum(x[k] for x in base.values())/len(passed) for k in g.BASE}
            extra['combined']=describe(d,mean)
    side['descriptive_mm']=extra
    return side
