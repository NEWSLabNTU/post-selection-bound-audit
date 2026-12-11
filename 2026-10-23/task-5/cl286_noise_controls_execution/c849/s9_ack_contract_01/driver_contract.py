"""Bind an independently accepted first generation and construct forward-only actions."""
import datetime
import hashlib
import json
import os
from pathlib import Path

HERE=Path(__file__).resolve().parent
TASK=HERE.parents[1]
OLD=TASK/'c849F4aS8'
S8=HERE.parent/'s8_f4_01'
S7=HERE.parent/'s7_f4_01'
AUTH='0ccfd2e640db3d28e3801b9cd2995e31aba4fe148a8d9151e4a7499a8e778885'
REMOTE_SHA='6d893bc25a20fc47552c58fcb43b9e1dffcdf430a491ccd7eab4266a4db32175'
WITNESS='4f39a1853de814f694cdf84d75f36aa84129ea565b8cc60cb8ba12d1114a9a8d'
CASES=('F4a','F4b','F4c','F4d','F4e','F4old','F4main')
ID=('run_id','freeze_sha256','bindings_sha256','mode')
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def obj(p):return json.loads(Path(p).read_bytes())
def need(x,label):
    if not x: raise ValueError(label)
def row(path,tag):
    rows=[json.loads(x[len(tag):]) for x in path.read_text(encoding='utf8').splitlines() if x.startswith(tag)]
    need(len(rows)==1,'missing or duplicate '+tag);return rows[0]
def require_time(approval,now):
    need(datetime.datetime.fromisoformat(approval['not_before_utc'])<=now<datetime.datetime.fromisoformat(approval['expires_at_utc']),'original approval time window')
def prior_state(w,info,launch,initial,baseline_sha):
    need(isinstance(w,dict) and all(k in w for k in ('launch','terminal','roles','spawns','exit_checks')),'missing first-generation evidence')
    t=w['terminal'];l=w['launch']
    need(l==launch and l['generation']==1 and t['generation']==1,'prior launch identity')
    ident=('truth_run_01',info['freeze_sha256'],info['bindings_sha256'],'truth')
    need(tuple(t[k] for k in ID)==tuple(l[k] for k in ID)==ident,'prior run identity')
    need(t['status']=='capacity_refused' and w['spawns']==['A1','A2'],'prior terminal/prefix')
    need(w['exit_checks'] and all(x is False for x in w['exit_checks'][-1].values()),'prior process not quiescent')
    need(initial=={'number':2,'sha256':baseline_sha},'original initial copy')
    need(isinstance(l['request'],str) and len(l['request'])==32,'prior request nonce')
    return {'witness':w,'id':ident,'requests':{l['request']},'initial':initial['number']}
def read_prior():
    rec=OLD/'records';p=rec/'witness_g1.stdout.txt'
    need(sha(p)==WITNESS,'saved first witness hash')
    need(obj(rec/'witness_g1.after.json')['rc']==0,'prior witness return')
    info=obj(OLD/'PREPARED.json')
    return prior_state(row(p,'F4_WITNESS '),info,obj(OLD/'task/truth_run_01/remote_launch.json'),obj(rec/'initial_copy.json'),sha(S8/'SYNTHETIC_BASELINE.md'))
def select_arguments(case,generation,args,prior):
    need('--continue' not in args and '--attach' not in args,'unexpected caller-supplied action')
    if case=='F4a':need(prior is not None and generation==2,'initial restart or wrong F4a generation')
    else:need(case in CASES[1:-1] and generation>=1,'invalid later case')
    return args+(['--continue','truth_run_01'] if generation>1 else [])
def current_equals_prior(old,new):
    need(set(old)==set(new),'fresh witness fields')
    need(all(old[k]==new[k] for k in old if k!='exit_checks'),'fresh F4a prior evidence differs')
    need(new['exit_checks'] and all(v is False for v in new['exit_checks'][-1].values()),'fresh F4a process not quiescent')

def authority(future,expected_future_sha,local_path,now):
    # The external reviewer provides a separately received digest for a new, explicit live authorization.
    need(future.is_file() and len(expected_future_sha)==64 and sha(future)==expected_future_sha,'missing or unbound future authorization')
    f=obj(future)
    need(f.get('approved') is True and f.get('action')=='CL849_F4A_G2_THEN_REMAINING' and f.get('s9_sha256')==AUTH,'future authorization scope')
    need(local_path==HERE/'LOCAL_CONTINUATION_S9.json' and sha(local_path)==f['local_sha256'],'S9 local authority identity')
    loc=obj(local_path)
    need(loc['s9_sha256']==AUTH and loc['remote_approval_sha256']==REMOTE_SHA,'local authority scope')
    required={'continuation_entry.py','native_driver.py','f4_check.py','f4_predicates.py','fresh_probe.py','driver_contract.py','f4_guard.py','cl822_scope.py','run_saved_ack_contract.py','continuation_controls.py','CONTINUATION_PLAN.md'}
    need(required<=set(loc['local_pins']),'local pin set')
    for name,value in loc['local_pins'].items():
        path=(HERE/name).resolve()
        need(path.is_relative_to(HERE) and sha(path)==value,'local pin '+name)
    receipt=HERE/'records/ACK_CONTRACT_RESULT.json'
    need(sha(receipt)==f['ack_result_sha256'],'independent prior acceptance bytes')
    result=obj(receipt)
    need(result.get('passed') is True and result.get('witness_sha256')==WITNESS,'independent prior acceptance')
    candidate=TASK/'amendment04_revision12_candidate/amendment04'
    sources={'witness':OLD/'records/witness_g1.stdout.txt','log':OLD/'records/synthetic_log_g1.md',
             'initial':OLD/'records/initial_copy.json','baseline':S8/'SYNTHETIC_BASELINE.md',
             'prepared':OLD/'PREPARED.json','controller':candidate/'cl286_controller.py',
             'truth':candidate/'cl286_truth.py','old_checker':S8/'f4_predicates.py','exercise':S8/'f4_check.py'}
    need(set(result['inputs'])==set(sources),'saved acceptance source set')
    for key,path in sources.items():
        need(sha(path)==result['inputs'][key],'saved acceptance source '+key)
    controls=HERE/'records/CONTINUATION_CONTROLS.json'
    need(sha(controls)==f['entry_controls_sha256'] and obj(controls).get('passed') is True,'independent entry controls')
    need(sha(S7/'APPROVAL.json')==REMOTE_SHA and f['remote_approval_sha256']==REMOTE_SHA,'fixed remote approval')
    a=obj(S7/'APPROVAL.json')
    require_time(a,now)
    require_time(f,now)
    need(a['driver_sha256']==sha(S7/'native_driver.py') and a['payload_manifest_sha256']==sha(S7/'payload/PAYLOAD_MANIFEST.json'),'original approval members')
    for name,value in obj(S7/'payload/PAYLOAD_MANIFEST.json').items():
        p=(S7/'payload'/name).resolve()
        need(p.is_relative_to(S7/'payload') and sha(p)==value,'original payload '+name)
    return a
