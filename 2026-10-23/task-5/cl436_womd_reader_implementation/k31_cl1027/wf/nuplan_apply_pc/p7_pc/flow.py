"""Synthetic only, same ref22 and audit22 callback, no label source."""
from pathlib import Path
import sys, math, json, hashlib
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
from p7 import P7,SEEDS,POL,R
audit=root.parents[4]/'wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/wf_k31_day_mt/audit22'
src=(audit/'integration.py').read_bytes()
assert hashlib.sha256(src).hexdigest()=='9cbc8c0b3317ff2ac05420e600ed7383618afd2a6b498b582482c7d176c05311'
assert hashlib.sha256((audit/'fullpass.py').read_bytes()).hexdigest()=='35461ddadad1ff9584cd2fac3a78b431abc15e6341e8965402d8a0577ea80b9b'
# Reuse only the mock producer and Registered constructor.
__file__=str(audit/'integration.py')
exec(compile(src.split(b'ok=create(metrics,raw)')[0],__file__,'exec'))
p7=P7(packages,x.adapter)
def together(s,i,key,m,why):
    metrics(s,i,key,m,why)
    p7(s,i,key,m,why)
sink=create(together,raw)
for i,r in enumerate(rows):
    pred={s:l.read_predictions(l.windows[i]) for s,l in x.ls.items()}
    y=np.full((30,2),i/1000.)
    mask=np.ones(30,bool)
    sink.push(r['key'],pred,y,True,mask30=mask)
z=sink.finish()
o=p7.finish(coverage=z['coverage'])
x.reject(p7.finish)
assert all(n==10952 for n in count.values()) and len(calls)==101
assert set(o['policies'])==set(POL)|{R}
def at(k,s):return o['policies'][k]['per_system'][str(s)]['statistics']
for k in POL+(R,):
    for s in SEEDS:
        t=at(k,s)
        assert not t['all.U']['band']['usable']
        if k==R:
            assert not {'all.regret','acted.min','rate.day'}&set(t)
            continue
        assert ('B11.spearman' in t)==(k in ('H_cv','G_direct'))
        h='Hdel' if k=='P_del' else 'H'
        assert math.isclose(t['all.oracle']['value'],math.fsum(sink.data[s][h])/101,abs_tol=1e-12)
        if k in ('P_del','G_direct'):
            assert 'band' not in o['policies'][k]['mean_of_systems']['MSE.prediction']
        if k=='P_del':
            assert 'all.F_excess' not in t
            assert math.isclose(t['all.U']['value'],z['bands']['tables']['theta1'][str(s)]['point'],abs_tol=1e-10)
        if k=='G_direct':
            for comp,th in [('F_excess','theta3'),('F','theta4')]:
                assert math.isclose(t['all.'+comp]['value'],z['bands']['tables'][th][str(s)]['point'],abs_tol=1e-10)
assert at('P_del',SEEDS[-1])['all.U']['value']==0. and at('P_del',SEEDS[-1])['acted.min']['value'] is None
assert at('G_direct_forced',SEEDS[-1])['rate.raw']['value']>0.
print('PASS synthetic Registered to P7 3 x 101 original stream, rows 10952 each, 5 arms + R_swap, theta1/3/4, H/Hdel, day missing stratum, spent')
print('synthetic aggregate SHA',hashlib.sha256(json.dumps(o,sort_keys=True,allow_nan=False).encode()).hexdigest())
