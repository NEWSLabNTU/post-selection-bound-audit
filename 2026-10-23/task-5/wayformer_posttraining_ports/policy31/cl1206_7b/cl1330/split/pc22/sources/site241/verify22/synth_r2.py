"""In-memory buffer contract only. No phase run, no real grant, receipt, blob, fit or table."""
import hashlib,io,sys,types,json,struct,zipfile,ast
from pathlib import Path
from types import SimpleNamespace as NS
import numpy as np
P=Path(__file__).resolve().parent
def require(ok):
    if not ok:raise RuntimeError('fixture')
def h(x):return hashlib.sha256(x).hexdigest()
def label(x):return h(('artificial-'+str(x)).encode())
def checked(x,pin):
    require(h(x)==pin)
    return x
def module(name,body):
    m=types.ModuleType(name)
    m.__file__=str(P/(name+".py"))
    sys.modules[name]=m
    exec(compile(body,name+'.py','exec'),vars(m))
    return m
src=checked((P/'apply_session.py').read_bytes(),'add107d48f49895f2cf86690686b52ad4e27435b3698f58aa25ae27d44309297')
z=zipfile.ZipFile(io.BytesIO(checked((P.parent/'first22_r2/COLD.zip').read_bytes(),'7bb54e976aeafb17fc8869d349c752fefcd537884431463710f959287e3b02bb')))
for name in ('resource','fcntl'):
    if sys.platform=='win32':sys.modules[name]=types.ModuleType(name)
phase=module('phase',checked(z.read('code/phase.py'),'0e5b94b219a6e4971a8fdb0c57658ecc47931c892b3ea6160ca9daa7923263fa'))
ho=module('handoff',checked(z.read('code/handoff.py'),'cee9800ec3db3eb9150eeaf6702beef02864cfd2bdf4e9c2c10f38f0f7bd2e66'))
prefix=checked(z.read('code/bridge.py'),'40df866436a1682f5b36f7a13b8c41da5ed4e1e5a641a460c94289bc2af2538d').decode()
# Execute the original bridge up to and including the checkpoint identity checks only.
part=prefix[prefix.index('def need('):prefix.index('    names=')]+ '    return identity\n'
sys.modules['speed']=NS(native=None,complete=None)
seeds=(20261006,20261007,20261008)
def payload(seed):
    data=bytearray()
    layout=[]
    for name,(dt,shape) in ho.FIELDS.items():
        b=np.zeros(shape,dtype=dt).tobytes()
        layout.append(dict(key=name,dtype=dt,shape=shape,offset=len(data),nbytes=len(b)))
        data.extend(b)
    ident=dict(system=seed,checkpoint=dict(run_id='formal-s%d-v1'%seed,sha256=label(seed)),
        mode='real',entry_version='cl1025-wf-blindfit-1.0',frame_order='fixture',
        first_round_references='synthetic',binding_sha256=label(-seed),code_manifest_sha256=label('code'),
        f0_columns=list(map(str,range(36))),pdiff_columns=list(map(str,range(20))))
    meta=dict(schema='cl449-handoff-v1',byte_order='little',identity=ident,arrays=layout,
              blob_sha256=h(data),interpretation=dict(pdiff='synthetic'))
    return b'CL449HO1'+struct.pack('<Q',1<<17)+json.dumps(meta).encode().ljust(1<<17)+bytes(data)
