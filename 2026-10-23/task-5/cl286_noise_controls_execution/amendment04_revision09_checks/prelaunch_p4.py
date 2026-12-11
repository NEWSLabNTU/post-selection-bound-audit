"""CL523 P4: six exact before/after parent states; stop on the first difference."""
from pathlib import Path
import hashlib,json,logging,os,sys,time,traceback,warnings
ROOT=Path('/tmp/cl286_prelaunch_p4_20261123_01')
sys.argv=[sys.argv[0],'rev08','distinct',str(ROOT)]
import local_matrix_case as M
import numpy as np
import numpy.random
CASE=ROOT/'rev08_distinct'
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
FIELDS=('cwd','environment_sha256','module_keys_sha256','sys_path_sha256','numpy_random_sha256','warnings_filter_count','root_logging_handler_count')
def watched(*a,**kw):
    before=state()
    value=original(*a,**kw)
    after=state()
    differences={key:dict(before=before[key],after=after[key]) for key in FIELDS if before[key]!=after[key]}
    row=dict(index=len(observed)+1,seed=a[1],epsilon=a[2],before=before,after=after,differences=differences,
             module_keys_added=sorted(set(after['module_keys'])-set(before['module_keys'])),module_keys_removed=sorted(set(before['module_keys'])-set(after['module_keys'])))
    observed.append(row)
    with (CASE/'parent_states.jsonl').open('a',encoding='utf-8') as f:f.write(json.dumps(row)+'\n')
    if differences:raise AssertionError('P4 parent state differs: '+json.dumps(differences,sort_keys=True))
    return value
M.F.T.cross_transaction=watched
if __name__=='__main__':
    import acceptance
    checks=M.StrictChecks();error=None
    try:
        acceptance.whole(checks,CASE/'fixture','success')
        assert len(observed)==6,len(observed)
        assert len(checks.items)==89 and all(r['ok'] for r in checks.items)
    except BaseException as exc:error=dict(type=type(exc).__name__,message=str(exc),traceback=traceback.format_exc())
    run=CASE/'fixture/run'
    roles={p.name.split('.')[0]:M.F.T.load(p) for p in run.glob('*.actual.json')}
    output=dict(at=time.time(),expected='all seven state fields identical before/after each of six parent transactions',location='local isolated WSL synthetic fixture; server only read-only in this revision09 session',observed_transactions=len(observed),states=observed,roles=roles,checks=checks.items,error=error,
                stop_report=(run/'STOP_REPORT_CL286.md').read_text() if (run/'STOP_REPORT_CL286.md').exists() else None)
    M.save(CASE/'FIRST_RESULT.json',output)
    print(json.dumps(dict(observed_transactions=len(observed),error=error,differences=[r['differences'] for r in observed],module_keys_added=[r['module_keys_added'] for r in observed])),flush=True)
    raise SystemExit(1 if error else 0)
