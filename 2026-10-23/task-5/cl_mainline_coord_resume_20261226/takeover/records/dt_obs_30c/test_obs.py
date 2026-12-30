"""PC-only. Synthetic receipt values. No operational token or remote invocation."""
from pathlib import Path
from hashlib import sha256
import ast, json, sys
from types import ModuleType

D=Path(__file__).resolve().parent
T=D.parents[3]
O=T/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q'
W=O/'step_30a/work'
def sha(b):return sha256(b).hexdigest()
def source(p,pin):
    raw=p.read_bytes()
    assert p.resolve(strict=True)==p and sha(raw)==pin,p.name
    return raw
if not __debug__ or not sys.flags.isolated or not sys.dont_write_bytecode or not sys.flags.utf8_mode:
    raise ValueError('flags')
source(Path(__file__),sys.argv[1])
source(D/'PLAN.txt','e44b0cf2996c8c67ec7854bffaadb08934f19c0a243b62f0967273bf9208a191')
source(D.parents[1]/'DT_BUSINESS_30C_r2.md','a69d760d630416e230055f0699da80316cc7971faa175254565421b57af137c0')
old=source(D.parent/'dt_obs_q5/pid_start_q.py','1fd51b1c0e42d4ada9907bb1edb6c6e4a2c2d8eb8ee41d54d609be5d66b8f602')
previous=source(D.parent/'dt_obs_q5/observe_start_q.py.in','986b1bfe16c59272669d63275fc90b2c79856dbff496ab90b4dc17ff7053c62e')
p=D/'pid_start_q.py'
client=source(p,'5d1c4b3c6f7d980c64ceecc794d6d69945f2e718dddfe2918cefd8e3cfd59a5a')
remote=source(D/'observe_start_q.py.in','ef2769e4bcc894a6204e8ca7baac319406e69ca9f15f6ada0ca9cee295f332dd')
assert remote.replace(b'P12_DT_30A01',b'P12_DT_29Q05')==previous
for orig,new in [["P12_DT_29Q05","P12_DT_30A01"],["P12_DT_29Q_PID_AUDIT05","P12_DT_30A_PID_AUDIT01"],["/step_q5/","/step_30a/"],["binding_q","binding_30a"],["DT29Q5_PID","DT30A1_PID"],["dc9799f0a2b6d5b350bf62e56d5a61a43572b564d5c3fb08c67f4dadd7c0dd56","289a6f8469997476c201015d6de7c1cdcf97918c0d1549647eebdf95d044dbcd"],["986b1bfe16c59272669d63275fc90b2c79856dbff496ab90b4dc17ff7053c62e","ef2769e4bcc894a6204e8ca7baac319406e69ca9f15f6ada0ca9cee295f332dd"]]:
    assert orig.encode() in old
    old=old.replace(orig.encode(),new.encode())
assert old==client
template=ast.parse(remote,feature_version=(3,10))
constants={v.targets[0].id:ast.literal_eval(v.value) for v in template.body if isinstance(v,ast.Assign)}
tree=source(W/'tree_o.py','41aeb69211c1cb8b5de6882c9f093371f404bcca5f02c2dba430c9faff2b8bdb')
assert b"NEW='P12_DT_30A01'" in tree and b"ROOT='/home/thsxw/'+NEW+'/t5'" in tree
pid=ModuleType('pid_start_q')
pid.__file__=str(p)
exec(compile(client,str(p),'exec'),pid.__dict__)
pid.a.z.flags()
assert pid.B==W/'landing_o/step_p/step_q'
assert pid.OBSERVATION_KEY==('DenseTNT','observe-PID','P12_DT_30A01_PID','P12_DT_30A_PID_AUDIT01',1)
assert pid.b.KEY==('DenseTNT','control-supervise','P12_DT_30A01','P12_DT_30A_AUDIT01',2)
entry='/home/thsxw/P12_DT_30A01/t5/'+pid.a.dt.r.REL+'/launch_dense.py'
assert constants==dict(PY=pid.a.dt.r.PYTHON,ENTRY=entry,LABEL=pid.LABEL)
assert b"expected=[PY,'-IB','-X','utf8',ENTRY,role,tag]" in remote
assert b"'--supervise',control" in remote and b"'--p12-meter-worker','DenseTNT'" in remote
print('old originals restored, business and observation distinct, 30A01 root and roles bound')
# Replace the packer before any exercise. This is binary fixture data, not a command.
token=b'\0fixture\nexec \0'
pack=pid.a.dt.bridge.build_clean.pack_o
def stub(head,body,stop,only):
    assert stop=='DT30A1_PID' and only is True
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
    got=dict(operation='P12_DT_30A01_PID',control=ctrl,generation=g,parent_pid=7,parent_tick=10,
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
assert link['key']==dict(cell='DenseTNT',purpose='control-supervise',attempt='P12_DT_30A01',
                         domain='P12_DT_30A_AUDIT01',sequence=2)
assert (link['control'],link['generation'],reply['operation'])==(ctrl,g,pid.LABEL)
print('positive synthetic receipt accepted and linked to business #2')
def reject(case,fn,why):
    try:fn()
    except ValueError as exc:assert exc.args==(why,),case
    else:raise AssertionError(case)
    print(case,'rejected',why)
reject('repeat',lambda:accept(**wire()),'consumed')
for field,value,reason in [('operation','P12_DT_29Q05_PID','pair'),('generation',py,'pair'),
    ('control',py,'pair'),('child_pid',7,'pair'),('child_tick',9,'pair'),('err',b'bad','audit'),
    ('wrong',True,'meta'),('n',2,'meta')]:
    reject(field,lambda:live()(**wire(**{field:value})),reason)
reject('unbound control',lambda:live(py),'control')
print('1 accepted 10 rejected. Packer and wrapper replaced, no real request, journal, grant, station or business use.')
