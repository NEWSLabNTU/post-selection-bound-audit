"""First incremental acceptance. Local per-case modules and fictional admin facts only.
No installed imports, business calls, raw deployment logs, original inputs or capabilities.
"""
from copy import deepcopy
from hashlib import sha256
import json
import sys
from pathlib import Path
from types import ModuleType, SimpleNamespace

H=Path(__file__).resolve().parent
LINK='ef462df9f0c33371fdc6c2132cfb23183779571635b040cf2c5c0a6fb454e5a4'
BUILD='ed4e341de90826407e58d7369fdf5f4b5b844e6d65358e52e2a9035597f8d7d7'
def eq(name,a,b):
    print(name,'observed=',a,'expected=',b,flush=True)
    if type(a) is not type(b) or a!=b:
        raise SystemExit(1)

def sha(data):
    return sha256(data).hexdigest()

def symbol(key):
    return sha(('fictional / '+key).encode())

def pack(x):
    return json.dumps(x,sort_keys=True,separators=(',',':')).encode()

def get(path,pin):
    b=(H/path).read_bytes()
    eq(path,sha(b),pin)
    return b

def mock_state():
    # Construct namespaces outside sys.modules. No live module import or installed path is followed.
    api=ModuleType('local_acceptance')
    exec(compiled,vars(api))
    stubs={}
    for name in x['deployment']['members']:
        if name=='cl807_forward.py':
            continue
        path=api.ROOT+'/'+name
        stub=SimpleNamespace(__file__=path,__spec__=SimpleNamespace(origin=path))
        stubs[name[:-3].replace('/','.').removesuffix('.__init__')]=stub
    stubs['cl149_gate']=object()
    stubs['f3_inputs'].gate=stubs['cl149_gate']
    stubs['f3_inputs'].assemble=object()
    stubs['boundary08'].BeforeRead=object()
    calls=[]
    def fake(path,request,*,prior):
        calls.append((path,request,prior))
        return 'fixture-boundary'
    ent=stubs['scoring_entries']
    ent.gate=stubs['cl149_gate']
    ent.BeforeRead=stubs['boundary08'].BeforeRead
    ent.assemble=stubs['f3_inputs'].assemble
    ent.checked_dev08=fake
    exp=stubs['mtr_binding']
    exp.SEED=t['seed']
    exp.CHECKPOINT=t['checkpoint']
    exp.FORMAL=t['formal_index']
    exp.PLAN_SHA=api.TEXT
    api.sys=SimpleNamespace(modules=stubs)
    return api,calls

def fixtures(api):
    deploy=x['deployment']
    src={lane:{key:t[key] for key in api.COMMON} for lane in api.VERSIONS}
    src['C1'].update(package=deploy['archive'],registration=api.TEXT)
    src['C2'].update(cache_index=t['cache_index'],formal_count=t['formal_count'],**x['development']['code'])
    src['C5'].update(formal_count=t['formal_count'],registered_count=2)
    src['C5'].update({key:symbol(key) for key in api.VERSIONS['C5']})
    issued=dict(request=symbol('request'),signature=dict(text=api.TEXT,scope=api.SCOPE,record=symbol('declaration record'),
                declaration=symbol('declaration'),complete=True),
                deployment=dict(receipt=deploy['receipt'],tree=deploy['tree'],release=symbol('release')),
                source=src,ordinal=dict(basis=symbol('independent ordinal basis'),reference=symbol('normalized')),
                support=dict(count_basis=symbol('count basis'),identities=symbol('ordered identities'),
                             group_provenance=symbol('provenance'),group_manifest=symbol('scene_manifest')))
    measured={lane:{name:src[lane][name] for name in names} for lane,names in api.VERSIONS.items()}
    live=dict(request=issued['request'],measured=measured,members=deepcopy(deploy['members']),
              identities={name:symbol('ordered identities') for name in ['a1','s03','request']},
              groups=dict(provenance=symbol('provenance'),manifest=symbol('scene_manifest'),reconstructed=symbol('groups')))
    return dict(issued=issued,live=live)

def arguments(data):
    return dict(contact_bytes=contact,contact_pin=pin,source_bytes=pack(data['issued']),
                source_pin=sha(pack(data['issued'])),live_bytes=pack(data['live']),
                request_path=None,request_sha=symbol('request'))

def refused(label,call,expected):
    reason='unexpected acceptance'
    try:
        call()
    except ValueError as exc:
        reason=str(exc)
    eq(label,reason,expected)

