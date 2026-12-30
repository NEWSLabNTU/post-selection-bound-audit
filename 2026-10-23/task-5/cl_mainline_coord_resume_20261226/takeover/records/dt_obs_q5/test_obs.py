"""PC-only. Synthetic receipt values. No operational token or remote invocation."""
from pathlib import Path
from hashlib import sha256
import ast, json, sys
from types import ModuleType

D=Path(__file__).resolve().parent
T=D.parents[3]
O=T/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q'
W=O/'step_q5/work'
def sha(b):return sha256(b).hexdigest()
def source(p,pin):
    raw=p.read_bytes()
    assert p.resolve(strict=True)==p and sha(raw)==pin,p.name
    return raw
if not __debug__ or not sys.flags.isolated or not sys.dont_write_bytecode or not sys.flags.utf8_mode:
    raise ValueError('flags')
source(Path(__file__),sys.argv[1])
source(D/'PLAN.txt','d0e172f4eba8efdaa94adf5008f5ba12d69fa75097610bd2de20670ffb17e957')
source(D.parents[1]/'DT_OBSERVE_PID_29Q_r2.md','ea4e4686e5ed5cdf3fccb05c2f6f00fbcadf00d38d80c0b4c539949bca1ebc1e')
source(D.parents[1]/'DT_BUSINESS_29Q05_r2.md','8330c8c471c491f534a82668ddd8be5f09d29cb1df6f0707738d2902973dcd84')
old=source(O/'pid_start_q.py','3fc3720628fa53f3d230829f7dcd326fbaf15900fd3f990043d3dc0fa4454186')
previous=source(O/'observe_start_q.py.in','176b54f670787356b140fdb3d6a4d60416c65717a17b91079911928185d6f299')
p=D/'pid_start_q.py'
client=source(p,'1fd51b1c0e42d4ada9907bb1edb6c6e4a2c2d8eb8ee41d54d609be5d66b8f602')
remote=source(D/'observe_start_q.py.in','986b1bfe16c59272669d63275fc90b2c79856dbff496ab90b4dc17ff7053c62e')
assert remote.replace(b'P12_DT_29Q05_PID',b'P12_DT_29P01_PID').replace(b'P12_DT_29Q05',b'P12_DT_29O01')==previous
rev=b''.join(s for s in client.splitlines(keepends=True) if not s.startswith((b'OBSERVATION_KEY=',b'B=D.parents')))
for a,b in [(sha(remote),sha(previous)),('dc9799f0a2b6d5b350bf62e56d5a61a43572b564d5c3fb08c67f4dadd7c0dd56',
    'f50781397bc2cd418306bb13541885e644ddb3b0f91fed825e3d1ab02173acc2'),
    ('P12_DT_29Q05_PID','P12_DT_29P01_PID'),("source=B/","source=D/"),('str(B)','str(D)'),
    ('DT29Q5_PID','DT29Q_PID')]:
    assert rev.count(a.encode())==1
    rev=rev.replace(a.encode(),b.encode())
assert rev==old
template=ast.parse(remote,feature_version=(3,10))
constants={v.targets[0].id:ast.literal_eval(v.value) for v in template.body if isinstance(v,ast.Assign)}
tree=source(W/'tree_o.py','bc7babc9e315ad7d62bfd9692dbf9489cbeb1200bd47c81bcc112a531594aaf0')
assert b"NEW='P12_DT_29Q05'" in tree and b"ROOT='/home/thsxw/'+NEW+'/t5'" in tree
pid=ModuleType('pid_start_q')
pid.__file__=str(p)
exec(compile(client,str(p),'exec'),pid.__dict__)
pid.a.z.flags()
assert pid.B==W/'landing_o/step_p/step_q'
assert pid.OBSERVATION_KEY==('DenseTNT','observe-PID','P12_DT_29Q05_PID','P12_DT_29Q_PID_AUDIT05',1)
assert pid.b.KEY==('DenseTNT','control-supervise','P12_DT_29Q05','P12_DT_29Q_AUDIT05',2)
entry='/home/thsxw/P12_DT_29Q05/t5/'+pid.a.dt.r.REL+'/launch_dense.py'
assert constants==dict(PY=pid.a.dt.r.PYTHON,ENTRY=entry,LABEL=pid.LABEL)
assert b"expected=[PY,'-IB','-X','utf8',ENTRY,role,tag]" in remote
assert b"'--supervise',control" in remote and b"'--p12-meter-worker','DenseTNT'" in remote
print('old originals restored, business and observation distinct, Q05 root and roles bound')
# Replace the packer before any exercise. This is binary fixture data, not a command.
token=b'\0fixture\nexec \0'
pack=pid.a.dt.bridge.build_clean.pack_o
def stub(head,body,stop,only):
    assert stop=='DT29Q5_PID' and only is True
    return token
def dummy_check(value):
    assert value is token
pack.compile_command=stub
pack.wrapper_check=dummy_check
g=sha(b'fake-generation')
py=sha(b'fake-python')
def data(obj):return json.dumps(obj,sort_keys=True,separators=(',',':')).encode()
fake=data(dict(task=pid.a.dt.e.OP,interpreter=py,generation=g,entry=pid.a.dt.r.ENTRY))
ctrl=sha(fake)
def live(control_pin=ctrl):
    cmd,accept=pid.prepare(approved=fake,control_pin=control_pin,python_pin=py,generation=g)
    assert cmd is token
    return accept
def wire(**changes):
    n=changes.pop('n',1)
    err=changes.pop('err',b'')
    wrong=changes.pop('wrong',False)
    got=dict(operation='P12_DT_29Q05_PID',control=ctrl,generation=g,parent_pid=7,parent_tick=10,
             child_pid=8,child_tick=11)
    got.update(changes)
    out=data(got)+b'\n'
    m=dict(n=n,host='10.4.42.241',start='2001-01-01T00:00:00+08:00',
           end='2001-01-01T00:00:01+08:00',rc=0,request_sha256=sha(token),
           stdout_sha256=sha(out),stderr_sha256=sha(err))
    group={'request.txt':token.replace(b'\n',b'\r\n'),'stdout.txt':out,'stderr.txt':err,
           'meta.json':json.dumps(m,indent=1).replace('\n','\r\n').encode()}
    return dict(authorized_request_pin=sha(token),outer=0,group=group,
                raw_index=(json.dumps(m)+'\r\n').encode()+(b'!' if wrong else b''))
accept=live()
link,reply=accept(**wire())
assert link['key']==dict(cell='DenseTNT',purpose='control-supervise',attempt='P12_DT_29Q05',
                         domain='P12_DT_29Q_AUDIT05',sequence=2)
assert (link['control'],link['generation'],reply['operation'])==(ctrl,g,pid.LABEL)
print('positive synthetic receipt accepted and linked to business #2')
def reject(case,fn,why):
    try:fn()
    except ValueError as exc:assert exc.args==(why,),case
    else:raise AssertionError(case)
    print(case,'rejected',why)
reject('repeat',lambda:accept(**wire()),'consumed')
for field,value,reason in [('operation','P12_DT_29P01_PID','pair'),('generation',py,'pair'),
    ('control',py,'pair'),('child_pid',7,'pair'),('child_tick',9,'pair'),('err',b'bad','audit'),
    ('wrong',True,'meta'),('n',2,'meta')]:
    reject(field,lambda:live()(**wire(**{field:value})),reason)
reject('unbound control',lambda:live(py),'control')
print('1 accepted 10 rejected. Packer and wrapper replaced, no real request, journal, grant, station or business use.')
