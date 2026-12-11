"""Four predeclared CL519 cases through production run_truth_stage.

before/old PASS; before/distinct expected failure at B2 import, after five
synthetic accesses; after/old PASS; after/distinct PASS. Existing acceptance
numeric/count assertions are unchanged. Input fixtures retain their existing
7 windows / 6 replaceable windows. All executable dependency paths are mapped
to the production config before input generation; only synthetic input/output
paths differ. No hand-written A/B/C ordering exists in this harness.
"""
from pathlib import Path
import argparse,hashlib,importlib.util,json,os,sys,time,traceback

ap=argparse.ArgumentParser()
ap.add_argument('version',choices=['before','after'])
ap.add_argument('fixture',choices=['old','distinct'])
ARGS=ap.parse_args()
ROOT=Path(__file__).resolve().parent
CODE=ROOT/('code_'+ARGS.version)/'amendment04'
CASE=ROOT/'cases'/(ARGS.version+'_'+ARGS.fixture)
OBS=CASE/'observations.jsonl'
PROD=json.loads((ROOT/'production_config.json').read_bytes())
sys.path.insert(0,str(CODE))
sys.path.insert(0,str(ROOT/'test_sources'))
os.environ['CL286_CROSS_SCORER']=PROD['paths']['cross_scorer']
DENIED=[]

def observe(kind,**fields):
    row=dict(kind=kind,pid=os.getpid(),at=time.time(),**fields)
    with OBS.open('a',encoding='utf-8') as stream:
        stream.write(json.dumps(row)+'\n')

def guard(event,args):
    if event!='open' or not args or not isinstance(args[0],(str,bytes)):
        return
    path=Path(os.fsdecode(args[0]))
    value=str(path)
    blocked=path.suffix.lower() in ('.h5','.hdf5') or path.name=='DEV_TRUTH_ACCESS_LOG.md'
    blocked=blocked or value.startswith(PROD['paths']['data']+'/')
    if blocked:
        DENIED.append(value)
        observe('forbidden_open',path=value)
        raise AssertionError('CL519 fixture forbids real data/log access: '+value)

sys.addaudithook(guard)
import h5py
def forbidden_hdf5(*args,**kwargs):
    observe('hdf5_sentinel_call',path=str(args[0]) if args else None)
    raise AssertionError('CL519 fixture forbids any HDF5 handle')
h5py.File=forbidden_hdf5
sys.path.insert(0,PROD['paths']['cl131_root'])
from cl131 import scoring
class ForbiddenTruth:
    def __init__(self,*args,**kwargs):
        observe('truth_sentinel_call')
        raise AssertionError('CL519 fixture attempted production truth')
    def get(self,*args,**kwargs):
        observe('development_get')
        raise AssertionError('CL519 fixture attempted production truth get')
scoring.H5Truth=ForbiddenTruth

fixture_path=ROOT/'test_sources'/('fixture_original.py' if ARGS.fixture=='old' else 'fixture_distinct_scorers.py')
spec=importlib.util.spec_from_file_location('fixture',fixture_path)
F=importlib.util.module_from_spec(spec)
sys.modules['fixture']=F
spec.loader.exec_module(F)
F.HERE=CODE
F.TASK=CODE.parent
F.WORKSPACE=ROOT
OriginalRoles=F.Roles
CODE_KEYS=('cl131_root','forward','desc','desc_wrap','wrap','cross','stat','cross_desc','cross_stat','scorer')
def production_code_paths(cfg,binding):
    # This is the input-builder's one unmeasured Roles object, not a replacement
    # for any production stage or role. The old/new fixture differs only in
    # cross_scorer; normalization preserves that distinction.
    distinct=Path(cfg['paths']['scorer']).resolve()!=Path(cfg['paths']['cross_scorer']).resolve()
    for key in CODE_KEYS:
        cfg['paths'][key]=PROD['paths'][key]
    cfg['paths']['cross_scorer']=PROD['paths']['cross_scorer'] if distinct else PROD['paths']['scorer']
    cfg['dependencies']={cfg['paths'][key]:F.digest(cfg['paths'][key]) for key in ('desc','cross','stat','forward')}
    for path,digest in cfg['dependencies'].items():
        assert digest==PROD['dependencies'][path],path
    observe('fixture_path_mapping',paths=cfg['paths'],windows=cfg['windows'],replaceable=cfg['replaceable'],fixture_capacity=cfg['free_bytes'],production_capacity_unchanged=PROD['free_bytes'])
    return OriginalRoles(cfg,binding)
F.Roles=production_code_paths

