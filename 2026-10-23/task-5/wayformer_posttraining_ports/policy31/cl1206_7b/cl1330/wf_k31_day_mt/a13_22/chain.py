"""Synthetic PC join only. Load the two producers up to their fixture boundaries."""
from pathlib import Path
import sys,hashlib,json
from collections import Counter
here=Path(__file__).resolve().parent
T=here.parents[5]
assert sys.flags.optimize==0
def before(p,pin,mark):
    b=p.read_bytes()
    assert hashlib.sha256(b).hexdigest()==pin and b.count(mark)==1
    ns={'__file__':str(p),'__name__':'synthetic_preparation'}
    exec(compile(b.split(mark)[0],str(p),'exec'),ns)
    return ns
a=before(here.parent/'audit22/integration.py','9cbc8c0b3317ff2ac05420e600ed7383618afd2a6b498b582482c7d176c05311',b'calls=[]')
names=('cl240_core','cl474_core','cl485_core','report474','iso','s3')
saved={k:sys.modules.get(k) for k in names}
try:
    six=before(T/'cl1328_wf_origin/nuplan_s3_pc22/r3/delta_r2.py','8fc77d02b95b39c201c7f94d095737638d0e6f598d53156fb9542d03966afab6',b'def wire(')
finally:
    for k,old in saved.items():
        if old is None: sys.modules.pop(k,None)
        else: sys.modules[k]=old
load=a['load']
p7=load('p7',a['U'].parent/'p7_pc/p7.py','5fd547dccac625fa5c3438f5344d56f69feed6237f68becced18f604930d6499')
core=load('a13_r2',here/'a13_r2.py','a404e831c864c3e16a11dc0c73ac124dbbde6d1f995926f3d2c1687bebb3dc38')
host=load('host13',here/'host13.py','a82f64752f660d659525c6e183928bc806c8d47fa9e3d33f86238609770c2d38')
rows,pk,seal,np,x,exp=[a[n] for n in ('rows','packages','seal','np','x','exp')]
roster={}
for i,r in enumerate(rows):
    block=1 if i<75 else 2
    dev=a['flags'][r['city'],r['day']]['date_seen_dev']
    train=(None,False,True,False)[i%4]
    roster[r['day']]=dict(city=r['city'],vehicle=r['vehicle'],date=r['date'],block=block,
        date_seen_dev=dev,date_seen_training=train)
    roster['join'+str(i)]=dict(city=r['city'],vehicle=r['vehicle'],date='root'+str(block),
        block=block,date_seen_dev=None,date_seen_training=None)
for i in range(41):
    b=2 if i<40 else 3
    roster['empty'+str(i)]=dict(city=core.day.CITIES[-1],vehicle='u'+str(i),date='root'+str(b),
        block=b,date_seen_dev=None,date_seen_training=None)
comparison=a['comparison']
for c,n in Counter(v['city'] for v in roster.values()).items():
    g=comparison['cities'].setdefault(c,dict(failed=0,reasons={},candidate=0,partial=0,qualified=0,
                                      replaceable=0,active_days=0))
    g.update(requested=n,built=n,no_eval_days=n-g['active_days'])
h=host.Host(seal['blob'],seal['pin'],pk,comparison=comparison,actual=a['actual'],roster=roster,
    exposure_bytes=a['E'],exposure_sha=a['pin'],exposure=exp,p7_module=p7,
    same_pass=six['A'],isolation=six['I'],core=six['K'],report=six['G'])
for i,r in enumerate(rows):
    pred={s:l.read_predictions(l.windows[i]) for s,l in x.ls.items()}
    h.push(r['key'],pred,np.full((30,2),i/1000.),True,mask30=np.ones(30,bool))
def check(z):
    assert set(z)=={'coverage','postjoin_faults','header','bands','points','strata'}
    assert set(z['points']['systems'])==set(pk)
    return 'mock_interface_only'
z=h.finish(check_predictions=check)
assert z['prediction_check']=='mock_interface_only'
assert z['P7']['no_evaluable_days']==142 and len(z['exposure']['joint'])==81
assert set(z['P7']['policies'])==set(p7.POL)|{p7.R}
assert set(h.main.processed.values())=={10952}
assert z['A13']['block_table']['status']=='ok'
for name,t in z['A13']['theta'].items():
    for s in pk:
        f=t[str(s)]
        assert f['total']['days']==101 and f['total']['empty_days']==142
        assert f['total']['status']=='ok' and f['trim_per_side']==5
        assert len(f['influential'])==5
        assert f['strata']['block']['3']['status']=='empty'
        for cells in f['strata'].values():
            assert sum(v['days'] for v in cells.values())==101
            assert sum(v['split_days'] for v in cells.values())==243
        assert all(v['days'] for v in f['strata']['date_seen'].values())
print('SYNTHETIC 3x101 windows 10952 rows/system. A13 4x3 matched registered points. 243/101/142. P7',len(z['P7']['policies']),'exposure 81. S3',z['S3']['status'],h.s3.count)
assert z['S3']['status']=='S3_PRIVATE_ONLY' and h.s3.count==101 and z['S3']['site']['windows_aligned']
assert all(v['point']['windows']==101 for v in z['S3']['seeds'].values())
x.reject(h.finish)
print('PASS once-only host + S3 r3 CL240/474/485 and P7. Prediction check interface only. No empirical inputs.')
print('aggregate_sha256',hashlib.sha256(json.dumps(z,allow_nan=False,default=lambda q:q.item()).encode()).hexdigest())
