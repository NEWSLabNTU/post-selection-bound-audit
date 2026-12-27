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
z=zipfile.ZipFile(io.BytesIO(checked((P/'COLD.zip').read_bytes(),'14b81a33751d9ab158f248c998811f5e4b6fa9c89af2b08b265ab91c625e42aa')))
src=checked(z.read('code/apply_session.py'),'add107d48f49895f2cf86690686b52ad4e27435b3698f58aa25ae27d44309297')
idx=checked((P/'COLD.tsv').read_bytes(),'e1a8b04ed614d90db36fd7a383ac9d6b26063f495bbdff44ea31421bdf63ee4c')
raw=checked((P/'RECIPE.json').read_bytes(),'e96b75160abae3964b547f7fbfe809c8b57a672c3378c7f382827f24aa4517a0')
trust=checked((P/'trust241.py').read_bytes(),'42a41923761c37c087e8a79e63b2dc8aa7fa3c93360c62409540f0d79decc300')
require(h(idx).encode() in trust and h(raw).encode() in trust)
cfg=json.loads(raw)
require(cfg['state']=='UNBOUND' and len(cfg['sources'])==54 and len(z.namelist())==64)
require(idx==''.join(h(z.read(n))+'\t'+n+'\n' for n in sorted(z.namelist())).encode())
require(all(h(z.read('code/'+k))==v for k,v in cfg['sources'].items()))
with zipfile.ZipFile(io.BytesIO(checked((P.parent/'first22_r2/COLD.zip').read_bytes(),'7bb54e976aeafb17fc8869d349c752fefcd537884431463710f959287e3b02bb'))) as before:
    require(z.namelist()==before.namelist() and [k for k in z.namelist() if z.read(k)!=before.read(k)]==['code/apply_session.py'])
base=json.loads(checked((P.parent/'first22_r2/RECIPE.json').read_bytes(),'096afd7b83848b9dc05cfa5ab77a1ced3d251fe9f2c5c245cb6744b5b9df7dae'))
base['sources']['apply_session.py']=h(src)
require(base==cfg)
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
# Same Python import contract and exact access block as the guarded phase, simulated in RAM.
import textwrap
phase_body=z.read('code/phase.py').decode().splitlines()
require('if app:'==phase_body[161].strip() and 'STARTED=True'==phase_body[172].strip())
segment=textwrap.dedent('\n'.join(phase_body[161:173]))
def dispatch_check():
    phase.STARTED=False
    app=module('apply_session',src)
    from apply_session import consume,application
    require(app.phase is phase and sys.modules['phase'] is phase and application is app.application)
    ih,ph,token=map(label,('inv','permit','token'))
    pin=dict(accepted_comparison=label('comparison'),attempt=1,prior={k:label(k) for k in phase.ORDER},
        fits={str(s):{'test':True} for s in seeds},order=list(seeds),purpose='apply-without-labels',
        owner='mock',signed_at='mock',grant_id='mock',output_policy='stage-private-only',
        batch='mock',speed_source='mock',output_binding='mock',scope='Wayformer-nuPlan-7b',item13_sha256=label('item'))
    journal=[]
    def consume_test(**kw):
        journal.append('verified')
        return NS(consumed_for=kw,durable_receipt_sha256=token)
    def save(k,x):
        require(k=='apply.access' and x==dict(phase='apply',grant=token,inventory=ih,permit=ph))
        journal.append(k)
    def chain(ctx,names):
        require(tuple(names)==tuple(phase.ORDER))
        journal.append('chain')
        return dict(compare=dict(comparison=dict(sha256=label('comparison'))))
    ctx=NS(config={'host':'synthetic'},permit=pin,save=save)
    env=dict(app=True,authority=NS(verify_and_consume=consume_test),ctx=ctx,inventory_sha=ih,permit_sha=ph,
        stage='apply',moving=False,ORDER=phase.ORDER,check_chain=chain,need=phase.need,permit=pin)
    exec(compile(segment,'phase_access','exec'),env)
    require(env['STARTED'] and journal==['verified','chain','apply.access'])
    require(app._live[1] is ctx and app._live[2]==token)
dispatch_check()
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
result=dict(phase_consume_access_segment=True,members=64,delta=1,roots_unchanged=True,consumptions=need_pass,verified_bytes_into_load=3,refusals_by_blob_calls=rejected,phase_invoked=False,
    scope='synthetic memory only, simulated custodian, original bridge prefix and handoff.load, no real access')
with (P/'result.json').open('xb') as f:f.write((json.dumps(result,sort_keys=True)+'\n').encode())
print(result)
