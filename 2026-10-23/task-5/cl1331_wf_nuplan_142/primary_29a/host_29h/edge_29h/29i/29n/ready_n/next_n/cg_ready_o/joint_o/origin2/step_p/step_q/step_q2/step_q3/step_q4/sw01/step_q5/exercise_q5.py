"""Offline delta only. Memory doubles at the owner read, role load and channel constructor.
No real grants, socket creation, worker, station, administrative root or business entry.
"""
import csv
import hashlib
import json
from pathlib import Path
import sys
from types import ModuleType, SimpleNamespace

D = Path(__file__).resolve().parent
Q = D.parents[2]
T = Path.cwd()
L = T / 'cl131_post_seed2_tools/phase_b/ssh_log/12863_10.4.42.241'
ME = Path(__file__).resolve()
LINK = D/'link_q5.py'
PLAN = D/'PLAN_Q5.tsv'


def sha(b):
    return hashlib.sha256(b).hexdigest()


def check(label, got, expected):
    print(label, 'observed', got, 'expected', expected, flush=True)
    if got != expected:
        raise AssertionError(label)


def read(p, pin):
    raw = p.read_bytes()
    check('input '+p.name, sha(raw),pin)
    return raw


def load(name, buf):
    mod = ModuleType(name)
    exec(compile(buf, name+'.py','exec',dont_inherit=True),vars(mod))
    return mod


test_pin, plan_pin = sys.argv[1:]
read(ME,test_pin)
rows=list(csv.DictReader(read(PLAN,plan_pin).decode('utf-8-sig').splitlines(),delimiter='\t'))
check('planned IDs',[r['id'] for r in rows],['Q'+str(i) for i in range(51,61)])
check('test in plan',{r['checker'] for r in rows},{test_pin})
link_bytes=read(LINK,'4a331a47ab6430e845d50aaf8a79004c48712a6c0a1fd9337a1a314588bfa30a')
check('module in plan',{r['link'] for r in rows},{sha(link_bytes)})
frame=read(L/'stdout.txt','077ce03045789ee410caed0ce90b1de54cb0240061635dc0822acdb314573a38')
meta=json.loads(read(L/'meta.json','48ed97e81f6f5aacc22dd668ec5fcb5c44b0d8313de4144c6c8d2a0acd8a839e'))
err=read(L/'stderr.txt','e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855')
check('one original receipt',(meta['n'],meta['host'],meta['rc'],meta['stdout_sha256'],
      meta['stderr_sha256'],len(err)),(12863,'10.4.42.241',0,sha(frame),sha(b''),0))
idx=read(Q/'MANIFEST_Q2.json','47a7afc66bf2afe395daf1ffb5a329af1ef67935aa87270e68341a0e13cee542')
route=read(Q/'routes_q3.py','de3662025f60d53da2c5fb579886b10e5972e873b047a5e166188cb6ba325bec')
si=read(Q/'oversight'/'MODULES_Q2.sha256','09029e5bd3db09021c4eb28934028338aa25dcf428f426a09b8e693b175d514f')
host={k:read(Q/'program'/k,pin) for k,n,pin in json.loads(idx)['modules']}
ctrl={k:pin for pin,k in (row.split() for row in si.decode('ascii').splitlines())}
four={k:read(Q/'oversight'/k,ctrl[k]) for k in ('linux_q.py','local29p.py','bounded_q.py','live_q2.py')}
full={k:(four[k] if k in four else host[k]) for k in ctrl}
roots=(json.loads(idx)['root'],'/invented/software-for-oversight')
# Only the actual data-free credential checker and its value class are used.
# The unneeded junction dependency is inert in this isolated fixture process.
for key in ('cg_supervisor_o','origin_ready','joint_o','custody2'):
    check('fixture clean '+key,key in sys.modules,False)
    sys.modules[key] = ModuleType(key) if key=='joint_o' else load(key,host[key+'.py'])
custody=sys.modules['custody2']
Hold=sys.modules['cg_supervisor_o'].Hold

