"""Isolated writer faults; patch scope is only optional writer execution, never scoring."""
from pathlib import Path
import argparse,contextlib,errno,hashlib,importlib.util,json,os,sys,time,traceback
from types import SimpleNamespace
from unittest.mock import patch
AP=argparse.ArgumentParser();AP.add_argument('fault',choices=['disk_full','memory','rename','capacity','reduced_fail','hard_exit_raw','hard_exit_reduced']);AP.add_argument('root',type=Path)
ARGS=AP.parse_args();C=Path(__file__).resolve().parent;B=Path('/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution');WORK=B.parent
CODE=B/'amendment04_revision12_candidate/amendment04';CASE=ARGS.root/ARGS.fault
sys.path[:0]=[str(CODE),str(B/'amendment04_work/pythonlibs')]
os.environ.update(OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1')
def save(path,value):
    with path.open('x',encoding='utf-8') as f:json.dump(value,f,ensure_ascii=False,indent=2)
def guard(event,args):
    if event=='open' and args and isinstance(args[0],(str,bytes)):
        p=Path(os.fsdecode(args[0]))
        if p.suffix.lower() in ('.h5','.hdf5') or p.name=='DEV_TRUTH_ACCESS_LOG.md':raise AssertionError('real truth/log access forbidden')
sys.addaudithook(guard)
# One append-only scope stream per process, retained beside the matrix record.
scope_file=(C/'records'/('scope_'+CASE.name+'_'+str(os.getpid())+'.jsonl')).open('x', encoding='utf-8', buffering=1)
seen_paths=set()
def scope(event,args):
    if event=='open' and args and isinstance(args[0],(str,bytes)):
        key=(os.fsdecode(args[0]),str(args[1]),str(args[2]))
        if key not in seen_paths:
            seen_paths.add(key)
            scope_file.write(json.dumps(key)+'\n')
sys.addaudithook(scope)

spec=importlib.util.spec_from_file_location('fixture',B/'amendment04_revision08_checks/test_sources/fixture_original.py');F=importlib.util.module_from_spec(spec);sys.modules['fixture']=F;spec.loader.exec_module(F)
F.HERE=CODE;F.TASK=B;F.WORKSPACE=WORK
from identities import observe_modules
observe_modules(C, CASE.name, F, CODE)
T=F.T;original_writer=T.persist_raw_gains;original_reduced=T.persist_role_result
import numpy as np
import h5py
def forbidden_h5(*a,**kw):raise AssertionError('HDF5 forbidden')
h5py.File=forbidden_h5
original_open=Path.open
class FaultStream:
    def __init__(self,stream,hard):self.stream=stream;self.hard=hard
    def __enter__(self):self.stream.__enter__();return self
    def __exit__(self,*a):return self.stream.__exit__(*a)
    def __getattr__(self,name):return getattr(self.stream,name)
    def write(self,body):
        self.stream.write(body[:17]);self.stream.flush()
        if self.hard:os._exit(73)
        raise OSError(errno.ENOSPC,'ENOSPC injected raw write')
def raw_open(path,*a,**kw):
    stream=original_open(path,*a,**kw)
    if '/raw_gains/' in path.as_posix() and path.name.endswith('.tmp'):return FaultStream(stream,ARGS.fault=='hard_exit_raw')
    return stream
def reduced_open(path,*a,**kw):
    stream=original_open(path,*a,**kw)
    if '/continuation/' in path.as_posix() and path.name.endswith('.tmp'):return FaultStream(stream,True)
    return stream
def injected_writer(*a,**kw):
    with (CASE/'writer_calls.jsonl').open('a',encoding='utf-8') as f:f.write(json.dumps(dict(role=a[1],fault=ARGS.fault))+'\n')
    # The second role demonstrates normal continuation after the one injected failure.
    if a[1]!='A1':return original_writer(*a,**kw)
    with contextlib.ExitStack() as stack:
        if ARGS.fault in ('disk_full','hard_exit_raw'):stack.enter_context(patch.object(Path,'open',raw_open))
        elif ARGS.fault=='memory':stack.enter_context(patch.object(np,'concatenate',side_effect=MemoryError('concatenate injected')))
        elif ARGS.fault=='rename':stack.enter_context(patch.object(T.os,'rename',side_effect=OSError('rename injected')))
        elif ARGS.fault=='capacity':stack.enter_context(patch.object(T.shutil,'disk_usage',return_value=SimpleNamespace(free=0)))
        return original_writer(*a,**kw)
def injected_reduced(*a,**kw):
    if ARGS.fault=='reduced_fail':raise OSError('reduced persistence injected')
    if ARGS.fault=='hard_exit_reduced':
        with patch.object(Path,'open',reduced_open):return original_reduced(*a,**kw)
    return original_reduced(*a,**kw)
T.persist_raw_gains=injected_writer;T.persist_role_result=injected_reduced
class Sender:
    def send(self,value):self.value=value
    def close(self):pass
def direct(auth,role,seed,run):
    sender=Sender();T.run_role(sender,auth,F.MemoryRoles,role,seed,None,run);return sender.value

if __name__=='__main__':
    error=None;rows={};result={};base=CASE/'fixture';base.mkdir()
    try:
        auth,cfg,binding=F.make_inputs(base);run=base/'run';run.mkdir()
        if ARGS.fault.startswith('hard_exit'):
            receipt,reduced=T.child_role(auth,F.MemoryRoles,'A1',F.A.SEEDS[0],None,run)
            rows['A1']=receipt
            assert receipt['status']=='stopped' and receipt['child_exitcode']==73,receipt
            assert not (run/'A1.actual.json').exists()
            assert (run/'A1.interrupted.json').is_file()
            result['retained_temporary_paths']=[str(p) for p in (base/'data').rglob('*.tmp')]
            result['parent_interrupted_receipt']=T.load(run/'A1.interrupted.json')
            result['actual_receipt_absent']=True
        else:
            receipt,reduced=direct(auth,'A1',F.A.SEEDS[0],run);rows['A1']=receipt
            if ARGS.fault=='reduced_fail':
                assert receipt['status']=='stopped' and 'continuation payload persistence failed' in receipt['error']
                assert not (CASE/'writer_calls.jsonl').exists()
                assert 'raw_gains' not in receipt
            else:
                assert receipt['status']=='completed',receipt
                raw=receipt['raw_gains'];assert raw['status']=='not_written',raw
                reason={'disk_full':'ENOSPC injected','memory':'MemoryError','rename':'rename injected','capacity':'insufficient free space'}[ARGS.fault]
                assert reason in raw['reason'],raw
                assert not [p for p in (base/'data/raw_gains').rglob('*') if p.is_file()]
                ref=T.load(run/'A1.result.json');assert F.digest(ref['path'])==receipt['resume_result_sha256']==ref['sha256']
                got=T.recover_role_result(run,receipt,cfg,auth);assert got==reduced
                result['reduced_payload_intact']=True
                receipt2,_=direct(auth,'A2',F.A.SEEDS[1],run);rows['A2']=receipt2
                assert receipt2['status']=='completed' and receipt2['raw_gains']['status']=='written',receipt2
                result['subsequent_role_completed']=True
                import cl286_controller as current
                oldpath=B/'amendment04_revision08_candidate/amendment04/cl286_controller.py'
                sp=importlib.util.spec_from_file_location('old_controller',oldpath);old=importlib.util.module_from_spec(sp);sp.loader.exec_module(old)
                for r in (receipt,receipt2):
                    before=old.receipt_text(r).splitlines();after=current.receipt_text(r).splitlines()
                    assert len(before)==len(after)
                    assert [x for x in before if not x.startswith('产物：')]==[x for x in after if not x.startswith('产物：')]
                    product=next(x for x in after if x.startswith('产物：'))
                    assert '约简标量接续文件' in product
                    if r['raw_gains']['status']=='written':
                        for key in ('path','bytes','sha256'):assert str(r['raw_gains'][key]) in product
                    else:assert '未写成' in product and r['raw_gains']['reason'] in product
                for role in ('B1','C1'):
                    r=dict(receipt,role=role,epsilon=.1,epsilon_index=0)
                    assert current.receipt_text(r).encode()==old.receipt_text(r).encode()
                result['receipt_text_exact_except_A_product']=True
    except BaseException as exc:error=dict(type=type(exc).__name__,message=str(exc),traceback=traceback.format_exc())
    save(CASE/'FIRST_RESULT.json',dict(fault=ARGS.fault,receipts=rows,result=result,error=error))
    print(json.dumps(dict(fault=ARGS.fault,error=error,result=result)),flush=True)
    assert error is None,error
    save(CASE/'PASSED.json',dict(fault=ARGS.fault,expected_behavior_verified=True,result=result))
