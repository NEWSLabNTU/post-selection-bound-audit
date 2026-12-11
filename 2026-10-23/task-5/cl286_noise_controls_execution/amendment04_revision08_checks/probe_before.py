"""CL519 step 1: expect wrong reference_predictors after parent cross loading.

Expected before running: child Roles construction must fail with
'resolved import differs'. No role body, prepare, truth source or payload read.
An unexpected success or any truth-related count is a failing check.
"""
from pathlib import Path
import hashlib,json,multiprocessing,os,subprocess,sys

ROOT=Path('/home/thsxw/cl131/cl286_rehearsal241_03')
CODE=ROOT/'amendment04'
HERE=Path(__file__).resolve().parent
COUNTS=dict(truth_sentinel_calls=0,development_h5_opens=0,development_gets=0,forbidden_hdf5_open_attempts=0)

def no_truth(event,args):
    if event=='open' and args and isinstance(args[0],(str,bytes)):
        name=os.fsdecode(args[0]).lower()
        if name.endswith(('.h5','.hdf5')):
            COUNTS['forbidden_hdf5_open_attempts']+=1
            raise AssertionError('CL519 probe forbids HDF5 open: '+name)

sys.addaudithook(no_truth)
sys.path.insert(0,str(CODE))

def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def construct():
    cfg=json.loads((HERE/'production_config.json').read_bytes())
    binding=json.loads((ROOT/'BINDINGS_CL286_TRUTH_v3.json').read_bytes())
    sys.path.insert(0,cfg['paths']['cl131_root'])
    from cl131 import scoring
    class ForbiddenTruth:
        def __init__(self,*args,**kwargs):
            COUNTS['truth_sentinel_calls']+=1
            raise AssertionError('CL519 probe attempted truth construction')
        def get(self,*args,**kwargs):
            COUNTS['development_gets']+=1
            raise AssertionError('CL519 probe attempted truth get')
    scoring.H5Truth=ForbiddenTruth
    from cl286_roles import Roles
    return Roles(cfg,binding),cfg

def child(queue):
    try:
        roles,cfg=construct()
        result=dict(ok=True,reference=sys.modules['reference_predictors'].__file__)
    except BaseException as exc:
        result=dict(ok=False,error=type(exc).__name__+': '+str(exc),reference=getattr(sys.modules.get('reference_predictors'),'__file__',None))
    result.update(counts=dict(COUNTS),sys_path_sha256=hashlib.sha256(json.dumps(sys.path).encode()).hexdigest(),nice=os.getpriority(os.PRIO_PROCESS,0),ionice=subprocess.check_output(['ionice','-p',str(os.getpid())],text=True).strip())
    queue.put(result)

def filesystem_info(cfg):
    rows={}
    for key in ('run','data'):
        desired=Path(cfg['paths'][key])
        probe=desired
        while not probe.exists():
            probe=probe.parent
        stat=probe.stat();space=os.statvfs(probe)
        rows[key]=dict(configured_path=str(desired),configured_path_exists=desired.exists(),queried_existing_path=str(probe.resolve()),st_dev=stat.st_dev,available_bytes=space.f_bavail*space.f_frsize,free_bytes=space.f_bfree*space.f_frsize,df=subprocess.check_output(['df','-B1','--output=source,fstype,size,used,avail,pcent,target',str(probe)],text=True))
    return dict(paths=rows,same_filesystem=rows['run']['st_dev']==rows['data']['st_dev'])

if __name__=='__main__':
    expected=json.loads((HERE/'probe_reference.json').read_bytes())
    actual={name:sha(CODE/name) for name in expected['candidate']}
    assert actual==expected['candidate'],dict(expected=expected['candidate'],actual=actual)
    assert sha(HERE/'production_config.json')==expected['production_config_sha256']
    cfg=json.loads((HERE/'production_config.json').read_bytes())
    capacity=filesystem_info(cfg)
    print(json.dumps(dict(stage='read_only_capacity',result=capacity)),flush=True)
    assert Path(cfg['paths']['scorer']).resolve()!=Path(cfg['paths']['cross_scorer']).resolve()
    roles,cfg=construct()
    baseline=list(sys.path)
    from cl286_runtime import load_module
    old_reference=sys.modules['reference_predictors']
    load_module('reference_predictors',Path(cfg['paths']['cross_scorer'])/'reference_predictors.py')
    try:
        cross_desc=load_module('cl286_rev08_probe_cross_desc',cfg['paths']['cross_desc'])
        cross_scorer=cross_desc.SC.load_ego_scorer(cfg['paths']['cross_scorer'])
    finally:
        sys.modules['reference_predictors']=old_reference
    contaminated=list(sys.path)
    ctx=multiprocessing.get_context('spawn')
    queue=ctx.Queue()
    process=ctx.Process(target=child,args=(queue,))
    process.start()
    result=queue.get(timeout=180)
    process.join(timeout=30)
    output=dict(expected='child fails: resolved import differs',candidate_sha256=actual,production_config_sha256=sha(HERE/'production_config.json'),parent_counts=COUNTS,child=result,child_exit=process.exitcode,parent_sys_path_before=baseline,parent_sys_path_after=contaminated,added_paths=[p for p in contaminated if p not in baseline],path_restored=baseline==contaminated,capacity=capacity,role_bodies_called=0)
    print(json.dumps(output),flush=True)
    assert not process.is_alive(), 'spawn probe did not exit'
    assert process.exitcode==0
    assert not result['ok'] and 'resolved import differs' in result['error'],result
    assert Path(result['reference']).resolve()==(Path(cfg['paths']['cross_scorer'])/'reference_predictors.py').resolve()
    assert not any(COUNTS.values()) and not any(result['counts'].values())
    assert result['nice']==19 and result['ionice']=='best-effort: prio 7'
    print(json.dumps(dict(expected_failure_reproduced=True,all_truth_related_counts_zero=True)),flush=True)
