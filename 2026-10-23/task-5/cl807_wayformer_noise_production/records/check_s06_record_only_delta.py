"""Three focused checks of the changed threshold action; no model or GPU calls."""
import ast,importlib.util,json,sys,threading,time
from pathlib import Path
from tempfile import TemporaryDirectory

task=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(task.parent/'cl471_wayformer_training/cl787_stage_a'))
def load(name,path):
    spec=importlib.util.spec_from_file_location(name,path)
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);return module
control=load('record',task/'code/cl807_mtr_record_r4.py')
control.GUARD=task.parent/'cl788_wayformer_ledger_stage_b/code/gpu_rehearsal_r4.py'
guard=load('original_guard',control.GUARD)
def definition(text,name):return next(n for n in ast.parse(text).body if isinstance(n,ast.FunctionDef) and n.name==name)
old=(task/'code/cl807_mtr_control_r1.py').read_text()
new=(task/'code/cl807_mtr_record_r4.py').read_text()
for name in ('identity','capture','validate_sample','kernels'):
    assert ast.dump(definition(old,name))==ast.dump(definition(new,name))
with TemporaryDirectory(prefix='cl807_record_') as d:
    root=Path(d);timing=root/'timing.jsonl'
    timing.write_bytes(b''.join((json.dumps(dict(batch_s=1.2,epoch=7))+'\n').encode() for _ in range(60)))
    st=timing.stat();checks=[]
    doc=dict(pid=1,pid_start_ticks='fixture',run_id='fixture',timing_path=str(timing),timing_device=st.st_dev,timing_inode=st.st_ino)
    base=dict(pid=1,pid_start_ticks='fixture',run_id='fixture',baseline=dict(median_batch_s=1.,end_offset=0))
    control.identity=lambda doc,full=True:checks.append('identity')
    sample,ratio,exceeded=control.validate_sample(doc,base)
    assert ratio==1.2 and exceeded is True
    gpu_context=definition(new,'gpu_context')
    assert not any(isinstance(n,ast.If) and isinstance(n.test,ast.Name) and n.test.id=='exceeded' for n in ast.walk(gpu_context))
    print('PASS admission_keeps_original_1_20_ratio_and_excess_without_threshold_rejection')
    monitor=guard.GPURehearsal('fixture',dict(destination=str(root),training_watch=dict(gpu_receipt=str(root/'sample.gpu.json'))))
    monitor.baseline=base['baseline'];monitor.path=timing;monitor.identity=(st.st_dev,st.st_ino)
    monitor.observed=control.record_only_observer(monitor.observed,lambda:checks.append('identity'))
    waits=iter((False,True));aborts=[]
    class OneCycle:
        def wait(self,seconds):assert seconds==2;return next(waits)
    monitor.done=OneCycle();monitor.abort=lambda reason:aborts.append(reason)
    monitor.monitor()
    assert not aborts and monitor.samples[-1]['guard_exceeded'] is True and monitor.samples[-1]['ratio']==1.2
    monitor.done=threading.Event();monitor.started='fixture';monitor.timer=time.perf_counter()
    monitor.__exit__(None,None,None)
    receipt=json.loads((root/'sample.gpu.json').read_bytes())
    assert receipt['status']=='pass' and all(r['guard_exceeded'] for r in receipt['during'])
    print('PASS runtime_and_terminal_original_monitor_record_excess_without_abort')
    def changed():raise ValueError('protected identity changed')
    observed=control.record_only_observer(lambda:True,changed)
    try:observed()
    except ValueError:pass
    else:raise AssertionError('identity error swallowed')
    print('PASS_identity_and_other_original_comparison_functions_preserved')
print('CL807_S06_RECORD_ONLY_DELTA_PASS checks=3 GPU_forward_calls=0')
