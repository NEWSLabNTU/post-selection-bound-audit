"""Offline administrative harness. No network, model, data or usable credentials."""
import sys,os,time,types,json,ast,hashlib
from pathlib import Path
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D))
sys.modules['resource']=types.SimpleNamespace(getrlimit=lambda x:(1024,1024),RLIMIT_NOFILE=0)
import wire,install,supervisor as S,concurrent139 as c,closed08 as closed,cpu30,budget30
from unittest.mock import patch
from contextlib import ExitStack
G=1<<30
cut=1797811200000000000
cfg=dict(seed='07_then_08',k6_active=False,verdict='PASS',from_ns=1797784341835774059,until_ns=1798473540000000000,
         other_gpu_mib=0,other_ram_bytes=0,c_live_until_ns=cut,package=wire.sha((D/'FILES').read_bytes()))
req=b'synthetic request\n';owner=b'synthetic owner\n'
cfg.update(attempt='ORDER139R3',recovery_request=S.sha(req),recovery_owner=S.sha(owner))
def builder():
 # In-memory only. Never pass a synthetic dispatch to the transport.
 body=S.enc(cfg);raw=wire.packet(cfg['package'],body,S.sha(body),req,owner)
 src=raw.decode().split("<<'INSTALL'\n")[1].split('\nINSTALL\n')[0]
 files=ast.literal_eval(next(n for n in ast.walk(ast.parse(src)) if isinstance(n,ast.Dict)))
 assert files['grant.json']==body and files['FILES']==(D/'FILES').read_bytes()
 assert b'supervisor.py" '+S.sha(body).encode() in files['job.sh'] and b'\r' not in raw
 assert b'{' not in wire.preflight() and raw.split(b'\nINSTALL\n')[-1].count(b'tmux new-session')==1
 assert install.sums({k:v for k,v in files.items() if k!='checksums'})==files['checksums']
 assert files['RECOVERY_REQUEST']==req and files['RECOVERY_OWNER']==owner
 assert 'MT_CL1330_ORDER_HIGH_R3_07_code' in files['job.sh'].decode()
 for r,o in ((owner,req),(b'',owner),(req,b'other')):
    try:wire.packet(cfg['package'],body,S.sha(body),r,o)
    except ValueError:continue
    raise AssertionError
 print('grant refusals 3 passed')
 print('package',cfg['package'],'assembly',len(files))
def flow():
 root=D.parent/('order139r3_fixture_'+str(time.time_ns()));root.mkdir()
 events=[];status=['active'];first=[True];stamp=[0]
 def pause(sec):
    assert sec==120
    if len(events)==6:status[0]='returned'
 def available():
    if first[0]:first[0]=False;return 39*G
    return 41*G
 def step(s,role,stage,phase,pin):
    events.append((s,role,phase))
    if phase=='verify':
        p=stage/'ledger';p.mkdir()
        v=dict(seed=int('202610'+s),totals=dict(windows=5858,actions=148468,actions_equal_to_the_native_input=5858),
               sha256sums_sha256=S.sha(b'test'),digests={})
        (p/'SHA256SUMS.txt').write_bytes(b'test')
        (p/('ORDER_VERIFIED.json' if role=='formal' else 'ORDERCERT_VERIFIED.json')).write_bytes(S.enc(v))
        (stage/'HOST_CHECK_RECEIPT.json').write_bytes(S.enc(dict(actions=11603,windows=32,verdict='pass',check=S.sha(b'test'))))
        (stage/'HOST_CHECK.json').write_bytes(b'test')
        (stage/'TAIL.json').write_bytes(S.enc({'all':dict(n=32)}))
    return dict(rc=0)
 def progress():
    stamp[0]+=1
    return dict(actions=481101,charged_to=c.bound(807,481101),at_ns=time.time_ns())
 with ExitStack() as stack:
    def mock(obj,**fields):
        for k,v in fields.items():stack.enter_context(patch.object(obj,k,v,create=True))
    mock(S,previous=lambda:None,authenticate=lambda *a:cfg,physical=lambda s:None,dest=lambda s:root/s,HOME=root,read=lambda p:p.read_bytes(),
          launch=step,publish=lambda p,x:(p.write_bytes(S.enc(x)),S.sha(S.enc(x)))[1])
    mock(S.os,statvfs=lambda p:types.SimpleNamespace(f_bavail=30,f_frsize=G,f_favail=20000),umask=lambda v:None)
    mock(S.time,sleep=pause,time_ns=lambda:cut-1)
    mock(cpu30,current_cpu=lambda:dict(ready=True,interval_sums=dict(wa=5)))
    mock(budget30,available30=available)
    mock(c,state=lambda:status[0],main08=lambda r:({},'synthetic'),ok_admin=lambda:None,progress=progress,live_free=lambda:18132)
    mock(c.live,resident=lambda:6444)
    mock(S.subprocess,check_output=lambda *a,**k:', '.join([*S.GPU['07'],'18132']))
    mock(S.sys,argv=['fixture','offline'])
    tail=ast.parse((D/'supervisor.py').read_bytes()).body[-1].body
    exec(compile(ast.Module(body=tail,type_ignores=[]),'parent','exec'),vars(S))
 assert events==[(s,r,f) for s in ('07','08') for r in ('formal','certificate') for f in ('produce','verify')]
 assert stamp==[3] and all((root/s/'EXIT').read_bytes()==b'0\n' for s in ('07','08'))
 assert all((root/s/'resource_wait').is_file() for s in ('07','08'))
 print('scaled synthetic parent',root.name,'wait, 3 active arms and C after handback',len(events),'stages')

