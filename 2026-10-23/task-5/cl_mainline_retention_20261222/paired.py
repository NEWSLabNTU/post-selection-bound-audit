"""Non-production numeric example. Every row below is invented. No host, label or raw record."""
import hashlib, importlib.util, math, sys
from pathlib import Path
import numpy as np
import scipy
from scipy.stats import t
pins={911: ('wayformer_posttraining_ports\\policy31\\cl1206_7b\\cl1330\\wf_k31_day_mt\\r2\\stat_inference.py', 'f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df'), 912: ('cl999_heldout_protected_build_prep\\exec_glue\\cl999g\\s04\\code\\join_stats.py', 'fce6020c672465f8592692543daaf175ab4d70bf2c1931b377fd9a768845f8f1')}
def module(n):
    rel,h=pins[n]
    path=Path(__file__).resolve().parents[1]/rel
    assert hashlib.sha256(path.read_bytes()).hexdigest()==h
    name='demo_stat_'+str(n)
    spec=importlib.util.spec_from_file_location(name,path)
    mod=importlib.util.module_from_spec(spec);sys.modules[name]=mod
    spec.loader.exec_module(mod)
    return mod
day=module(911);cl=module(912)
cities=day.EXPECTED_CITIES
# One common support, 5 strata, 10 invented vehicles x 10 dates.
def test(B,G):
    rows=[dict(city=cities[(i//10)%5], vehicle_day='toy%03d'%i,B=float(b),D=float(g)) for i,(b,g) in enumerate(zip(B,G))]
    days=day.analyze_effect(rows,expected_cities=cities,seed=20261021,replicates=10000)
    groups=[(i//10,i%10,r['vehicle_day'],r['B'],r['D']) for i,r in enumerate(rows)]
    cluster=cl.ratio_cluster_band(groups,lambda df:float(t.ppf(.99375,df)))
    return days,cluster
print('Toy example ONLY, 5 strata x 20 days, no actual study values.',sys.version.split()[0],np.__version__,scipy.__version__)
i=np.arange(100)
B=(4+i%11).astype(float)
a=.5*B+2*np.sin(.5*i);b=.25*B-1.9*np.sin(.5*i)+.05*(i%10-4)
B[0],a[0],b[0]=0.,-1.,0.
assert (a<=B).all() and (b<=B).all()
results=[];hashes=set()
print('incoming/paired point day_low day_high cluster_low cluster_high')
for k,g in enumerate([a,b,(a+b)*.5]):
    d,c=test(B,g)
    assert d['usable'] and c['usable']
    assert abs(d['theta_hat']-sum(g)/sum(B))<1e-12 and abs(d['theta_hat']-c['theta'])<1e-12
    hashes.add(d['bootstrap_index_sha256'])
    r=np.array([d['theta_hat'],d['ci_low'],d['ci_high'],c['low'],c['high']])
    results.append(r)
    print(k,*['%.9f'%x for x in r])
assert len(hashes)==1
wrong=np.mean(results[:2],axis=0)
assert abs(wrong[0]-results[2][0])<1e-12 and np.all(np.abs(wrong[1:]-results[2][1:])>.01)
print('invalid mean of endpoints',*['%.9f'%x for x in wrong[1:]])
for title,b0,g0 in [('zero denominator',B*0,B*0),('constant',B,B*.5)]:
    d,c=test(b0,g0)
    assert not d['usable'] and not c['usable']
    if title=='constant':assert d['theta_hat']==c['theta']==.5
    print(title,'day and cluster both unavailable')
print('Repeated two-sided paired calculation with same bundle ID, no endpoint averaging. Not production acceptance.')