blobs={s:payload(s) for s in seeds}
def case(fault,events):
    phase.STARTED=False
    app=module('apply_session',src)
    require(sys.modules['phase'] is app.phase)
    pubs={}
    fits={}
    ledgers={}
    for s in seeds:
        launch=f'wf{s}_a01'
        pub=dict(schema='cl449-blindfit-receipt-v1',entry_version='cl1025-wf-blindfit-1.0',
                 system=s,launch_id=launch,status='SUCCESS',exit_status=0,nonfinite_flag=0,
                 code_manifest_sha256=label('code'),binding_sha256=label(-s),handoff_sha256=h(blobs[s]))
        if fault=='wrong_internal' and s==seeds[0]:pub['handoff_sha256']=h(blobs[seeds[1]])
        pubs[s]=json.dumps(pub).encode()
        fits[str(s)]=dict(launch_id=launch,public=dict(sha256=h(pubs[s])),blob=dict(sha256=pub['handoff_sha256']),
                          binding=label(-s),manifest=label('code'),archive_proof=label(s+101))
        ledgers[s]=NS(header=dict(model=dict(checkpoint_sha256=label(s))))
    perm=dict(scope='Wayformer-nuPlan-7b',attempt=1,prior={k:label(k) for k in phase.ORDER},
        order=list(seeds),fits=fits,purpose='apply-without-labels',grant_id='synthetic',owner='synthetic',
        signed_at='synthetic',output_policy='stage-private-only',batch='fake',speed_source='fake',
        output_binding='fake',item13_sha256=label('item'))
    if fault=='path':fits[str(seeds[0])]['blob']['path']='dummy'
    if fault=='launch':fits[str(seeds[0])]['launch_id']='wf20261007_a01'
    ih,ph,tok=map(label,('inv','permit','token'))
    access=dict(inventory=ih,permit=ph,phase='apply',grant=tok)
    def output(p):
        require(p==Path('SYNTH')/'apply.access.json')
        return access
    ctx=NS(root=Path('SYNTH'),config={'host':'fake'},output=output,permit=perm)
    consumed=[]
    def consume(**pins):
        require(not consumed)
        consumed.append(pins)
        return NS(consumed_for={} if fault=='denied' else pins,durable_receipt_sha256=tok)
    def witness(**q):
        s=q['system']
        require(bool(consumed) and q['grant_receipt']==tok)
        events.append(('public',s))
        def take(**match):
            require(match==q and ('blob',s) not in events)
            events.append(('blob',s))
            if fault in ('wrong_blob','wrong_internal'):return blobs[seeds[1]]
            if fault=='mutable':return bytearray(blobs[s])
            return blobs[s]
        return NS(locked_and_archived_for={} if fault=='unarchived' and s==seeds[2] else q,
                  public_bytes=pubs[s]+(b' ' if fault=='public' else b''),take_handoff_once=take)
    service=NS(verify_and_consume=consume,verified_first_success=witness)
    if fault!='no_consume':require(app.consume(service,ctx,ih,ph)==tok)
    if fault=='repeat_consume':app.consume(service,ctx,ih,ph)
    phase.STARTED=fault!='early'
    if fault=='grant':access['grant']=label('changed')
    got=app.checked_fits(ctx,service,tok)
    if fault=='repeat_fits':app.checked_fits(ctx,service,tok)
    session=app._Handoff(ctx,ledgers,got,None,None)
    def observe(blob,digest):
        seed=events[-1][1]
        require(blob is blobs[seed] or fault=='wrong_internal')
        events.append(('load',seed))
        return ho.load(blob,digest)
    env=dict(load=observe,HandoffError=ho.HandoffError)
    exec(compile(part,'bridge-prefix','exec'),env)
    if fault=='wrong_order':session.take(seeds[1])
    for seed in seeds:
        obj=env['apply_private'](seed,handoff_ctx=session)
        require(obj['system']==seed)
        if fault=='repeat_take':session.take(seed)
    require(events==[('public',s) for s in seeds]+[(k,s) for s in seeds for k in ('blob','load')])
    return len(consumed)
need_pass=case(None,[])
rejected={}
for reason in ('no_consume','denied','repeat_consume','grant','early','repeat_fits','path','launch','unarchived',
               'public','wrong_order','wrong_blob','mutable','wrong_internal','repeat_take'):
    events=[]
    try:case(reason,events)
    except ValueError:
        n=sum(k=='blob' for k,s in events)
        require(n==int(reason in ('wrong_blob','mutable','wrong_internal','repeat_take')))
        rejected[reason]=n
    else:raise RuntimeError(reason)
result=dict(consumptions=need_pass,verified_bytes_into_load=3,refusals_by_blob_calls=rejected,phase_invoked=False,
    scope='synthetic memory only, simulated custodian, original bridge prefix and handoff.load, no real access')
with (P/'result.json').open('xb') as f:f.write((json.dumps(result,sort_keys=True)+'\n').encode())
print(result)
