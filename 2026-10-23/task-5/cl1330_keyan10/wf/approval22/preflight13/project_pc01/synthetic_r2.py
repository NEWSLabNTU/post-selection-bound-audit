"""Local proposal test, administrative mock objects, no issuance."""
from pathlib import Path
import runpy,hashlib,types,ast
here=Path(__file__).resolve().parent
p=here/'project_desk.py'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='f272b754431741fb2de20e04a7d505627685363c0381d7ff4c5b7369c73a3409'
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
def try_result(windows=4817,actions=9000,passed=True):
    gate={'pass':passed,'batch_sha256':h(8),'project_pin':dict(windows=windows,actions=actions,
        comparison_sha256=h(23),cache_sha256=h(31),projection_sha256=h(32),common_sha256=h(33),preflight_sha256=h(34))}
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
print('PASS PC synthetic. 10 bound files, both predecessor grants, comparison pin, 28 rejections, no terminal or issue.')
