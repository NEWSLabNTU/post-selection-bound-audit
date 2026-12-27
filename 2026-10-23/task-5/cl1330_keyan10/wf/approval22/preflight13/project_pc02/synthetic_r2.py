"""Local proposal test, administrative mock objects, no issuance."""
from pathlib import Path
import runpy,hashlib,types,ast
here=Path(__file__).resolve().parent
p=here/'project_desk.py'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='38b525fa8f7877ee4dad8bbd52272311899850fe7ddc4d5beeec609b7200cd00'
d=types.SimpleNamespace(**runpy.run_path(str(p)))
assert not d.I.exists() and __debug__
first,prev,soft=d.basis()
h=lambda x:d.H(str(x).encode())
proof=d.pack(dict(terminal=dict(n=10003),receipt=dict(status='COMPLETE',ended_ns=1,
     wait_rc=0,done=h(1),receipt_sha256=h(2),exit_sha256=h(3))))
# Private in-memory dummy parameters only. No signing, write or network.
job=d.old.derive(first,prev,proof,h(4),h(5),'2001-01-01T01:01:01+08:00','fixture')
cmp=d.pack(dict(terminal=dict(n=10006),order=d.H(job['authority/compare01.order']),
    receipt=dict(status='COMPLETE',ended_ns=2,wait_rc=0,done=h(20),receipt_sha256=h(21),exit_sha256=h(22),
        checked={'pass':True,'windows':4817,'bits_checked':144510,'comparison_sha256':h(23)})))
b=dict(stage='project',dev=2065,interval_ms=10000,limit_bytes=137438953472,added_bytes=24*1024**3,
       added_inodes=8192,unreflected_bytes=1000,unreflected_inodes=5)
v=dict(budget=b,screen_bytes=27*1024**3,screen_inodes=110000)
f=d.derive(job,soft,cmp,h(24),h(25),'2001-01-02T01:01:01+08:00','fixture',d.pack(v))
pin=d.H(f['authority/project01.order'])
g=d.obj(f['authority/project01.order'])
assert len(f)==10
assert g['accepted_comparison']==h(23) and g['compare_order']==d.H(job['authority/compare01.order'])
assert g['compare_done_sha256']==h(20) and g['compare_receipt_sha256']==h(21) and g['compare_exit_sha256']==h(22)
assert g['required_free_bytes']==b['added_bytes']+1000 and g['required_inodes']==8197
assert g['log_sha256']==g['compare_accepted_sha256']==d.H(cmp)
ns={}
src=ast.parse(f['launch_project.py'])
body=[x for x in src.body if isinstance(x,ast.FunctionDef) and x.name in ('validate','verify','clean','H','need','exact_names','pack')]
from pathlib import PurePosixPath
import json
ns.update(vars(d.c),R=PurePosixPath('/home/thsxw/wf_nuplan_7b_241_a01'),json=json,hashlib=hashlib)
exec(compile(ast.Module(body=body,type_ignores=[]),'inmemory','exec'),ns)
assert ns['exact_names'](g,pin)=={k:d.H(v) for k,v in f.items()}
assert ns['validate'](f['authority/project01.order'],pin)==g
assert g['build_accepted_sha256']==d.H(proof) and g['build_receipt_sha256']==h(2) and g['build_exit_sha256']==h(3)
assert d.obj(f['authority/project.json'])['prior']=={'build':h(1),'compare':h(20)}
assert g['build_done_sha256']==h(1) and g['accepted']==d.c.ACC
assert not g['truth_join'] and g['phase']=='project'
for op in ('start','status','collect'):
    raw=d.render(f,op,pin,h(6))
    assert raw.startswith(b'set -euo pipefail') and b' -IB ' in raw
    print('memory template',op,len(raw))
count=[0]
def reject(fn):
    count[0]+=1
    try:fn()
    except (ValueError,KeyError):return
    raise AssertionError()
for prop in ('prior_launcher','prior_finish','build_order','inventory','phase','meter_sha256','installation','joint_seal_sha256','truth_join','finish','project_parent_sha256','project_only_sha256','compare_accepted_sha256'):
    negative_order=d.pack(dict(g,**{prop:h(99)}))
    reject(lambda:ns['validate'](negative_order,d.H(negative_order)))
begin=dict(status='STARTED',issue=g['issue'],order=pin,placement=h(6),
    began=dict(placement=h(6),order=pin,session=g['issue'],pid=77,began_ns=g['not_before_ns']),
    access=h('oops'),spent=h(7))
reject(lambda:d.checked_start(begin,g,pin))
begin['access']=d.H(d.pack(dict(inventory=g['inventory'],phase='project',permit=g['permit']))+b'\n')
d.checked_start(begin,g,pin)
def try_result(windows=4817,actions=9000,passed=True,change=None):
    gate={'pass':passed,'batch_sha256':h(8),'project_pin':dict(windows=windows,actions=actions,
        comparison_sha256=h(23),cache_sha256=h(31),projection_sha256=h(32),common_sha256=h(33),preflight_sha256=h(34))}
    gate['manifest_sha256']=h(88)
    if change is not None:change(gate)
    end=dict(begin,status='COMPLETE',checked=gate,exit_sha256=h(10),samples=3,pending=h(11),
             trace_sha256=h(12),summary_sha256=h(13),done=h(14),wait_rc=0,ended_ns=g['expires_ns']+100,pid=78)
    end['receipt_sha256']=d.H(d.pack(end))
    ready=dict(begin,status='READY',receipt_sha256=end['receipt_sha256'])
    d.checked_start(ready,g,pin)
    return d.checked_end(end,begin,ready)