def case(tag,bad):
    api=load('offline_boundary',link_bytes)
    initial=['/invented/isolated']
    api.sys=SimpleNamespace(path=initial.copy())
    role={'Q53':'child','Q54':'source','Q56':'holder','Q59':'source'}.get(tag,'parent')
    blobs=(full if tag=='Q52' else four).copy()
    observed=roots
    peer_uid=301
    if tag=='Q54':
        blobs['holder_o.py']=host['holder_o.py']
    if bad:
        if tag=='Q52':
            k='joint_o.py'
            blobs[k]=bytes([blobs[k][0]^1])+blobs[k][1:]
        elif tag=='Q53':
            del blobs['linux_q.py']
        elif tag=='Q54':
            blobs['extra.py']=b'x'
        elif tag=='Q55':
            observed=('/invented/different',roots[1])
        elif tag=='Q58':
            peer_uid=101
    ind=None if role=='holder' and not bad else (si,blobs)
    pins={'control':(6001,201,11),'vault':(6002,peer_uid,12),'observer':(6003,401,13)}
    sockets=object()
    process=(101,102,pins,sockets) if role in ('parent','child') or (bad and tag=='Q59') else None
    events=[]
    class ChannelDouble:
        pass
    def channels(*,operator,supervisor,peers,sockets):
        check('fresh pins',(operator,supervisor,{k:(v.pid,v.uid,v.gid) for k,v in peers.items()}),
              (101,102,pins))
        check('private handoff',sockets is process[3],True)
        custody.check_roles(operator,supervisor,peers)
        events.append('channels')
        return object() if tag=='Q60' and bad else ChannelDouble()
    peer=SimpleNamespace(channels=channels)
    holder=object()
    graph={'custody2':SimpleNamespace(ROLES=custody.ROLES,Peer=custody.Peer,Channels=ChannelDouble)}
    runtime='d'*64
    callback_a, callback_b=object(),object()
    def owner(*,index,expected,installation):
        check('one readback route',(index==idx,expected,installation==frame),(True,sha(idx),True))
        events.append('read')
        return host
    def activate(**kw):
        check('actual host call',kw==dict(role=role,index=idx,files=host,expected=sha(idx),
              installation=frame,runtime=runtime,attest=callback_a),True)
        events.append('activate')
        api.sys.path.append('/invented/LIB')
        if tag=='Q57' and bad:
            api.sys.path.append('/invented/unknown')
        return graph
    def bind(**kw):
        check('only four passed',kw==dict(role=role,runtime=runtime,approved=roots,actual=roots,
              index=idx,files=host,graph=graph,addition=None if role=='holder' else (si,four),
              attest=callback_b),True)
        events.append('bind')
        return holder, None if role=='holder' else peer
    real_module=api._module
    def fixture(raw,name,expected):
        unit=real_module(raw,name,expected)
        if name=='host_q2':
            unit.read_image=owner
            unit.activate=activate
            unit.LIB='/invented/LIB'
        elif name=='routes_q3':
            unit.bind=bind
        else:
            raise AssertionError(name)
        return unit
    api._module=fixture
    if tag=='Q51':
        raw=frame[:-1]+b' ' if bad else frame
        got=api.read_program(installation=raw,index=idx,host_bytes=host['host_q2.py'])
        check('owner returns original',got is host and events==['read'],True)
        return
    h,p,c,f=api.connect(role=role,runtime=runtime,installation=frame,index=idx,files=host,
        route_bytes=route,approved=roots,actual=observed,independent=ind,
        attest_loaded=callback_a,attest_origins=callback_b,process=process)
    endpoint=role in ('parent','child')
    check('disposition',(h is holder,p is peer,type(c) is ChannelDouble,callable(f)),
          (True,role!='holder',endpoint,role=='child'))
    check('call order',events,['activate','bind']+(['channels'] if endpoint else []))
    check('path after',api.sys.path,initial if role=='parent' else initial+['/invented/LIB'])

for row in rows:
    case(row['id'],False)
    check(row['id']+' positive','return','return')
    outcome='unexpected return'
    try:
        case(row['id'],True)
    except (ValueError,RuntimeError,Hold) as stopped:
        outcome=str(stopped)
    check(row['id']+' rejection',outcome,row['refuse'])
read(ME,test_pin)
read(PLAN,plan_pin)
read(LINK,sha(link_bytes))
print('PASS 10 positive, 10 single-field negative. PC only. No real authority or business.')
