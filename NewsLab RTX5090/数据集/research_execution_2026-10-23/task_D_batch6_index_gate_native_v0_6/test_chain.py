"""Actual candidate AST/path validation, plus in-memory negative variants."""
import json,sys,time,traceback
from pathlib import Path
from candidate_chain import check_candidate,ChainRejected
H=Path(__file__).resolve().parent;out=H/sys.argv[1]/'tests_chain';out.mkdir()
results=[]
def case(name,overrides=None,rejection=None):
    start=time.time_ns()
    try:
        try:r=check_candidate(H,overrides)
        except ChainRejected as e:
            if rejection is None or rejection not in str(e):raise
            r={'actual_exception':type(e).__name__,'message':str(e)}
        else:
            if rejection is not None:raise AssertionError('expected rejection missing')
        ok=True;error=None
    except Exception:r=None;ok=False;error=traceback.format_exc()
    item={'case':name,'passed':ok,'result':r,'overrides':overrides,'error':error,'start_ns':start,'finish_ns':time.time_ns()}
    (out/(name+'.json')).write_text(json.dumps(item,indent=2,ensure_ascii=False),encoding='utf-8')
    results.append(item);print(json.dumps({'case':name,'passed':ok,'error':error}))
case('actual_final_candidate_chain')
dep=(H/'deploy_once.py').read_text(encoding='utf-8')
# Reconstruct precisely the previous bug in the actual deploy source, without
# editing either the candidate or historical v0.5 files.
case('actual_v05_bug_v03_deploy_ROOT',{'deploy_once.py':dep.replace("ROOT=P+'/isolation/task_D_batch6_index_gate_native_v0_6_attempt1'","ROOT=P+'/isolation/task_D_batch6_index_gate_native_v0_3_attempt1'")},'deployment ROOT mismatch')
sup=(H/'package/supervise_once.py').read_text(encoding='utf-8')
case('supervisor_old_controller_command',{'package/supervise_once.py':sup.replace("str(root/'package/remote_run.py')","'/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_D_batch6_index_gate_native_v0_3_attempt1/package/remote_run.py'")},'supervisor controller argv')
remote=(H/'package/remote_run.py').read_text(encoding='utf-8')
case('remote_expected_root_changed',{'package/remote_run.py':remote.replace('v0_6_attempt1','v0_3_attempt1')},'controller EXPECTED_ROOT mismatch')
case('collection_path_outside_root',{'package/supervise_once.py':sup.replace("root/'CONTROLLER_EXIT.json'","Path('/tmp/CONTROLLER_EXIT.json')")},'OS exit receipt')
case('E_command_wrong_runtime',{'package/remote_run.py':remote.replace("'--plan',runtimefile","'--plan',PKG/'inputs/formal.json'")},'E gate CLI')
for filename,pointer,label in [
 ('ledger_config.json',['endpoint','path'],'endpoint'),
 ('ledger_config.json',['ledger_path'],'ledger'),
 ('SNAPSHOT_POLICY.json',['target','path'],'copy_target'),
 ('e_runtime_unbound_index.json',['batches',0,'writer_output_root'],'E_output'),
 ('revalidation/request-4.json',['ledger_snapshot','path'],'inner_registry')]:
    rel='package/inputs/'+filename;d=json.loads((H/rel).read_text(encoding='utf-8'));x=d
    for k in pointer[:-1]:x=x[k]
    x[pointer[-1]]=x[pointer[-1]].replace('v0_6_attempt1','v0_3_attempt1')
    case(label+'_old_root', {rel:json.dumps(d)},'JSON path mismatch')
status={'cases':len(results),'passed':sum(r['passed'] for r in results),'results':results,'server_operations':0,'all_mutations_in_memory':True}
(out/'RESULT.json').write_text(json.dumps(status,indent=2,ensure_ascii=False),encoding='utf-8')
raise SystemExit(0 if status['passed']==status['cases'] else 1)
