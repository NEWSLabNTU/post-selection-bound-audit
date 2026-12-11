"""External synthetic-only bootstrap, imported by the saved remote entry."""
from pathlib import Path
import hashlib,importlib.util,json,os,sys,time
ROOT=Path(__file__).resolve().parent
CODE=ROOT/'amendment04'
PROD=json.loads((ROOT/'production_config.json').read_bytes())
sys.path[:0]=[str(CODE),str(ROOT/'test_sources')]
os.environ.update(OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1',CL286_CROSS_SCORER=PROD['paths']['cross_scorer'])
OBS=ROOT/'fixture_observations.jsonl'
def observe(kind,**fields):
    with OBS.open('a',encoding='utf-8') as f:f.write(json.dumps(dict(kind=kind,pid=os.getpid(),at=time.time(),**fields))+'\n')
def guard(event,args):
    if event=='open' and args and isinstance(args[0],(str,bytes)):
        p=Path(os.fsdecode(args[0]))
        if p.suffix.lower() in ('.h5','.hdf5') or p.name=='DEV_TRUTH_ACCESS_LOG.md' or str(p).startswith(PROD['paths']['data']+'/'):
            observe('forbidden_open',path=str(p));raise AssertionError('real H5/data/log forbidden')
sys.addaudithook(guard)
import h5py
def forbidden_h5(*a,**k):
    observe('hdf5_sentinel');raise AssertionError('HDF5 forbidden')
h5py.File=forbidden_h5
sys.path.insert(0,PROD['paths']['cl131_root'])
from cl131 import scoring
class ForbiddenTruth:
    def __init__(self,*a,**k):
        observe('truth_sentinel');raise AssertionError('production truth forbidden')
scoring.H5Truth=ForbiddenTruth
spec=importlib.util.spec_from_file_location('fixture',ROOT/'test_sources/fixture_distinct_scorers.py')
F=importlib.util.module_from_spec(spec);sys.modules['fixture']=F;spec.loader.exec_module(F)
F.HERE=CODE;F.TASK=ROOT;F.WORKSPACE=ROOT
from multiprocessing.process import BaseProcess
original_start=BaseProcess.start
def watched_start(self,*a,**k):
    if getattr(self._target,'__name__','')=='run_role':
        observe('before_spawn',role=self._args[3],sys_path_sha256=hashlib.sha256(json.dumps(list(sys.path)).encode()).hexdigest())
    return original_start(self,*a,**k)
BaseProcess.start=watched_start
T=F.T
original_run=T.run_truth_stage
def synthetic_run(*a,**k):
    k['create_roles']=F.MemoryRoles
    return original_run(*a,**k)
T.run_truth_stage=synthetic_run
original_detached=T.detached_argv
def synthetic_detached(*a,**k):
    argv=original_detached(*a,**k)
    assert Path(argv[2])==CODE/'cl286_truth.py'
    argv[2]=str(ROOT/'p2_remote_entry.py')
    return argv
T.detached_argv=synthetic_detached
