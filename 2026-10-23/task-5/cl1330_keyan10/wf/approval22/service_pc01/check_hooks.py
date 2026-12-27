"""Only invented fixtures. No real credentials, reader calls, relay, transfers or sites."""
import ast,sys,io,json,hashlib,zipfile,time
from collections import defaultdict
from contextlib import contextmanager
from types import ModuleType,SimpleNamespace as NS
from pathlib import Path
P=Path(__file__).resolve().parent
A=P.parent
T=A.parents[2]
W=T/'wayformer_posttraining_ports/policy31/cl1206_7b'
SITE=W/'cl1330/split/pc22/sources/site241'
D=SITE/'a13_pc'
H=T/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_wf_channel/r2'
sha=lambda b:hashlib.sha256(b).hexdigest()
pin=lambda x:sha(('PC test:'+str(x)).encode())
def check(name,a,b):
    print(name,'observed',a,'expected',b)
    if a!=b:raise AssertionError(name)
def read(p,h):
    b=p.read_bytes()
    check(p.name,sha(b),h)
    return b
def mod(name,b):
    m=ModuleType(name)
    m.__file__=str(P/(name+'.py'))
    sys.modules[name]=m
    exec(compile(b,name,'exec'),vars(m))
    return m
def source(name,p,h):return mod(name,read(p,h))
c=source('custody',P/'custody.py','78bafd20279b5064ce31dc734cd7a5a6dafb9c25f9d0c14ed0390f738b37a932')
desk=read(A/'desk22.json','9b0b270a050f58c2661561e05f91bc2640b0341303feacbe1229fefe4a024b48')
archive=source('archive22',A/'archive22.py','38f7449df427e3e95233a755171937ebb8e469b8ef077361bf4d5d33f45ffa7a')
review=zipfile.ZipFile(io.BytesIO(read(W/'cl1330/cuda_review/WF241_B_REVIEW.zip',
    'c601fb9c5dcf85c6235d70315e2e77e0591afdefa5a7a67711d08792311d361a')))
manifest=review.read('review/CODE43.projected.sha256')
rowset=json.loads(desk)['systems']
check('rows and dated manifest',([r['system'] for r in rowset],{r['manifest'] for r in rowset}),
      (list(archive.SEEDS),{sha(manifest)}))
check('CODE43',len(manifest.splitlines()),43)
for line in manifest.decode().splitlines():
    h,path=line.split('  ')
    if path in ['cl449/worker.py','cl449/seal.py','cl449/supervisor.py']:
        check(path,sha(review.read('draft/code/'+path+'.review')),h)

def deny(name,fn):
    try:fn()
    except ValueError:check(name,'rejected','rejected')
    else:raise AssertionError(name)

# Isolated artificial pins for invented return bytes, only in this process.
z=zipfile.ZipFile(io.BytesIO(read(SITE/'first22_r3/COLD.zip','14b81a33751d9ab158f248c998811f5e4b6fa9c89af2b08b265ab91c625e42aa')))
if sys.platform=='win32':
    for n in ['fcntl','resource']:sys.modules[n]=ModuleType(n)
phase=mod('phase',z.read('code/phase.py'))
src=z.read('code/apply_session.py')
check('241 r3 application',sha(src),'add107d48f49895f2cf86690686b52ad4e27435b3698f58aa25ae27d44309297')
def apply(fault=''):
    a=mod('apply_session',src)
    phase.STARTED=False
    ih,ph,tok,item=map(pin,('inv','permit','once','item'))
    fits,rows,bodies,publics={},{},{},{}
    events=[]
    for i,s in enumerate(archive.SEEDS):
        bodies[s]=b'invented-'+str(s).encode()
        rec=dict(schema='cl449-blindfit-receipt-v1',entry_version='cl1025-wf-blindfit-1.0',
              system=s,launch_id=f'wf{s}_a01',status='SUCCESS',exit_status=0,nonfinite_flag=0,
              code_manifest_sha256=pin('code'),binding_sha256=pin(-s),handoff_sha256=sha(bodies[s]))
        publics[s]=json.dumps(rec).encode()
        r=dict(rowset[i],receipt=sha(publics[s]),binding=pin(-s),manifest=pin('code'),handoff=sha(bodies[s]))
        rows[s]=r
        fits[str(s)]=dict(launch_id=r['launch_id'],public={'sha256':r['receipt']},blob={'sha256':r['handoff']},
                          binding=r['binding'],manifest=r['manifest'],archive_proof=pin('attest'+str(s)))
    fixture=json.dumps(dict(systems=list(rows.values()),approval=False,archive_attested_independently=False)).encode()
    test_archive=mod('fixture_archive',(A/'archive22.py').read_bytes())
    test_archive.PIN=sha(fixture)
    g=NS(inventory=ih,permit=ph,item13_sha256=item)
    perm=dict(scope='Wayformer-nuPlan-7b',attempt=1,prior={k:pin(k) for k in phase.ORDER},
        order=list(archive.SEEDS),fits=fits,purpose='apply-without-labels',grant_id='fixture',owner='fixture',
        signed_at='fixture',output_policy='stage-private-only',batch='fixture',speed_source='fixture',
        output_binding='fixture',item13_sha256=item)
    access=dict(inventory=ih,permit=ph,phase='apply',grant=tok)
    ctx=NS(root=Path('SYNTH'),config={'host':'newslab-server-241'},output=lambda p:access,permit=perm)
    def evidence(**query):
        s=query['system']
        r=rows[s]
        return dict(desk=sha(fixture),scope='Wayformer-nuPlan-7b-apply-only',kind=r['evidence'],
                    item13=item,attestation=pin('attest'+str(s)) if fault!='proof' else r['first_log'][1],
                    **{k:r[k] for k in ('first','terminal','closed')})
    def witness(**query):
        s=query['system']
        events.append(('public',s))
        def take(**kw):
            events.append(('blob',s))
            return bytearray(bodies[s]) if fault=='mutable' else bodies[s]
        return NS(locked_and_archived_for=query,public_bytes=publics[s],take_handoff_once=take)
    service=NS(verified_grant_for_this_process=lambda:g,verified_first_success=witness,
        verify_and_consume=lambda **kw:NS(consumed_for=kw,durable_receipt_sha256=tok),
        open_private_staging=lambda t,b:object())
    hook=c.Apply241(service,NS(authenticated_evidence=evidence),test_archive,fixture)
    hook.verified_grant_for_this_process()
    if fault=='scope':perm['item13_sha256']=pin('wrong')
    a.consume(hook,ctx,ih,ph)
    phase.STARTED=True
    if fault=='early':hook.open_private_staging(tok,'fixture')
    got=a.checked_fits(ctx,hook,tok)
    hook.open_private_staging(tok,'fixture')
    def call(s):
        return got[s][2](**got[s][1])
    if fault=='order':call(archive.SEEDS[1])
    for s in archive.SEEDS:
        if call(s) is not bodies[s]:raise AssertionError('object changed')
        if fault=='reuse':call(s)
    check('public before private',events,[(role,s) for role in ('public','blob') for s in archive.SEEDS])
apply()
for f in ('scope','proof','early','order','mutable','reuse'):deny('241 '+f,lambda:apply(f))