def exercise():
    api,calls=mock_state()
    data=fixtures(api)
    args=arguments(data)
    eq('positive delivery',api.enter_once(**args),'fixture-boundary')
    prior=dict(source=data['issued']['source'],measured=data['live']['measured'],ordinal_reference=symbol('normalized'))
    eq('same arguments including prior',calls==[(None,symbol('request'),prior)],True)
    refused('one process second call',lambda:api.enter_once(**args),'already submitted')
    eq('positive calls after repeat',len(calls),1)
    tests=[
      ('contact_pin',symbol('drift'),'contact pin'),
      ('source_pin',symbol('drift'),'independent source'),
      ('issued.deployment.receipt',symbol('drift'),'installation receipt'),
      ('issued.deployment.tree',symbol('drift'),'released tree'),
      ('issued.deployment.release',x['deployment']['receipt'],'installation is not approval'),
      ('issued.signature.record',x['registration']['earlier_record'],'excluded signature'),
      ('issued.signature.scope','checkpoint-only','Signature A scope'),
      ('issued.signature.complete',False,'declaration incomplete'),
      ('issued.signature.text',symbol('old'),'candidate'),
      ('issued.source.C1.seed',20261007,'C1 seed'),
      ('live.measured.C1.package',symbol('drift'),'C1 package'),
      ('live.members.access_io.py',symbol('drift'),'deployed files'),
      ('issued.source.C2.formal_count',t['formal_count']-1,'C2 total'),
      ('live.measured.C2.ordinal_code',symbol('drift'),'C2 ordinal_code'),
      ('issued.ordinal.reference',None,'version'),
      ('issued.source.C5.registered_count',None,'registered count'),
      ('issued.source.C5.registered_count',True,'registered count'),
      ('issued.support.count_basis',None,'version'),
      ('live.identities.s03',symbol('a1'),'C5 identity s03'),
      ('live.groups.provenance',symbol('drift'),'group provenance'),
      ('live.groups.reconstructed',symbol('drift'),'group lookup'),
      ('live.request',symbol('drift'),'current request'),
      ('entry_origin','elsewhere','origin scoring_entries'),
      ('export_seed',20261006,'export SEED'),
    ]
    tests.extend(('live.measured.C5.'+k,symbol('drift'),'C5 '+k) for k in api.VERSIONS['C5'])
    for n,(key,value,why) in enumerate(tests,1):
        api,calls=mock_state()
        changed=deepcopy(data)
        if key in ('contact_pin','source_pin'):
            args=arguments(changed)
            args[key]=value
        elif key in ('entry_origin','export_seed'):
            args=arguments(changed)
            if key=='entry_origin':
                api.sys.modules['scoring_entries'].__spec__.origin=value
            else:
                api.sys.modules['mtr_binding'].SEED=value
        else:
            keys=key.split('.')
            if key=='live.members.access_io.py':
                keys=['live','members','access_io.py']
            parent=changed
            for k in keys[:-1]:
                parent=parent[k]
            eq('single mutation '+str(n),parent[keys[-1]]!=value,True)
            parent[keys[-1]]=value
            args=arguments(changed)
        refused('reject '+str(n)+' '+key,lambda:api.enter_once(**args),why)
        eq('boundary calls '+str(n),len(calls),0)
    eq('single-field join cases',len(tests),32)
    gate_bytes=b'fictional original only'
    gate=sha(gate_bytes)
    att=dict(name='cl149_gate',host=api.HOST,path=api.GATE_FILE,module=gate,installed=gate,
             release_record=symbol('issuer'),deployment_record=symbol('site evidence'))
    observation=dict(target=api.GATE_FILE,sha256_observed_only=gate,length_observed_only=len(gate_bytes))
    eq('synthetic provenance',api._release(gate_bytes,att,observation),'release-to-observation-only')
    for key,val,reason in [('path',api.GATE_FILE.replace('cl149_gate.py','test_cl149_gate.py'),'gate path'),
                          ('installed',symbol('unrelated'),'installation'),('release_record',None,'version'),
                          ('host','unrelated','host')]:
        refused('origin '+key,lambda:api._release(gate_bytes,dict(att,**{key:val}),observation),reason)
    refused('origin bytes',lambda:api._release(b'fictional test',att,observation),'original bytes')
    refused('observation mismatch',lambda:api._release(gate_bytes,att,dict(observation,sha256_observed_only=symbol('other'))),'observed version')
    eq('legacy by seed',sorted(old['seeds']),['06','07'])
    eq('legacy deployment withheld',old['verified_installation'],None)
    eq('legacy origin withheld',old['verified_publisher'],None)
    eq('no real matching count',x['development']['registered_count'],None)
    eq('no business entries imported','scoring_entries' in sys.modules or 'mtr_binding' in sys.modules,False)

if __name__=='__main__':
    _,own,plan,proof,pin,legacy=sys.argv
    get('check_links.py',own)
    get('PLAN_LINKS.md',plan)
    lines=get('CLAIMS_PLAN_LINKS.txt',proof).decode('utf-8-sig').splitlines()
    eq('receipt',lines[-1],'RESULT: PASS')
    eq('plan binding','draft sha256 after fill: '+plan in lines,True)
    get('bind_receipt.py',BUILD)
    compiled=compile(get('join_once.py',LINK),'join_once.py','exec')
    contact=get('CONTACT_BINDING_08.json',pin)
    x=json.loads(contact)
    old=json.loads(get('GATE_SOURCE_0607.json',legacy))
    t=x['development']['target']
    exercise()
    get('check_links.py',own)
    get('join_once.py',LINK)
    get('bind_receipt.py',BUILD)
    get('PLAN_LINKS.md',plan)
    print('INCREMENTAL LINKS PASS')
