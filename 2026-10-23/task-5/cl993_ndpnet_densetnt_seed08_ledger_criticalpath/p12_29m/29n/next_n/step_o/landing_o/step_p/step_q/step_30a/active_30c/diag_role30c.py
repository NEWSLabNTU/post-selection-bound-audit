"""Administrative diagnosis only. No submitted code path or change to original bytes."""
import hashlib,sys,contextlib,io,re
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[9]
def sha(b):return hashlib.sha256(b).hexdigest()
def match(p,h):
    if p.resolve()!=p or sha(p.read_bytes())!=h:raise ValueError
def missing(p):
    try:p.lstat()
    except FileNotFoundError:return True
    return False
def inspect():
    match(Path(__file__),sys.argv[1])
    match(D/'instance_obs30c.py','f10a0b470374594e42e3e23b84504c3f0b2593d7446b9481602f77f98d8b339d')
    match(D/'observe30c.py','0355dbcb8dfd11484ab2d4d6f98bc3e74a2161fe845cae34bff521a90188bac0')
    match(D/'page_obs30c.py','6814a749ef968ea53d45a91d283023c20b92975e46993bfbed52f195a5d5b5b3')
    match(T/'cl_mainline_coord_resume_20261226/takeover/DT_OBSERVE_30C.md','da199c90b53e928959349a0b2b4c846714d310ca4fef1f4aca96b0376b0da5e8')
    match(T/'cl_mainline_coord_resume_20261226/takeover/CLAIMS_DT_OBSERVE_30C.txt','1106233ec84dd2e332aae667c3fd3edd7d920b8e938c68e071e6ca627d473486')
    sys.path.insert(0,str(D))
    import instance_obs30c as z
    u=z.p.s.owner()
    result={}
    with z.held_tree(u) as (root,_),z.p.held(root/'records',u):
        rec=root/'records'
        import json
        with z.p.held(root/'records_r2',u):
            dest=root/'records_r2'
            result.update(issued_absent=missing(root/'issued.json'),request_absent=missing(root/'REQUEST_PID.sh'),
              ordinal_absent=missing(root/'ssh_log'/z.j.serial(1)),index_absent=missing(root/'ssh_log'/'index.jsonl'),
              local_review_not_submitted=missing(dest/'access.md') and missing(dest/'gate.exit'))
            first=z.x.read(rec,u,'review.sh')
            second=z.x.read(dest,u,'review.sh')
            result['equal_raw_requests']=first==second
            data=json.loads(z.x.read(dest,u,'after.json'))
            result['stage_is_appendix']=data['stage']=='APPENDIX'
            result['field_is_station_access']=data['checks'][-1]['field']=='same station access'
            result['prior_roles_match']=data['checks'][-2]==dict(field='roles',observed=25,expected=25)
            result['inconsistent_checks']=sum(v['observed']!=v['expected'] for v in data['checks'] if 'observed' in v)
            body=z.x.read(rec,u,'access.md').decode('utf8')
            target=lambda r:'RUN | 241 | T5\\'+str((r/'review.sh').relative_to(T))
            rows=[l.split('#',1)[0].rstrip() for l in body.splitlines() if ' | 241 | ' in l]
            result['station_rows']=len(rows)
            result['current_C02_target_count']=rows.count(target(rec))
            result['other_target_in_original']=rows.count(target(dest))
            ref=(D/'page_obs30c_r2.py').read_bytes()
            result['secondary_binding_to_local_copy']=b"rec=root/'records_r2'" in ref and b"'C02':(rec/'review.sh',sha(cmd))" in ref
            result['ordinal_changes_in_source']=sum(1 for l in ref.splitlines() if b"rec=root/'records_r2'" in l)
            result['receipt_gate_passed_before_r2']=not b'REFUS' in z.x.read(rec,u,'gate.out')
            result['retained_r2_script']=sha((D/'observe30c_r2.py').read_bytes())==data['after']
    return result
try:
    with contextlib.redirect_stdout(io.StringIO()),contextlib.redirect_stderr(io.StringIO()):
        result=inspect()
    print(result)
except BaseException as e:
    print('STOP DIAGNOSTIC',type(e).__name__)
    sys.exit(1)
