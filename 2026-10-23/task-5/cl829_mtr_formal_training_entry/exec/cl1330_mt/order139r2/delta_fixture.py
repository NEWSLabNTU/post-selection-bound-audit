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
def builder():
 # In-memory only. Never pass a synthetic dispatch to the transport.
 body=S.enc(cfg);raw=wire.packet(cfg['package'],body,S.sha(body))
 src=raw.decode().split("<<'INSTALL'\n")[1].split('\nINSTALL\n')[0]
 files=ast.literal_eval(next(n for n in ast.walk(ast.parse(src)) if isinstance(n,ast.Dict)))
 assert files['grant.json']==body and files['FILES']==(D/'FILES').read_bytes()
 assert b'supervisor.py" '+S.sha(body).encode() in files['job.sh'] and b'\r' not in raw
 assert b'{' not in wire.preflight() and raw.split(b'\nINSTALL\n')[-1].count(b'tmux new-session')==1
 assert install.sums({k:v for k,v in files.items() if k!='checksums'})==files['checksums']
 print('package',cfg['package'],'assembly',len(files))
def timing():
 for s,r,t,left in [('07','formal',cut,540000),('08','formal',cut+1,540000),('07','certificate',cut,1528200),('07','certificate',cut+1,1800000)]:
    n=3150786-left
    assert c.enough(s,r,n,cut,t) and not c.enough(s,r,n+1,cut,t)
 assert c.bound(807,481101)==862783 and c.bound(1500,862783)==1278746
 assert c.bound(5858,3150786)==3150786
 assert not c.enough('08','certificate',0,cut,cut-1)
 print('four boundaries incl extra window and cert deferral OK')
def close():
 a={'counts':[5858,3150786],'runtime_end':'a'*64,'pins':{k:'a'*64 for k in ('HEADER.json','RUN_IDENTITY.json','READBACK.json','LEDGER.jsonl')}}
 def arm(r):
    return dict(a,stages=[dict(stage=r+'_'+p,rc=0,pid=i+1,pins={k:v for k,v in a['pins'].items() if i or k!='READBACK.json'},runtime_end='a'*64) for i,p in enumerate(('produce','original_readback'))])
 z=dict(start=closed.START,status='ADMIN_CLOSED',scientific_release=False,exception=dict(production_only=True,science07='NOT_ACCEPTED',
   common='UNRESOLVED',closed=c.PRIOR,C_exit=1,C_end='UNKNOWN'),arms={r:arm(r) for r in ('formal','certificate')})
 with patch.object(closed,'sha',lambda b:c.F):
    closed.validate_close(z)
    for bad in [dict(z,scientific_release=True),dict(z,status='HOLD'),dict(z,exception=dict(z['exception'],C_exit=0))]:
        try:closed.validate_close(bad)
        except ValueError:continue
        raise AssertionError('invalid close allowed')
 print('administrative closure structure and three refusals OK')
def flow():
 root=D.parent/('order139_fixture_'+str(time.time_ns()));root.mkdir()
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
    mock(S,authenticate=lambda *a:cfg,physical=lambda s:None,dest=lambda s:root/s,HOME=root,read=lambda p:p.read_bytes(),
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
builder();timing();close();flow()
