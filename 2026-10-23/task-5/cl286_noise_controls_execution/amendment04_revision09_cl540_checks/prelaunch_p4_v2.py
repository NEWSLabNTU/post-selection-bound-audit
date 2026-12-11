"""CL540-authorized replacement P4 expectations; one fresh run only."""
from pathlib import Path
import hashlib,json,logging,os,sys,time,traceback,warnings
C=Path(__file__).resolve().parent;B=C.parent
ROOT=Path('/tmp/cl286_prelaunch_p4_v2_cl540_20261123_01')
sys.path.insert(0,str(B/'amendment04_revision09_checks'))
sys.argv=[sys.argv[0],'rev08','distinct',str(ROOT)]
import local_matrix_case as M
import numpy as np
import numpy.random
CASE=ROOT/'rev08_distinct'
PLAN=json.loads((C/'P4_V2_EXPECTATIONS.json').read_bytes())
original=M.F.T.cross_transaction
def encoded(value):return json.dumps(value,sort_keys=True,ensure_ascii=True).encode()
def sha(value):return hashlib.sha256(value).hexdigest()
def state():
    rng=np.random.get_state()
    random_bytes=encoded([rng[0],rng[2],rng[3],rng[4]])+rng[1].tobytes()
    keys=sorted(sys.modules)
    return dict(cwd=os.getcwd(),environment_sha256=sha(encoded(dict(os.environ))),module_keys=keys,
                module_keys_sha256=sha(encoded(keys)),sys_path=list(sys.path),sys_path_sha256=sha(encoded(sys.path)),
                numpy_random_sha256=sha(random_bytes),warnings_filter_count=len(warnings.filters),root_logging_handler_count=len(logging.getLogger().handlers))
observed=[]
FIELDS=tuple(PLAN['new']['unchanged_fields_each_transaction'])
def watched(*a,**kw):
    before=state()
    value=original(*a,**kw)
    after=state();index=len(observed)+1
    differences={key:dict(before=before[key],after=after[key]) for key in FIELDS if before[key]!=after[key]}
    added=sorted(set(after['module_keys'])-set(before['module_keys']))
    removed=sorted(set(before['module_keys'])-set(after['module_keys']))
    wanted_added=sorted(PLAN['new']['first_transaction_added_module_keys_exact']) if index==1 else []
    expected=(Path(a[0].paths['scorer'])/'reference_predictors.py').resolve()
    module=sys.modules.get('reference_predictors');actual=Path(module.__file__).resolve() if module is not None and getattr(module,'__file__',None) else None
    identity=dict(expected=str(expected),actual=str(actual) if actual else None,
                  expected_sha256=sha(expected.read_bytes()),actual_sha256=sha(actual.read_bytes()) if actual else None,
                  path_equal=actual==expected)
    assertions=dict(six_state_fields_unchanged=not differences,module_keys_added_exact=added==wanted_added,
                    module_keys_removed_zero=removed==[],reference_predictors_bound_path=identity['path_equal'])
    row=dict(index=index,seed=a[1],epsilon=a[2],before=before,after=after,state_differences=differences,
             module_keys_added=added,module_keys_removed=removed,expected_added=wanted_added,reference_predictors=identity,assertions=assertions)
    observed.append(row)
    with (CASE/'parent_states.jsonl').open('a',encoding='utf-8') as f:f.write(json.dumps(row)+'\n')
    failed=[name for name,ok in assertions.items() if not ok]
    if failed:raise AssertionError('P4 v2 mismatch: '+json.dumps(dict(transaction=index,failed=failed,reference_predictors=identity,state_differences=differences,added=added,removed=removed),sort_keys=True))
    return value
M.F.T.cross_transaction=watched
if __name__=='__main__':
    import acceptance
    checks=M.StrictChecks();error=None;following=[]
    try:
        acceptance.whole(checks,CASE/'fixture','success')
        assert len(observed)==6,len(observed)
        assert len(checks.items)==89 and all(r['ok'] for r in checks.items)
        for index in range(1,6):
            role='B'+str(index+1);receipt=M.F.T.load(CASE/'fixture/run'/(role+'.actual.json'))
            following.append(dict(after_transaction=index,role=role,status=receipt['status']))
            assert receipt['status']=='completed',following[-1]
    except BaseException as exc:error=dict(type=type(exc).__name__,message=str(exc),traceback=traceback.format_exc())
    run=CASE/'fixture/run';roles={p.name.split('.')[0]:M.F.T.load(p) for p in run.glob('*.actual.json')}
    output=dict(at=time.time(),expectations=PLAN,observed_transactions=len(observed),states=observed,roles=roles,following_roles=following,
                checks=checks.items,error=error,stop_report=(run/'STOP_REPORT_CL286.md').read_text() if (run/'STOP_REPORT_CL286.md').exists() else None)
    M.save(CASE/'FIRST_RESULT.json',output)
    print(json.dumps(dict(observed_transactions=len(observed),error=error,assertions=[r['assertions'] for r in observed],reference_predictors=[r['reference_predictors'] for r in observed],following_roles=following)),flush=True)
    raise SystemExit(1 if error else 0)