from cl286_runtime import Access
original_get=Access.get
seen_first_get=set()
def observe_get(self,wid):
    result=original_get(self,wid)
    role=self.record['role']
    if role not in seen_first_get:
        seen_first_get.add(role)
        observe('first_synthetic_get',role=role,window=str(wid))
    return result
Access.get=observe_get

from multiprocessing.process import BaseProcess
original_start=BaseProcess.start
def observe_spawn(self,*args,**kwargs):
    if getattr(self._target,'__name__','')=='run_role':
        role=self._args[3]
        paths=list(sys.path)
        observe('before_spawn',role=role,sys_path=paths,sys_path_sha256=hashlib.sha256(json.dumps(paths).encode()).hexdigest())
    return original_start(self,*args,**kwargs)
BaseProcess.start=observe_spawn

if __name__=='__main__':
    import acceptance
    import cl286_constructed as CC
    expected_failure=ARGS.version=='before' and ARGS.fixture=='distinct'
    checks=CC.Checks()
    error=None
    try:
        acceptance.whole(checks,CASE/'fixture','success')
    except BaseException as exc:
        error=dict(type=type(exc).__name__,message=str(exc),traceback=traceback.format_exc())
    run=CASE/'fixture/run'
    actual={path.name.split('.')[0]:json.loads(path.read_bytes()) for path in sorted(run.glob('*.actual.json'))}
    observations=[json.loads(line) for line in OBS.read_text(encoding='utf-8').splitlines()]
    forbidden=[row for row in observations if row['kind'] in ('forbidden_open','hdf5_sentinel_call','truth_sentinel_call','development_get')]
    spawns=[row for row in observations if row['kind']=='before_spawn']
    first_gets=[row for row in observations if row['kind']=='first_synthetic_get']
    expected_order=['A1','A2','A3']+[prefix+str(i) for i in range(1,7) for prefix in ('B','C')]
    cross_checkpoints={path.name:json.loads(path.read_bytes()) for path in sorted(run.glob('cross_*.completed.json'))}
    output=dict(version=ARGS.version,fixture=ARGS.fixture,expected_failure=expected_failure,error=error,truth_source_sha256=hashlib.sha256((CODE/'cl286_truth.py').read_bytes()).hexdigest(),fixture_sha256=hashlib.sha256(fixture_path.read_bytes()).hexdigest(),checks=checks.items,roles=actual,spawns=spawns,first_synthetic_gets=first_gets,cross_checkpoints=cross_checkpoints,truth_sentinel_calls=sum(row['kind']=='truth_sentinel_call' for row in forbidden),development_h5_opens=sum(row['kind']=='hdf5_sentinel_call' for row in forbidden),development_gets=sum(row['kind']=='development_get' for row in forbidden),forbidden_open_attempts=sum(row['kind']=='forbidden_open' for row in forbidden),production_code_entry=str(CODE/'cl286_truth.py'),production_order_reimplemented=False)
    with (CASE/'FIRST_RESULT.json').open('x',encoding='utf-8') as stream:json.dump(output,stream,indent=2)
    print(json.dumps(dict(case=CASE.name,expected_failure=expected_failure,error=error,roles={name:{key:value.get(key) for key in ('status','opens','gets','closes','error')} for name,value in actual.items()},checks=len(checks.items),failed_checks=[row for row in checks.items if not row['ok']],forbidden=forbidden)),flush=True)
    assert not forbidden,forbidden
    if expected_failure:
        assert error and 'resolved import differs' in error['message'],error
        assert [row['role'] for row in spawns]==expected_order[:6]
        assert {name for name,value in actual.items() if value['status']=='completed'}=={'A1','A2','A3','B1','C1'}
        assert actual['B2']['status']=='stopped' and actual['B2']['opens']==0 and actual['B2']['gets']==0
        assert len(cross_checkpoints)==1
    else:
        assert error is None,error
        assert checks.items and all(row['ok'] for row in checks.items)
        assert [row['role'] for row in spawns]==expected_order
        assert len(actual)==15 and all(value['status']=='completed' for value in actual.values())
        assert len(cross_checkpoints)==6
        assert any(row['role']=='B3' for row in first_gets)
        if ARGS.version=='after':
            assert len({row['sys_path_sha256'] for row in spawns})==1
    with (CASE/'PASSED.json').open('x',encoding='utf-8') as stream:json.dump(dict(expected_behavior_verified=True,expected_failure=expected_failure,assertion_count=len(checks.items),all_truth_related_counts_zero=True),stream,indent=2)
    print(json.dumps(dict(case=CASE.name,expected_behavior_verified=True,all_truth_related_counts_zero=True)),flush=True)
