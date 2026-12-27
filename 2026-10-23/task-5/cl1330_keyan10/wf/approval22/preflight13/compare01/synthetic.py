"""Local proposal test, administrative mock objects, no issuance."""
from pathlib import Path
import runpy,hashlib,types,ast
here=Path(__file__).resolve().parent
p=here/'compare_desk.py'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='d13ecd3472099ce087bd070b3796280f6a0efd1ddf8715e678901bd87b697c33'
d=types.SimpleNamespace(**runpy.run_path(str(p)))
assert not d.I.exists() and __debug__
first,soft=d.basis()
h=lambda x:d.H(str(x).encode())
proof=d.pack(dict(terminal=dict(n=10003),receipt=dict(status='COMPLETE',ended_ns=1,
     wait_rc=0,done=h(1),receipt_sha256=h(2),exit_sha256=h(3))))
# Private in-memory dummy parameters only. No signing, write or network.
f=d.derive(first,soft,proof,h(4),h(5),'2001-01-01T01:01:01+08:00','fixture')
pin=d.H(f['authority/compare01.order'])
g=d.obj(f['authority/compare01.order'])
assert set(f)=={'launch_compare.py','finish_compare.py','authority/compare01.build',
 'authority/compare.json','authority/compare01.order','authority/compare01.s05'}
ns={}
src=ast.parse(f['launch_compare.py'])
body=[x for x in src.body if isinstance(x,ast.FunctionDef) and x.name in ('validate','verify','clean','H','need','exact_names','pack')]
from pathlib import PurePosixPath
import json
ns.update(vars(d.c),R=PurePosixPath('/home/thsxw/wf_nuplan_7b_241_a01'),json=json,hashlib=hashlib)
exec(compile(ast.Module(body=body,type_ignores=[]),'inmemory','exec'),ns)
assert ns['exact_names'](g,pin)=={k:d.H(v) for k,v in f.items()}
assert ns['validate'](f['authority/compare01.order'],pin)==g
assert g['build_accepted_sha256']==d.H(proof) and g['build_receipt_sha256']==h(2) and g['build_exit_sha256']==h(3)
assert d.obj(f['authority/compare.json'])['prior']=={'build':h(1)}
assert g['build_done_sha256']==h(1) and g['accepted']==d.c.ACC
assert not g['truth_join'] and 'accepted_comparison' not in g and g['phase']=='compare'
for op in ('start','status','collect'):
    raw=d.render(f,op,pin,h(6))
    assert raw.startswith(b'set -euo pipefail') and b' -IB ' in raw
    print('memory template',op,len(raw))
def reject(fn):
    try:fn()
    except (ValueError,KeyError):return
    raise AssertionError()
for prop in ('prior_launcher','prior_finish','build_order','inventory','phase','meter_sha256','installation','joint_seal_sha256','truth_join'):
    v=d.pack(dict(g,**{prop:h(99)}))
    reject(lambda:ns['validate'](v,d.H(v)))
begin=dict(status='STARTED',issue=g['issue'],order=pin,placement=h(6),
    began=dict(placement=h(6),order=pin,session=g['issue'],pid=77,began_ns=g['not_before_ns']),
    access=h('oops'),spent=h(7))
reject(lambda:d.checked_start(begin,g,pin))
begin['access']=d.H(d.pack(dict(inventory=g['inventory'],phase='compare',permit=g['permit']))+b'\n')
d.checked_start(begin,g,pin)
def try_result(windows=4817,bits=144510,passed=True):
    gate={'comparison_sha256':h(8),'coverage_sha256':h(9),'windows':windows,'bits_checked':bits,'pass':passed}
    end=dict(begin,status='COMPLETE',checked=gate,exit_sha256=h(10),samples=3,pending=h(11),
             trace_sha256=h(12),summary_sha256=h(13),done=h(14),wait_rc=0,ended_ns=g['expires_ns']+100,pid=78)
    end['receipt_sha256']=d.H(d.pack(end))
    ready=dict(begin,status='READY',receipt_sha256=end['receipt_sha256'])
    d.checked_start(ready,g,pin)
    return d.checked_end(end,begin,ready)
try_result()
reject(lambda:try_result(4816))
reject(lambda:try_result(bits=144509))
reject(lambda:try_result(passed=False))
assert not d.I.exists()
print('PASS administrative synthetic only, six names, 13 rejections, no real build completion, issue or SSH')
