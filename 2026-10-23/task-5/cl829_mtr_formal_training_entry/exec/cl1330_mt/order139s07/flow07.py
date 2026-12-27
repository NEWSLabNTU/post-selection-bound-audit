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
cfg=dict(seed='07',k6_active=False,verdict='PASS',from_ns=1797784341835774059,until_ns=1798473540000000000,
         other_gpu_mib=0,other_ram_bytes=0,c_live_until_ns=cut,package=wire.sha((D/'FILES').read_bytes()))
req=b'synthetic request\n';owner=b'synthetic owner\n'
cfg.update(attempt='ORDER139S07',during_c=True,recovery_request=S.sha(req),recovery_owner=S.sha(owner))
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
 assert 'MT_CL1330_ORDER_HIGH_S07_07_code' in files['job.sh'].decode()
 for r,o in ((owner,req),(b'',owner),(req,b'other')):
    try:wire.packet(cfg['package'],body,S.sha(body),r,o)
    except ValueError:continue
    raise AssertionError
 print('grant refusals 3 passed')
 print('package',cfg['package'],'assembly',len(files))
def flow():
 root=D.parent/('order139s07_fixture_'+str(time.time_ns()));root.mkdir()
 events=[];status=['active'];first=[True];stamp=[0]
 def pause(sec):
    assert sec==120 and len(events)<=2
    if len(events)==2:status[0]='returned'
 def available():
    if first[0]:first[0]=False;return 39*G
    return 41*G
 def step(s,role,stage,phase,pin):
    events.append((s,role,phase))
    if phase=='verify':
        p=stage/'ledger';p.mkdir();(stage/'NSS').write_bytes(b'example')
        v=dict(seed=int('202610'+s),totals=dict(windows=5858,actions=148468,actions_equal_to_the_native_input=5858),
               sha256sums_sha256=S.sha(b'test'),digests={})
        (p/'SHA256SUMS.txt').write_bytes(b'test')
        (p/('ORDER_VERIFIED.json' if role=='formal' else 'ORDERCERT_VERIFIED.json')).write_bytes(S.enc(v))
        (stage/'HOST_CHECK_RECEIPT.json').write_bytes(S.enc(dict(nss=S.sha(b'example'),actions=11603,windows=32,verdict='pass',check=S.sha(b'test'))))
        (stage/'HOST_CHECK.json').write_bytes(b'test')
        (stage/'TAIL.json').write_bytes(S.enc({'all':dict(n=32)}))
    return dict(rc=0)
 def progress():
    stamp[0]+=1
    if stamp[0]==2:return dict(actions=1676084,charged_to=c.bound(3000,1676084),at_ns=time.time_ns())
    return dict(actions=481101,charged_to=c.bound(807,481101),at_ns=time.time_ns())
 with ExitStack() as stack:
    def mock(obj,**fields):
        for k,v in fields.items():stack.enter_context(patch.object(obj,k,v,create=True))
    mock(peer,status=lambda:'between' if status[0]=='active' else 'released')
    mock(S,previous=lambda:None,authenticate=lambda *a:cfg,physical=lambda s:None,dest=lambda s:root/s,HOME=root,read=lambda p:p.read_bytes(),
          launch=step,publish=lambda p,x:(p.write_bytes(S.enc(x)),S.sha(S.enc(x)))[1])
    mock(S.os,statvfs=lambda p:types.SimpleNamespace(f_bavail=30,f_frsize=G,f_favail=30000),umask=lambda v:None)
    mock(S.time,sleep=pause,time_ns=lambda:cut+1)
    mock(cpu30,current_cpu=lambda:dict(ready=True,interval_sums=dict(wa=5)))
    mock(budget30,available30=available)
    mock(c,state=lambda:status[0],main08=lambda r:({},'synthetic'),ok_admin=lambda:None,progress=progress,live_free=lambda:18132)
    mock(c.live,resident=lambda:6444)
    mock(S.subprocess,check_output=lambda *a,**k:', '.join([*S.GPU['07'],'18132']))
    mock(S.sys,argv=['fixture','offline'])
    tail=ast.parse((D/'supervisor.py').read_bytes()).body[-1].body
    exec(compile(ast.Module(body=tail,type_ignores=[]),'parent','exec'),vars(S))
 assert events==[(s,r,f) for s in ('07',) for r in ('formal','certificate') for f in ('produce','verify')]
 assert stamp==[2] and status==['returned'] and all((root/s/'EXIT').read_bytes()==b'0\n' for s in ('07',))
 assert all((root/s/'resource_wait').is_file() for s in ('07',))
 print('scaled synthetic parent',root.name,'wait, O between then O_CERT after release',len(events),'stages')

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
from pathlib import PurePosixPath as U
import nss07 as N,peer07 as peer
import contextlib,io
def denied(f):
    try:f()
    except (ValueError,KeyError):return
    raise AssertionError('accepted negative')
