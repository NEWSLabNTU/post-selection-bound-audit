"""PC synthetic only. Exercise an unmodified registered fixture including the 101-key host."""
import sys,hashlib,runpy,copy,math,json
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[3]
audit=T/'wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/wf_k31_day_mt/audit22'
sys.path.insert(0,str(D))
import predictions22 as p
assert not sys.flags.optimize
def h(f):return hashlib.sha256(f.read_bytes()).hexdigest()
assert h(D/'predictions22.py')=='cc9e3df254954e8965db1dffaa185e50ed16758c6ae0dd29e16066ea84be4e00'
assert h(audit/'integration.py')=='9cbc8c0b3317ff2ac05420e600ed7383618afd2a6b498b582482c7d176c05311'
def mock():
    def arm(x):
        return {k:dict(point=x,status='defined',integrity_error=None) for k in (*map(str,p.SEEDS),'average')}
    def val(x):return dict(value=x,windows=30,days=5,recordings=5,status='shown')
    def cell(x):return dict(metrics=dict(H=val(x),J=val(64.)))
    tables={'S-C-med':arm(4.),'N6-C-med':arm(3.),'S-N6':arm(1.),'S-W-S-recording':arm(3.),
            'N6-W-N6-recording':arm(2.5),'S-W-S-system':arm(99.),'N6-W-N6-system':arm(-99.)}
    st={}
    for seed in p.SEEDS:
        cells={}
        for i in range(1,6):
            for band,x in [('1-19',2),('20-44',9),('45+',3),('all',(3,5,4,4,4)[i-1])]:
                cells['Q%d|%s'%(i,band)]=cell(float(x))
        st[seed]=dict(cells=cells)
    return dict(bands=dict(tables=tables),strata=dict(P_diff=st))
z=mock()
r=p.check(z)
assert r['recording_S_positive']['hit'] and r['recording_N6_below_S']['hit']
assert r['high_L']['wins']==15 and r['within_25']['hit']
t=z['bands']['tables']
t['S-W-S-recording']['average']['point']=4.
assert p.check(z)['recording_S_positive']['hit'] is False
t['N6-W-N6-recording']['average']['point']=3.
assert p.check(z)['recording_N6_below_S']['hit'] is False
t['N6-W-N6-recording']['average']['point']=math.nextafter(3.,4.)
assert p.check(z)['recording_N6_below_S']['hit'] is True
t['N6-W-N6-recording']['20261006']['status']='unavailable'
assert p.check(z)['recording_N6_below_S']['hit'] is None
assert p.check(z)['recording_S_positive']['hit'] is False
print('recording only, opposite system control ignored; strict ties, full-precision neighbour and missing member OK')
z=mock()
cs=z['strata']['P_diff'][20261006]['cells']
for k in range(1,4):
    cs['Q%d|45+'%k]['metrics']['H']['value']=2.
    assert p.check(z)['high_L']['hit']==(k<=2)
cs['Q1|45+']['metrics']['H']['status']='counts only'
assert p.check(z)['high_L']['hit'] is None
assert p.check(z)['within_25']['hit'] is True
cs['Q2|all']['metrics']['H']['value']=math.nextafter(5.,6.)
assert p.check(z)['within_25']['hit'] is False
cs['Q2|all']['metrics']['J']['value']=0.
assert p.check(z)['within_25']['hit'] is None
cell=mock()['strata']['P_diff'][20261008]['cells']['Q5|all']
for field,v in [('days',4),('windows',29),('windows',31),('value',float('nan'))]:
    a=copy.deepcopy(cell)
    a['metrics']['J'][field]=v
    assert p.ratio(a)[0] is None
print('13/15 vs 12/15; equal is not higher; independent margin; inclusive 25%, one ULP outside; suppressed/empty/unequal supports and denominator zero OK')
g=runpy.run_path(str(audit/'integration.py'))
z=g['z']
before=json.dumps(z,allow_nan=False)
res=p.check(z)
assert before==json.dumps(z,allow_nan=False)
assert res['high_L']['comparable']==0 and res['high_L']['hit'] is None
assert res['within_25']['hit'] is None
print('ref22 actual synthetic 3 x 101, L=0..4, cannot infer H/J events; input unchanged')
for arm in ('S-W-S-recording','N6-W-N6-recording'):
    e=z['bands']['tables'][arm]['average']
    assert e['status']=='defined' and math.isfinite(e['point'])
for name in ('recording_S_positive','recording_N6_below_S'):
    assert type(res[name]['hit']) is bool
print('recording events computable from non-rounded host points, without new intervals or a second read')
print('PASS SYNTHETIC ONLY')
