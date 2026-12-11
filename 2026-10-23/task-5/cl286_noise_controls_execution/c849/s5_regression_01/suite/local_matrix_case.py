"""Original revision08 fixture matrix, on Linux synthetic storage; expectations fixed in TEST_PLAN."""
from pathlib import Path
import argparse, hashlib, importlib.util, json, os, sys, time, traceback, zipfile
AP=argparse.ArgumentParser(); AP.add_argument('version',choices=['rev07','rev08','rev09','rev10','rev11','rev12']); AP.add_argument('fixture',choices=['old','distinct']); AP.add_argument('root',type=Path)
ARGS=AP.parse_args(); C=Path(__file__).resolve().parent; BASE=Path('/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution'); WORK=BASE.parent
CODE=BASE/({'rev07':'amendment04','rev08':'amendment04_revision08_candidate/amendment04','rev09':'amendment04_revision09_candidate_r1/amendment04','rev10':'amendment04_revision10_candidate/amendment04','rev11':'amendment04_revision11_candidate/amendment04','rev12':'amendment04_revision12_candidate/amendment04'}[ARGS.version])
CASE=ARGS.root/(ARGS.version+'_'+ARGS.fixture); OBS=CASE/'observations.jsonl'
SOURCES=BASE/'amendment04_revision08_checks/test_sources'
sys.path[:0]=[str(CODE),str(BASE/'amendment04_work/pythonlibs'),str(SOURCES)]
os.environ.update(OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1',CL286_CROSS_SCORER=str(ARGS.root/'cross_scorer'))
def save(path,value):
    with path.open('x',encoding='utf-8') as f:json.dump(value,f,ensure_ascii=False,indent=2)
def observe(kind,**fields):
    with OBS.open('a',encoding='utf-8') as f:f.write(json.dumps(dict(kind=kind,pid=os.getpid(),at=time.time(),**fields))+'\n')
def guard(event,args):
    if event=='open' and args and isinstance(args[0],(str,bytes)):
        p=Path(os.fsdecode(args[0]))
        if p.suffix.lower() in ('.h5','.hdf5') or p.name=='DEV_TRUTH_ACCESS_LOG.md':
            observe('forbidden_open',path=str(p)); raise AssertionError('real H5/log access forbidden')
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
import h5py
def forbidden_h5(*args,**kwargs):
    observe('hdf5_sentinel');raise AssertionError('HDF5 forbidden')
h5py.File=forbidden_h5
sys.path.insert(0,str(WORK/'cl131_post_seed2_tools/tools'))
from cl131 import scoring
class ForbiddenTruth:
    def __init__(self,*args,**kwargs):
        observe('truth_sentinel');raise AssertionError('production truth forbidden')
scoring.H5Truth=ForbiddenTruth
fixture_path=SOURCES/('fixture_original.py' if ARGS.fixture=='old' else 'fixture_distinct_scorers.py')
spec=importlib.util.spec_from_file_location('fixture',fixture_path); F=importlib.util.module_from_spec(spec);sys.modules['fixture']=F;spec.loader.exec_module(F)
F.HERE=CODE;F.TASK=BASE;F.WORKSPACE=WORK
from identities import observe_modules
observe_modules(C, CASE.name, F, CODE)
from cl286_runtime import Access
original_get=Access.get; seen=set()
def watched_get(self,wid):
    result=original_get(self,wid)
    if self.record['role'] not in seen:
        seen.add(self.record['role']);observe('first_synthetic_get',role=self.record['role'],window=wid)
    return result
Access.get=watched_get
from multiprocessing.process import BaseProcess
original_start=BaseProcess.start
def watched_start(self,*a,**kw):
    if getattr(self._target,'__name__','')=='run_role':
        paths=list(sys.path);observe('before_spawn',role=self._args[3],sys_path=paths,sys_path_sha256=hashlib.sha256(json.dumps(paths).encode()).hexdigest())
    return original_start(self,*a,**kw)
BaseProcess.start=watched_start
import cl286_constructed as CC
class StrictChecks(CC.Checks):
    def eq(self,*a,**kw):
        result=super().eq(*a,**kw)
        if not result:raise AssertionError(self.items[-1])
        return result
    def true(self,*a,**kw):
        result=super().true(*a,**kw)
        if not result:raise AssertionError(self.items[-1])
        return result

def raw_checks(checks,run,cfg,binding):
    import numpy as np
    roles=F.Roles(cfg,binding);A=F.A
    slices=metrics=0
    for ri,seed in enumerate(A.SEEDS,1):
        role='A'+str(ri);receipt=F.T.load(run/(role+'.actual.json'));raw=receipt['raw_gains']
        assert raw['status']=='written',raw
        path=Path(raw['path']);assert raw['bytes']==path.stat().st_size and raw['sha256']==F.digest(path)
        with zipfile.ZipFile(path) as z:assert all(i.compress_type==zipfile.ZIP_STORED for i in z.infolist())
        reduced=F.T.load(F.T.load(run/(role+'.result.json'))['path'])
        rows={(row['method'],row['index']):row['values'] for row in reduced['rows']}
        windows=roles.roster(seed);order=sorted(windows,key=A.utf8);positive=[w for w in order if int(windows[w]['L_w'])>0]
        formal=roles.seed(seed)['ledger'];formal_rows=roles.L._ledger_rows(formal)
        with np.load(path,allow_pickle=False) as arrays:
            ids=json.loads(arrays['window_ids_utf8'].tobytes().decode('utf-8'))
            metadata=json.loads(arrays['metadata_utf8'].tobytes().decode('utf-8'))
            assert ids==positive
            assert metadata['role']==role and metadata['seed']==seed and metadata['metric']=='Top-1 ADE gain'
            assert metadata['freeze_sha256']==receipt['freeze_sha256'] and metadata['bindings_sha256']==receipt['source_sha256']
            assert len(metadata['shares'])==8
            for share in metadata['shares']:
                method,ai=share['method'],share['amplitude_index'];g=arrays[share['gains_key']];offsets=arrays[share['offsets_key']]
                assert g.dtype==np.dtype('float64') and g.ndim==1 and offsets.dtype==np.dtype('int64')
                assert len(offsets)==len(positive)+1 and offsets[0]==0 and offsets[-1]==len(g)==share['draws']
                assert share['amplitude']==roles.F.AMPS[method][ai]
                directory=roles.data/method/seed/str(ai);idx=A.keyed(roles.common.read_jsonl(directory/'INDEX.jsonl'),'test independent')
                for wi,wid in enumerate(order):
                    w=windows[wid];L=int(w['L_w']);k=int(w['n_occ']);part=np.array([],dtype=np.float64)
                    if L:
                        pi=positive.index(wid);part=g[offsets[pi]:offsets[pi+1]]
                        formal_arrays,_=roles.L.load_shard(formal,formal_rows[wid])
                        noise,_=roles.F.read_noise_shard(directory,idx[wid])
                        independent=A.score_draws(roles.ES,formal_arrays,noise,np.zeros((30,2)),np.ones(30,dtype=bool))[1]
                        assert part.shape==independent.shape and bool((part==independent).all()),(role,method,ai,wid)
                        slices+=1
                    rr=A.reduce_draws(part,method,k,L)
                    for field in ('P','mean','worst','P32','n'):
                        assert rr[field]==rows[method,ai][wi][field],(role,method,ai,wid,field)
                        metrics+=1
    checks.true('R1/R2 independent slices exact equality',slices==144,str(slices))
    checks.true('R2 exact reduction fields incl L0',metrics==840,str(metrics))
    observe('raw_checks',exact_slices=slices,exact_fields=metrics)

if __name__=='__main__':
    import acceptance
    checks=StrictChecks();error=None;expected_failure=ARGS.version=='rev07' and ARGS.fixture=='distinct'
    original_run=F.T.run_truth_stage
    def captured(*a,**kw):
        report=original_run(*a,**kw);save(CASE/'report.json',report);return report
    F.T.run_truth_stage=captured
    try:acceptance.whole(checks,CASE/'fixture','success')
    except BaseException as exc:error=dict(type=type(exc).__name__,message=str(exc),traceback=traceback.format_exc())
    run=CASE/'fixture/run';actual={p.name.split('.')[0]:F.T.load(p) for p in sorted(run.glob('*.actual.json'))}
    observations=[json.loads(line) for line in OBS.read_text().splitlines()] if OBS.exists() else []
    spawns=[r for r in observations if r['kind']=='before_spawn'];forbidden=[r for r in observations if r['kind'] in ('forbidden_open','hdf5_sentinel','truth_sentinel')]
    crosses=list(run.glob('cross_*.completed.json'));order=['A1','A2','A3']+[prefix+str(i) for i in range(1,7) for prefix in ('B','C')]
    save(CASE/'FIRST_RESULT.json',dict(version=ARGS.version,fixture=ARGS.fixture,checks=checks.items,error=error,roles=actual,spawns=spawns,crosses=[str(p) for p in crosses],forbidden=forbidden))
    print(json.dumps(dict(case=CASE.name,checks=len(checks.items),error=error,roles=len(actual),crosses=len(crosses))),flush=True)
    assert not forbidden,forbidden
    if expected_failure:
        assert error and 'resolved import differs' in error['message'],error
        assert [r['role'] for r in spawns]==order[:6]
        assert {name for name,v in actual.items() if v['status']=='completed'}==set(order[:5])
        assert actual['B2']['status']=='stopped' and actual['B2']['opens']==actual['B2']['gets']==0
        assert len(crosses)==1
    else:
        assert error is None,error
        assert len(checks.items)==89 and all(r['ok'] for r in checks.items)
        assert [r['role'] for r in spawns]==order
        assert len(actual)==15 and all(r['status']=='completed' for r in actual.values())
        assert len(crosses)==6
        assert any(r['kind']=='first_synthetic_get' and r['role']=='B3' for r in observations)
        if ARGS.version!='rev07':assert len({r['sys_path_sha256'] for r in spawns})==1
        if ARGS.version in ('rev09','rev10','rev11','rev12'):
            cfg=F.T.load(CASE/'fixture/package/config.json');binding=F.T.load(CASE/'fixture/bindings.json')
            raw_checks(checks,run,cfg,binding)
    save(CASE/'PASSED.json',dict(expected_behavior_verified=True,expected_failure=expected_failure,checks=checks.items,original_assertion_count=89 if not expected_failure else 0,all_truth_related_counts_zero=True))
    print(json.dumps(dict(case=CASE.name,expected_behavior_verified=True)),flush=True)