def locks():
    from pathlib import PurePosixPath
    def oldread(p,pin=None):
        if p.name=='EXIT':return b'1\n'
        assert len(pin)==64
    with patch.object(S,'read',oldread),patch.object(S.os.path,'lexists',return_value=False):
        S.previous()
        for tag in ['certificate','HOST_CHECK_RECEIPT.json','MT_CL1330_ORDER_HIGH_08','PRODUCED','CLOSED']:
            with patch.object(S.os.path,'lexists',lambda p:p.name==tag):
                try:S.previous()
                except ValueError:continue
                raise AssertionError(tag)
    print('5 prior-state conflicts rejected')
def libs():
    # Drive only the runtime comparison with synthetic mappings and no numerical code.
    base='/var/tmp/thsxw_mtr_womd07_139_20261210/runtime'
    lazy=base+'/lib/python3.10/lib-dynload/x.so'
    native=base+'/lib/libx.so'
    pins={lazy:'1'*64,native:'2'*64}
    pins.update({base+'/'+str(i):'b'*64 for i in range(20726)})
    raw=''.join(h+'  '+p+'\n' for p,h in pins.items()).encode()
    env=S.sha(S.enc(pins))
    cases=[({native:'2'*64},{native:'2'*64},None),({lazy:'1'*64},{},None),({},{lazy:'1'*64},None),
           ({native:'a'*64},{native:'2'*64},'loaded_digest'),({'/external/x.so':'a'*64},{},'absent_unlisted'),
           ({lazy:'0'*64},{},'absent_pin'),({native:'2'*64},{},'absent_kind'),({lazy:'1'*64},{},'absent_digest'),
           ({},{native:'2'*64},'unexpected')]
    for expected,actual,rule in cases:
        run=dict(runtime_start=dict(libraries=expected),site_environment=env,gpu=c.live_gpu(),tf32=[False,False])
        found=[]
        ev=types.SimpleNamespace(runtime=lambda *a:dict(libraries=actual),sha_file=lambda p:'9'*64 if rule=='absent_digest' else '1'*64)
        with patch.dict(sys.modules,evidence=ev),patch.object(S,'publish',lambda p,v:found.append(v)),patch.object(c,'read',lambda p,h:raw),patch.object(Path,'resolve',lambda p:p.with_name('python3.10')):
            try:c.runtime('07',run,None,Path('fake'))
            except ValueError:
                counts=found[0].pop('counts')
                assert counts['expected']==len(expected) and counts['actual']==len(actual)
                field={'loaded_digest':'common_different','absent_digest':'absent_stdlib','unexpected':'extra_other'}.get(rule,rule)
                assert counts[field]==1 and sum(counts.values())==len(expected)+len(actual)+1
                assert rule and found==[dict(reason=rule,line=0 if rule=='absent_unlisted' else (1 if lazy in expected else 2))]
            else:assert not rule and not found
    print('mapping 3 allowed, 6 refusals with exact projected ordinal')
builder();libs()
import contextlib,io
def collect():
    raw=(D/'collect.py').read_text()
    start=raw.index("        v=json.loads(read(a/'LIB_STOP'))")
    stop=raw.index("    if (a/'CLOSED').exists():",start)
    import textwrap
    reader=compile(textwrap.dedent(raw[start:stop]),'collect subset','exec')
    c=dict(expected=336,actual=85,common_same=85,common_different=0,absent_unlisted=16,absent_pin=0,absent_kind=220,absent_stdlib=15,extra_stdlib=0,extra_other=0)
    z=dict(counts=c,reason='absent_unlisted',line=0)
    for i,item in enumerate([z,dict(z,counts=dict(c,actual=84)),dict(z,counts=dict(c,additional=1)),dict(z,reason='not_allowed')]):
        out=io.StringIO()
        try:
            with contextlib.redirect_stdout(out):
                exec(reader,dict(json=json,need=S.need,role='formal',a=D,read=lambda p:S.enc(item)))
        except ValueError:assert i>0 and not out.getvalue()
        else:assert i==0 and 'LIB_STOP' in out.getvalue()
    print('PC synthetic projection: 1 returned and 3 rejected')
collect()
