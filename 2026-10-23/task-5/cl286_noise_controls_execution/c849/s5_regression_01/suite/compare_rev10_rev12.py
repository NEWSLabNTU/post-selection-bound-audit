"""Exact registered-output comparison and completed-run recovery; frozen exemptions only."""
from pathlib import Path
import hashlib,importlib.util,json,os,sys,time,traceback
C=Path(__file__).resolve().parent;B=Path('/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution');R=C/'records'/'compare_rev10_rev12';ROOT=(C/'matrix_cases')
CODE=B/'amendment04_revision12_candidate/amendment04'
sys.path[:0]=[str(CODE),str(B/'amendment04_work/pythonlibs')]
os.environ.update(OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1')
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(n,v):
    with (R/n).open('x',encoding='utf-8') as f:json.dump(v,f,ensure_ascii=False,indent=2)
before={str(p):sha(p) for p in (Path(__file__),C/'TEST_PLAN.json')};save('compare_resume.before.json',dict(at=time.time(),scripts=before))
plan=json.loads((C/'TEST_PLAN.json').read_bytes());exempt=plan['report_metadata_exemptions']
def normalized(value):
    value=json.loads(json.dumps(value))
    for key in exempt['top_level']:value.pop(key,None)
    for r in value['accesses']:
        for key in exempt['accesses_each']:r.pop(key,None)
    return (json.dumps(value,ensure_ascii=False,sort_keys=True,allow_nan=False,indent=2)+'\n').encode('utf-8')
def guard(event,args):
    if event=='open' and args and isinstance(args[0],(str,bytes)):
        p=Path(os.fsdecode(args[0]))
        if p.suffix.lower() in ('.h5','.hdf5') or p.name=='DEV_TRUTH_ACCESS_LOG.md':raise AssertionError('real truth/log access forbidden')
sys.addaudithook(guard)
rows=[];error=None;result={}
try:
    old=ROOT/'rev10_old';new=ROOT/'rev12_old'
    for role in ['A1','A2','A3']+[p+str(i) for i in range(1,7) for p in ('B','C')]:
        paths=[json.loads((base/'fixture/run'/(role+'.result.json')).read_bytes())['path'] for base in (old,new)]
        bodies=[Path(p).read_bytes() for p in paths]
        rows.append(dict(role=role,paths=paths,sha256=[sha(p) for p in paths],byte_equal=bodies[0]==bodies[1]))
        assert bodies[0]==bodies[1],role
    report_old=json.loads((old/'report.json').read_bytes());report_new=json.loads((new/'report.json').read_bytes())
    a,b=normalized(report_old),normalized(report_new)
    with (R/'report_rev10.normalized.json').open('xb') as f:f.write(a)
    with (R/'report_rev12.normalized.json').open('xb') as f:f.write(b)
    assert a==b,'normalized final report bytes differ'
    result['report_byte_equal_after_declared_metadata_exemptions']=True
    spec=importlib.util.spec_from_file_location('fixture',B/'amendment04_revision08_checks/test_sources/fixture_original.py');F=importlib.util.module_from_spec(spec);sys.modules['fixture']=F;spec.loader.exec_module(F)
    F.HERE=CODE;F.TASK=B;F.WORKSPACE=B.parent
    from identities import observe_modules
    observe_modules(C, R.name, F, CODE)
    import h5py
    def forbidden_h5(*a,**kw):raise AssertionError('HDF5 forbidden')
    h5py.File=forbidden_h5
    base=new/'fixture';auth=(str(base/'signed.md'),sha(base/'signed.md'),str(base/'bindings.json'),sha(base/'bindings.json'),str(base/'package'))
    rawpaths=[Path(r['raw_gains']['path']) for r in report_new['accesses'] if r['role'].startswith('A')]
    def raw_state():return {str(p):dict(sha256=sha(p),mtime_ns=p.stat().st_mtime_ns,bytes=p.stat().st_size) for p in rawpaths}
    rawbefore=raw_state();eventbefore=(base/'events.txt').read_bytes();calls=[]
    def no_worker(*a,**kw):calls.append('worker');raise AssertionError('completed continuation attempted role reopen')
    def no_journal(*a,**kw):calls.append('journal');raise AssertionError('completed continuation attempted repeated journal')
    recovered=F.T.run_truth_stage(auth,base/'run',no_journal,create_roles=F.MemoryRoles,worker=no_worker,continuing=True)
    assert not calls
    assert rawbefore==raw_state(),'raw artifact rewritten on continuation'
    assert eventbefore==(base/'events.txt').read_bytes(),'synthetic access on completed continuation'
    assert normalized(recovered)==b,'continued report differs'
    result.update(completed_continuation_no_reopen=True,raw_artifacts_unchanged=rawbefore,continued_report_byte_equal=True)
except BaseException as exc:error=dict(type=type(exc).__name__,message=str(exc),traceback=traceback.format_exc())
after={str(p):sha(p) for p in (Path(__file__),C/'TEST_PLAN.json')}
save('compare_resume.result.json',dict(at=time.time(),reduced_payloads=rows,result=result,error=error,scripts_after=after,scripts_unchanged=before==after))
print(json.dumps(dict(compared_reduced_payloads=len(rows),result=result,error=error)),flush=True)
assert before==after
assert error is None,error