def check_nss():
    key='/usr/lib/x86_64-linux-gnu/libnss_sss.so.2'
    env={key:N.OLD}
    receipt=[]
    with patch.object(N,'Path',U),patch.object(N,'source',return_value='same') as verify,patch.object(N,'publish',lambda p,v:receipt.append(v)):
        for phase,actual in [('mapped_validated',{key:N.NEW}),('unmapped_source_validated',{})]:
            stage=U('synthetic/formal')
            k,stamp=N.bind('formal',dict(runtime_start=dict(libraries=env)),stage)
            N.audit(k,stamp,env,actual,{},stage)
            assert receipt[-1]['category']==phase
        assert verify.call_count==4
        for bad in [{key:N.NEW},{key:N.OLD,'/etc/x':N.OLD},{key.replace('sss','xx'):N.OLD},{key.replace('usr/lib','tmp'):N.OLD}]:
            denied(lambda:N.registered(bad))
        for wrong in [{key:N.OLD},{key:N.NEW,key+'x':N.NEW}]:
            denied(lambda:N.audit(key,'same',env,wrong,{},stage))
        denied(lambda:N.audit(key,'other',env,{}, {},stage))
        denied(lambda:N.audit(key,'same',env,{},env,stage))
        shared={'NSS':S.enc(receipt[0]),'CLOSED':S.enc(dict(nss=S.sha(S.enc(receipt[0]))))}
        with patch.object(N,'read',lambda p:shared[p.name]):
            N.bind('certificate',dict(runtime_start=dict(libraries=env)),U('synthetic/certificate'))
            shared['CLOSED']=S.enc(dict(nss='0'*64))
            denied(lambda:N.bind('certificate',dict(runtime_start=dict(libraries=env)),U('synthetic/certificate')))
        assert len(receipt)==2
    print('NSS mapped/unmapped, both same path, nine refusals')
    # Run actual compare after per-object binding. Check non-excepted unlisted absence and wrong byte.
    base='/var/tmp/thsxw_mtr_womd07_139_20261210/runtime/'
    pins={base+str(i):'a'*64 for i in range(20728)}
    manifest=''.join(h+'  '+p+'\n' for p,h in pins.items()).encode()
    other='/usr/lib/libother.so'
    run=dict(runtime_start=dict(libraries={key:N.OLD,other:'a'*64}),site_environment=S.sha(S.enc(pins)),gpu=c.live_gpu(),tf32=[False,False])
    def test(actual):
        out=[]
        ev=types.SimpleNamespace(runtime=lambda *a:dict(libraries=actual))
        with patch.dict(sys.modules,evidence=ev),patch.object(N,'Path',U),patch.object(N,'source',return_value=1),patch.object(N,'publish',lambda p,v:out.append(v)),patch.object(S,'publish',lambda p,v:out.append(v)),patch.object(c,'read',lambda p,h:manifest),patch.object(Path,'resolve',lambda p:p.with_name('python3.10')):
            assert c.runtime('07',run,None,Path('fake'),(key,1))==S.sha(S.enc(dict(libraries=actual)))
            assert len(out)==1
    test({key:N.NEW,other:'a'*64});test({other:'a'*64})
    for a in [{key:N.NEW},{key:N.NEW,other:'b'*64},{key:N.NEW,other:'a'*64,'/extra.so':'b'*64}]:denied(lambda:test(a))
    print('runtime actual comparator both categories passed, unrelated missing/wrong/extra refused')
def peer_cases():
    files={peer.CODE/'FILES':peer.PKG,peer.CODE/'grant.json':peer.GRANT}
    def r(p,h=None):
        b=files[p]
        if h is not None:S.need(h==b)
        return b
    with patch.object(peer,'read',r),patch.object(peer,'has',lambda p:p in files):
        assert peer.status()=='wait'
        z={}
        for role in ['formal','certificate']:
            p=peer.BASE/role
            start=files[p/'START']=S.enc(dict(grant=peer.GRANT,seed='08',role=role))
            for k in ['produce','verify']:files[p/(k+'.exit')]=S.enc(dict(rc=0))
            z[role]=dict(role=role,start=S.sha(start),release=False,totals=dict(windows=5858,actions=148468),stages=[dict(rc=0)]*2)
            files[p/'CLOSED']=S.enc(z[role])
            if role=='formal':
                assert peer.eligible(cfg,'active') and not peer.eligible(dict(cfg,during_c=False),'active')
                assert not peer.eligible(cfg,'transition')
                files[peer.BASE/'certificate']=True
                assert not peer.eligible(cfg,'active')
        files[peer.BASE/'CLOSED']=S.enc(dict(grant=peer.GRANT,seed='08',release=False,arms=z))
        files[peer.BASE/'EXIT']=b'0\n'
        assert peer.status()=='wait'
        files[peer.CODE/'EXIT']=b'0\n'
        assert peer.eligible(cfg,'returned') and not peer.eligible(cfg,'active')
        for p in [peer.BASE/'HOLD',peer.CODE/'EXIT',peer.BASE/'certificate/verify.exit',peer.BASE/'CLOSED']:
            with patch.dict(files,{p:b'1\n'}):denied(peer.status)
    print('S08 handback/wait/between, unresolved transition, overlapping start and failure gates passed')
    assert c.bound(749,400000)==447736 and c.bound(750,447736)==862783
    for role,threshold in [('formal',540000),('certificate',1800000)]:
        assert c.enough('07',role,3150786-threshold,cut,cut+1)
        assert not c.enough('07',role,3150786-threshold+1,cut,cut+1)
    print('cumulative boundaries and both time guards passed')
flow()
