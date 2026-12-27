"""PC-only synthetic fault injection. Separate process/fixture per test."""
import hashlib, json, sys, types
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[3]
assert sys.flags.optimize==0
mode=sys.argv[1]
assert mode in ('success','optional_failure','commit_failure')
def load(p,expected,cut=None):
    data=p.read_bytes()
    assert hashlib.sha256(data).hexdigest()==expected
    if cut:
        assert data.count(cut)==1
        data=data.split(cut)[0]
    m=types.ModuleType('pc_only')
    m.__file__=str(p)
    exec(compile(data,str(p),'exec'),m.__dict__)
    return m
end=load(D/'after_host22.py','93a594dfb6490ac82a44be362474c541eaf8b3059a9287d4221636ed7d1f472d')
pred=load(D/'predictions22.py','cc9e3df254954e8965db1dffaa185e50ed16758c6ae0dd29e16066ea84be4e00')
fixture=load(T/'wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/wf_k31_day_mt/a13_22/chain.py',
    '1293da6c0de0fe58c0d2ca83460c7365ab99a0b23d39341dd027d7d44c82889f',b'def check(z):')
h=fixture.h
calls=[]
vault=[]
def canon(z):
    data=json.dumps(z,allow_nan=False,default=lambda x:x.item())
    return hashlib.sha256(json.dumps(json.loads(data),sort_keys=True,allow_nan=False).encode()).hexdigest()
def commit(z):
    assert not calls
    calls.append('commit')
    assert 'prediction_check' not in z and len(z['exposure']['joint'])==81
    assert len(z['A13']['theta'])==4 and z['P7']['no_evaluable_days']==142
    assert len(z['P7']['policies'])==6 and len(z['bands']['tables'])==16
    assert z['S3']['status']=='S3_PRIVATE_ONLY' and h.s3.count==101
    assert set(h.main.processed.values())=={10952}
    if mode=='commit_failure':
        raise OSError('synthetic commit failure')
    vault.append((z,canon(z)))
    return 'synthetic_receipt'
def check(z):
    calls.append('check')
    if mode=='optional_failure':
        raise ArithmeticError('synthetic predictions failure')
    return pred.check(z)
def invoke():
    return end.complete(h,commit,types.SimpleNamespace(check=check))
if mode=='commit_failure':
    try:invoke()
    except OSError:pass
    else:raise AssertionError('lost commit error')
    assert not vault and calls==['commit']
else:
    receipt,result=invoke()
    assert calls==['commit','check'] and receipt=='synthetic_receipt'
    assert len(vault)==1 and vault[0][1]==canon(vault[0][0])
    if mode=='optional_failure':
        assert result==dict(status='unavailable',reason='prediction check failed')
    else:
        c=result['checks']
        assert result['status']=='checked' and c['high_L']['hit'] is None and c['within_25']['hit'] is None
        assert all(type(c[k]['hit']) is bool for k in ('recording_S_positive','recording_N6_below_S'))
    print('PC-only sorted full synthetic pre-check object',vault[0][1])
before=tuple(calls)
fixture.x.reject(invoke)
assert tuple(calls)==before
print('PASS synthetic',mode,'order',calls,'re-entry refused, no real inputs, grants or storage')
