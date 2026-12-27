"""PC-only. Synthetic fitting receipts, no filesystem backdoor for handoffs, no actual model or label access."""
from pathlib import Path
from types import SimpleNamespace as NS
import hashlib, json, sys, types
assert sys.flags.isolated and sys.dont_write_bytecode and not sys.flags.optimize
D=Path(__file__).resolve().parent
T=D.parents[3]
Q=T/'wayformer_posttraining_ports/policy31/cl1206_7b/cl1330'
U=Q/'wf_k31_day_mt'
R=Q/'split/pc22/sources/site241/verify22'
H=lambda b:hashlib.sha256(b).hexdigest()
def checked(p,h):
    data=p.read_bytes()
    assert H(data)==h
    return data
def module(name,p,h):
    result=types.ModuleType(name)
    result.__file__=str(p)
    sys.modules[name]=result
    exec(compile(checked(p,h),str(p),'exec'),vars(result))
    return result
def part(p,code,ns):
    exec(compile(code,str(p),'exec'),ns)
def context(path):
    return dict(__file__=str(path),__name__='pc_only')
# Reuse the original synthetic inputs and the actual downstream implementation.
ip=U/'audit22/integration.py'
test=checked(ip,'9cbc8c0b3317ff2ac05420e600ed7383618afd2a6b498b582482c7d176c05311')
before,after=test.split(b'x.app.application(')
a=context(ip)
part(ip,before,a)
x=a['x']
if sys.platform=='win32':sys.modules['resource']=types.ModuleType('resource')
phase=x.phase
phase.STARTED=False
phase.ORDER=['build','compare','project','s20261006','s20261007','s20261008']
app=module('apply_session',R/'apply_session.py','add107d48f49895f2cf86690686b52ad4e27435b3698f58aa25ae27d44309297')
assert app.phase is phase
ctx=x.ctx
ctx.permit.update(attempt=1,prior={k:x.ident(k) for k in phase.ORDER},order=list(x.SEEDS),
    purpose='apply-without-labels',owner='synthetic',signed_at='synthetic',scope='synthetic-only',
    grant_id='synthetic',output_policy='stage-private-only',item13_sha256=x.ident('item'))
ctx.config['host']='PC_SYNTHETIC_ONLY'
def filled(value):
    if isinstance(value,dict):return all(map(filled,value.values()))
    if isinstance(value,list):return all(map(filled,value))
    return value is not None and value!=''
phase.complete=filled
ih,ph=x.ident('inventory'),x.ident('permit')
def output(path):
    assert path==ctx.root/'apply.access.json'
    return dict(grant=x.token,phase='apply',inventory=ih,permit=ph)
ctx.output=output
def refuse(*a):raise AssertionError('file reader used')
ctx.file=refuse
events=[]
def consume(**args):
    assert not events
    events.append('synthetic')
    return NS(consumed_for=args,durable_receipt_sha256=x.token)
for s in x.SEEDS:
    spec=x.fits[str(s)]
    obj=json.loads(x.body(spec['public']))
    obj['launch_id']=spec['launch_id']='wf%d_a01'%s
    spec['public']=x.keep(obj)
def witness(**params):
    x.mock_archive(**params)
    s=params['system']
    f=x.fits[str(s)]
    events.append(('receipt',s))
    def get(**kwargs):
        assert kwargs==params and ('handoff',s) not in events
        events.append(('handoff',s))
        return x.body(f['blob'])
    return NS(locked_and_archived_for=params,public_bytes=x.body(f['public']),take_handoff_once=get)
service=NS(verify_and_consume=consume,verified_first_success=witness,open_private_staging=a['opened'])
assert app.consume(service,ctx,ih,ph)==x.token
phase.STARTED=True
app.application(ctx,dict(project=x.p),service,x.token)
assert events==['synthetic']+[(k,s) for k in ['receipt','handoff'] for s in x.SEEDS]
x.reject(lambda:app.checked_fits(ctx,service,x.token))
part(ip,after.split(b'\n',1)[1].split(b'calls=[]')[0],a)
print('PC synthetic only. New handoff: 1 mock consumption, 3 receipts then 3 immutable buffers. No file fallback.')
cp=U/'a13_22/chain.py'
chain=checked(cp,'1293da6c0de0fe58c0d2ca83460c7365ab99a0b23d39341dd027d7d44c82889f')
env=context(cp)
part(cp,chain.split(b'a=before(')[0],env)
env['a']=a
part(cp,chain.split(b'a=before(')[1].split(b'\n',1)[1].split(b'def check(z):')[0],env)
host=env['h']
ad=D.parent/'addenda'
post=module('after_host22',ad/'after_host22.py','93a594dfb6490ac82a44be362474c541eaf8b3059a9287d4221636ed7d1f472d')
pred=module('predictions22',ad/'predictions22.py','cc9e3df254954e8965db1dffaa185e50ed16758c6ae0dd29e16066ea84be4e00')
saved=[]
def commit(z):
    assert not saved and 'prediction_check' not in z
    assert z['P7']['no_evaluable_days']==142 and len(z['exposure']['joint'])==81
    assert set(z['P7']['policies'])==set(env['p7'].POL)|{env['p7'].R}
    assert z['A13']['block_table']['status']=='ok'
    assert z['S3']['status']=='S3_PRIVATE_ONLY' and host.s3.count==101
    assert z['S3']['site']['windows_aligned'] and len(z['A13']['theta'])==4
    for name,t in z['A13']['theta'].items():
        for s in x.SEEDS:
            assert t[str(s)]['total']['point_mm']==z['bands']['tables'][name][str(s)]['point']
    saved.append(z)
    return 'mock only'
receipt,report=post.complete(host,commit,pred)
assert report==dict(status='checked',checks=pred.check(saved[0])) and receipt=='mock only'
assert set(host.main.processed.values())=={10952} and len(host.main.processed)==3
x.reject(host.finish)
print('PASS only synthetic 3 x 101 windows, 10952 rows/seed. Registered results + P7 + A13 4 x 3 + S3 + 81 cells. Four checks after simulated commit.')
print('No production privilege, deployments, live model, authenticated storage or external service tested.')
