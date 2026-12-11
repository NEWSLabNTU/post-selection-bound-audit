"""Exercise release refusal, production coverage and unchanged worker computation."""
import ast
from contextlib import contextmanager
from copy import deepcopy
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import tempfile
import time
from types import SimpleNamespace

TASK=Path(__file__).resolve().parents[1]
ENTRY=TASK/'code/run_cl807_production_candidate.py'
spec=importlib.util.spec_from_file_location('production_candidate',ENTRY)
mod=importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
def need(ok,why):
    if not ok:raise ValueError(why)
sha=sha256(ENTRY.read_bytes()).hexdigest()
doc=dict(schema='cl807-production-release-v1',seed=20261006,scope='production',entry_sha256=sha,
    source_wave_sha256=mod.WAVE_SHA,source_manifest_sha256=mod.MANIFEST_SHA,
    destination=(mod.SOURCE.parent/'production_s20261006_r1').as_posix(),run_name='production_s20261006_r1',
    shares=[[m,a,v] for m,n in (('N1',4),('N1b',4),('N2',2)) for a in range(n) for v in ('R','S')],
    status='DRAFT_NOT_RELEASED',approval_record=None,approval_record_sha256=None)
mod.validate_release(doc,sha,False)
failures=0
for field,value,execute in [('status','DRAFT_NOT_RELEASED',True),('seed',20261007,False),('scope','rehearsal',False),
    ('entry_sha256','0'*64,False),('source_wave_sha256','0'*64,False),('source_manifest_sha256','0'*64,False),
    ('shares',doc['shares'][:-1],False),('destination',str(mod.SOURCE),False),('run_name','wrong',False)]:
    bad=deepcopy(doc);bad[field]=value
    try:mod.validate_release(bad,sha,execute)
    except ValueError:failures+=1
    else:raise ValueError('accepted invalid release '+field)
tree=ast.parse(ENTRY.read_bytes())
production=next(n for n in ast.walk(tree) if isinstance(n,ast.ClassDef) and n.name=='Production')
worker=next(n for n in production.body if isinstance(n,ast.FunctionDef) and n.name=='share_worker')
base_tree=ast.parse((TASK/'code/run_cl807_r2.py').read_bytes())
old=next(n for n in ast.walk(base_tree) if isinstance(n,ast.FunctionDef) and n.name=='share_worker')
call=lambda node:ast.dump(node,include_attributes=False)
for func in ('produce','finish'):
    before=[n for n in ast.walk(old) if isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute) and n.func.attr==func]
    after=[n for n in ast.walk(worker) if isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute) and n.func.attr==func]
    need([call(n) for n in before]==[call(n) for n in after],'numerical producer call changed '+func)
events=[];visited=[];headers=[]
@contextmanager
def gpu(_):yield object(),lambda x:x
class Share:
    def __init__(self,path,header):self.path=path;headers.append(header)
    def produce(self,prepared,forward):visited.append(prepared[0]);return dict(meta=dict(keys=[1])),False
    def finish(self,windows):return []
env=dict(share_plan=lambda scope:doc['shares'] if scope=='production' else [['N1',0,'R']],need=need,
    admit=lambda receipts,binding,ws,scope,shares:need(shares==(doc['shares'] if scope=='production' else [['N1',0,'R']]),'wrong receipt scope'),
    name_share=lambda row:'_'.join(map(str,row)),share_identity=lambda binding,m,a,v,**kw:dict(method=m,version=v,**kw),
    Share=Share,time=SimpleNamespace(monotonic=iter([1.0,2.0]).__next__),disk_guard=lambda _:None,Draws=lambda w,m,a,i:(w,m,a,i),Prepared=lambda d:d,
    event=lambda name,data:events.append((name,data)))
exec(compile(ast.Module(body=[worker],type_ignores=[]),str(ENTRY),'exec'),env)
with tempfile.TemporaryDirectory(dir=TASK/'records') as folder:
    obj=SimpleNamespace(root=Path(folder),binding={},all_sha='all',rehearsal_sha='subset',
        positive_receipts=lambda _: {},control_identity=dict(production_entry_sha256=sha),
        gpu_context=gpu,wids={'a':0,'b':1,'c':2},window=lambda wid:wid)
    env['share_worker'](obj,['N2',1,'S'])
need(visited==['a','b','c'],'full registered window coverage/order')
need(headers[-1]['scope']=='production' and headers[-1]['windows_sha']=='all','production header scope')
print('CL807_PRODUCTION_CANDIDATE_TEST_PASS',json.dumps(dict(release_counterexamples=failures,
    visited=visited,production_header=headers[-1],unchanged_producer_calls=['produce','finish'],GPU_execution=False),sort_keys=True))
template=TASK/'PRODUCTION_RELEASE_TEMPLATE_CL807_S06.json'
with template.open('x',encoding='utf-8') as f:json.dump(doc,f,sort_keys=True,indent=2);f.write('\n')
print('PRODUCTION_TEMPLATE_SHA',sha256(template.read_bytes()).hexdigest())
print('PRODUCTION_ENTRY_SHA',sha)
