"""Failure of the optional projection computation must preserve all host results."""
import runpy,json,hashlib
from pathlib import Path
import numpy as np
t=Path(__file__).resolve().parents[1]
r=t/'wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/wf_k31_day_mt/audit22'
where=t/'cl1330_keyan10/wf/approval22/addenda/s3_isolation22.py'
def sig(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def ident(v):
    def obj(pairs):
        d=dict(pairs)
        assert len(d)==len(pairs)
        return d
    z=json.loads(json.dumps(v,allow_nan=False),object_pairs_hook=obj)
    return hashlib.sha256(json.dumps(z,allow_nan=False,sort_keys=True).encode()).hexdigest()
def pins():
    return [sig(p) for p in [where]+[r/(n+'.py') for n in ('integration','fullpass','join22','points','strata','wording')]]
before=pins()
print('SYNTHETIC',*before)
assert sig(where)=='6ab6288562b078ed1c7fecfa9259d3c095db7c0c1333878dbd7a6389ee8ace7f'
iso=runpy.run_path(str(where))['IsolatedS3']
ctx=runpy.run_path(str(r/'integration.py'))
x=ctx['x']
def fail(*v,**kw):raise ArithmeticError('synthetic')
def happy():return {'status':'S3_PRIVATE_ONLY'}
bads=[iso(fail,happy),iso(lambda **kw:None,fail)]
hosts=[ctx['create'](ctx['metrics'],f) for f in bads]
for i,r0 in enumerate(ctx['rows']):
    pred={s:v.read_predictions(v.windows[i]) for s,v in x.ls.items()}
    for rec in hosts:rec.push(r0['key'],pred,np.full((30,2),i/1000.),True,mask30=np.ones(30,bool))
for rec,f in zip(hosts,bads):
    out=rec.finish()
    hold=f.finish()
    assert out==ctx['z'] and hold['status']=='S3_HOLD'
    print('HOST_UNCHANGED',rec.next,ident(out),hold)
    try:f.finish()
    except RuntimeError: pass
    else:raise RuntimeError('accepted duplicate')
assert pins()==before
print('same host content in both simulated faults. Does not exercise S3 science or real access.')
