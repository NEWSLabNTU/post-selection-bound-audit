"""Synthetic regression only. No data access outside pinned PC fixtures."""
import runpy, hashlib, json, sys, itertools
from pathlib import Path
D = Path(__file__).resolve().parent
sys.path.insert(0,str(D))
from s3_isolation22 import IsolatedS3
audit = D.parents[3]/'wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/wf_k31_day_mt/audit22'
h = lambda b: hashlib.sha256(b).hexdigest()
assert sys.flags.optimize == 0
assert h((audit/'integration.py').read_bytes())=='9cbc8c0b3317ff2ac05420e600ed7383618afd2a6b498b582482c7d176c05311'
assert h((audit/'join22.py').read_bytes())=='3e40f3ea5bba16c36e2b84372a09f62f7bd69947ccd4d07fe67fed5028379c78'
a=runpy.run_path(str(audit/'integration.py'))
np=a['np']
rows=a['rows']
x=a['x']
def fail(**kw):
    raise ArithmeticError('synthetic')
def early(**kw):
    if kw['key']==rows[2]['key']:
        fail()
def safe():
    return {'status':'S3_PRIVATE_ONLY'}
def rejected(f):
    try: f()
    except (ValueError, RuntimeError,AssertionError):
        return
    raise AssertionError('host or replay guard bypassed')
def b(z,ordered=False):
    if ordered:
        z=json.loads(b(z))
    return json.dumps(z,ensure_ascii=True,allow_nan=False,sort_keys=ordered).encode()
s3=IsolatedS3(early, safe)
w=a['create'](lambda *args:None,s3)
invalid=a['create'](lambda *args:None,IsolatedS3(fail,safe))
for i,r in enumerate(rows):
    pred={s:l.read_predictions(l.windows[i]) for s,l in x.ls.items()}
    y=np.full((30,2),i/1000.)
    mask=np.ones(30,bool)
    if not i:
        rejected(lambda:invalid.push(rows[1]['key'],pred,y,True,mask30=mask))
        rejected(lambda:invalid.push(r['key'],pred,y,True,mask30=mask))
    w.push(r['key'],pred,y,True,mask30=mask)
z=w.finish()
assert b(z)==b(a['z']) and w.next==101 and w.complete
assert s3.finish()==dict(status='S3_HOLD',stage='callback',completed_callbacks=2)
rejected(s3.finish)
late=IsolatedS3(lambda **kw:None,fail)
assert late.finish()['stage']=='finalizer'
print('S3 ArithmeticError window 3 -> S3_HOLD only, 101/101 host completed, identical bytes. Wrong host key, retry and double finish rejected. Finalizer error isolated.')
for ascii_mode in (True,False):
    for sep in (None,(',',':')):
        blob=json.dumps(json.loads(b(z)),ensure_ascii=ascii_mode,allow_nan=False,sort_keys=True,separators=sep).encode()
        print('sorted keys',ascii_mode,sep,h(blob))
cities=z['coverage']['cities']
samples=set()
for perm in itertools.permutations(cities):
    q=dict(z,coverage=dict(z['coverage'],cities={k:cities[k] for k in perm}))
    assert b(q,True)==b(z,True)
    dig=h(b(q))
    samples.add(dig)
    if dig.startswith(('befcd65a','2472aef9')):
        print('cities_only',perm,dig)
print('distinct_unsorted_digests',len(samples))
