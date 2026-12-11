"""Local counterexamples and original worker AST equivalence; no GPU or trainer."""
import ast
from copy import deepcopy
from hashlib import sha256
import importlib.util,json,os
from pathlib import Path
import tempfile,time

t=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('mtr_control',t/'code/cl807_mtr_control_r1.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
m.GUARD=t.parent/'cl788_wayformer_ledger_stage_b/code/gpu_rehearsal_r4.py'
k=m.kernels()
assert (k['WINDOW_ROWS'],k['POLL_SECONDS'],k['EXCESS_RATIO'])==(60,2,1.10)
assert k['guard_decision']({'median_batch_s':1.},{'median_batch_s':1.10})==(1.10,False)
assert k['guard_decision']({'median_batch_s':1.},{'median_batch_s':1.1001})==(1.1001,True)
assert k['guard_decision']({'median_batch_s':1.},{'median_batch_s':None})==(None,False)
cases=3
old=ast.parse((t/'code/run_cl807_production_candidate.py').read_bytes())
new=ast.parse((t/'code/run_cl807_production_mtr_r2.py').read_bytes())
method=lambda tree:next(n for n in ast.walk(tree) if isinstance(n,ast.FunctionDef) and n.name=='share_worker')
assert ast.dump(method(old),include_attributes=False)==ast.dump(method(new),include_attributes=False)
def refuse(fn):
    global cases
    try:fn()
    except (ValueError,FileNotFoundError):cases+=1
    else:raise ValueError('invalid control accepted')
with tempfile.TemporaryDirectory(dir=t/'records') as folder:
    root=Path(folder)
    path=root/'timing.jsonl'
    def put(values,mode):
        with path.open(mode) as f:
            for x in values:f.write(json.dumps(dict(epoch=7,batch_s=x))+'\n')
    put([1.]*60,'w')
    st=path.stat()
    doc=dict(pid=1,pid_start_ticks='1',run_id='fixed',timing_path=str(path),timing_device=st.st_dev,timing_inode=st.st_ino)
    real_identity=m.identity
    m.identity=lambda *args,**kwargs:None
    base=m.capture(doc)
    put([1.10]*60,'a')
    sample,ratio,exceeded=m.validate_sample(doc,base)
    assert ratio==1.10 and not exceeded and sample['rows']==60
    put([1.1001]*60,'a')
    assert m.validate_sample(doc,base)[2] is True
    bad=deepcopy(base);bad['pid_start_ticks']='reused'
    refuse(lambda:m.validate_sample(doc,bad))
    bad=deepcopy(doc);bad['timing_inode']+=1
    refuse(lambda:m.validate_sample(bad,base))
    put([float('nan')],'a')
    refuse(lambda:m.validate_sample(doc,base))
    put([1.]*60,'w')
    oldtime=m.time.time;m.time.time=lambda:oldtime()+61
    refuse(lambda:m.capture(doc))
    m.time.time=oldtime
    m.identity=lambda *a,**kw:(_ for _ in ()).throw(ValueError('PID replaced'))
    refuse(lambda:m.capture(doc))
    m.identity=real_identity
print('CL807_MTR_CONTROL_TEST_PASS',json.dumps(dict(checks=cases+3,original_guard_definitions_SHA=m.GUARD_SHA,
    threshold=1.10,window_rows=60,poll_seconds=2,worker_AST_identical=True,GPU_calls=0,training_process_calls=0),sort_keys=True))