try_result()
reject(lambda:try_result(4816))
reject(lambda:try_result(actions=4816))
reject(lambda:try_result(passed=False))
assert not d.I.exists()
for key,value in [('stage','build'),('dev',3),('added_inodes',4832),('added_bytes',0),('limit_bytes',42),
                  ('interval_ms',0),('unreflected_bytes',-1),('unreflected_inodes',True)]:
    reject(lambda:d.budget_fields(d.pack(dict(v,budget=dict(b,**{key:value})))))
for key,value in [('screen_bytes',b['added_bytes']),('screen_inodes',8192),('excess_field',8)]:
    reject(lambda:d.budget_fields(d.pack(dict(v,**{key:value}))))
assert count[0]==28
reject(lambda:try_result(change=lambda x:x.pop('manifest_sha256')))
reject(lambda:try_result(change=lambda x:x.update(manifest_sha256=x['project_pin']['cache_sha256'])))
reject(lambda:try_result(change=lambda x:x.update(manifest_sha256=h(88)[:-1])))
reject(lambda:try_result(change=lambda x:x['project_pin'].update(manifest_sha256=x['manifest_sha256'])))
assert count[0]==32
print('PASS PC synthetic. 10 bound files, both predecessor grants, comparison pin, 32 rejections, no terminal or issue.')

# Synthetic keys only. Use the original split module and the precise terminal
# assertions of the launcher, without loading a worker or invoking watch.
split_file=here.parents[4]/'wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/split/split.py'
split_bytes=split_file.read_bytes()
assert d.H(split_bytes)=='7f2121a5217c4adacd0ff6788b01dd2a6c918db0da06f6feaa38a25b0a9552f3'
sp=types.ModuleType('local_split')
exec(compile(split_bytes,str(split_file),'exec'),vars(sp))
watch,=[x for x in src.body if isinstance(x,ast.FunctionDef) and x.name=='watch']
stage,=[x for x in watch.body if isinstance(x,ast.Try) and any(isinstance(y,ast.Assign) and isinstance(y.targets[0],ast.Name) and y.targets[0].id=='checked' for y in x.body)]
start,=[i for i,x in enumerate(stage.body) if isinstance(x,ast.Assign) and isinstance(x.targets[0],ast.Name) and x.targets[0].id=='checked']
stop,=[i for i,x in enumerate(stage.body) if isinstance(x,ast.Assign) and isinstance(x.targets[0],ast.Name) and x.targets[0].id=='r']
block=stage.body[start+1:stop]
assert block and all(isinstance(x,(ast.Assign,ast.Expr,ast.For)) for x in block)
check=compile(ast.Module(body=block,type_ignores=[]),'inmemory_termination','exec')
def guard(gate,receipt):
    frame=dict(ns,checked=gate,result=dict(parent=receipt),g=g)
    exec(check,frame)
def canonical(v):
    return hashlib.sha256(json.dumps(v,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False).encode('utf8')).hexdigest()
keys=[['synthetic',i] for i in range(4817)]
rows=[dict(key=k,window_id=canonical(k),shard_sha256=h(('fixture',i))) for i,k in enumerate(keys)]
idx={'schema':'cl787-history-v1','K':31,'slots':32,'windows':rows,
     'bindings':{'projection_sha256':h(300),'window_manifest_sha256':sp.phase_hash(keys)}}
ix=d.H(d.pack(idx)+b'\n')
p0=dict(cache_sha256=ix,windows=len(rows),actions=20413,
        common=dict(sha256=idx['bindings']['window_manifest_sha256']),
        comparison=dict(sha256=g['accepted_comparison']),preflight=dict(sha256=h(310)))
seven=sp.project_pin(p0,idx)
members=sp.cache_members(idx,ix)
manifest=sp.canonical_hash(members)
assert len(seven)==7 and manifest!=ix and len(members)==4818
expected={'cache/INDEX.json':ix}
for j,key in enumerate(keys):
    expected['cache/'+canonical(key)+'.npz']=h(('fixture',j))
assert members==expected and manifest==canonical(expected)
gate={'project_pin':seven,'batch_sha256':h(308),'pass':True,'manifest_sha256':manifest}
parent=dict(manifest_sha256=manifest)
guard(gate,parent)
reject(lambda:guard(dict(gate,manifest_sha256=ix),dict(manifest_sha256=ix)))
reject(lambda:guard(dict(gate,manifest_sha256=h(303)),parent))
reject(lambda:guard({k:v for k,v in gate.items() if k!='manifest_sha256'},parent))
reject(lambda:guard(gate,{}))
reject(lambda:guard(dict(gate,project_pin=dict(seven,manifest_sha256=manifest)),parent))
reject(lambda:guard(dict(gate,manifest_sha256='x'*64),dict(manifest_sha256='x'*64)))
real=sp.handoff_link(d.c.ITEM,d.c.PAIR,'project',h(14),seven,members,[])
def from_receipt(checked,done):
    return canonical(dict(item13=d.c.ITEM,inventory=d.c.PAIR,stage='project',
            origin=241,target=142,done=done,project=checked['project_pin'],
            members=checked['manifest_sha256'],prior=[]))
assert real==from_receipt(gate,h(14))
assert real!=from_receipt(dict(gate,manifest_sha256=ix),h(14))
assert real!=from_receipt(gate,h(15))
assert real!=sp.handoff_link(d.c.ITEM,d.c.PAIR,'project',h(14),seven,dict(list(members.items())[:-1]),[])
assert count[0]==38
assert not d.I.exists()
print('PASS PC launcher checks and desk. 38 rejections total. Original split and independent manifest agree, 4818 members, 7 pin fields.')
print('PASS simulated link from same done and manifest only. Index substitution, omission and altered predecessor distinguished.')
