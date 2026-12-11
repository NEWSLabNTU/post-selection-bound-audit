"""Mechanical local v0.5 copy/rebinding only; no remote execution."""
import copy,hashlib,json,shutil
from pathlib import Path
H=Path(__file__).resolve().parent;OLD=H.with_name('task_D_batch6_index_gate_native_v0_4');PKG=H/'package'
OROOT='/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_D_batch6_index_gate_native_v0_4_attempt1'
NROOT=OROOT.replace('v0_4','v0_5')
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def load(p):return json.loads(Path(p).read_text(encoding='utf-8'))
def put(p,d):
    p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('x',encoding='utf-8',newline='\n') as f:json.dump(d,f,ensure_ascii=False,indent=2,sort_keys=True);f.write('\n')
def binding(p):return {'path':NROOT+'/package/'+p.relative_to(PKG).as_posix(),'sha256':sha(p)}
def move(x):
    if isinstance(x,str):return x.replace(OROOT,NROOT)
    if isinstance(x,list):return [move(v) for v in x]
    if isinstance(x,dict):return {k:move(v) for k,v in x.items()}
    return x
def main():
    if PKG.exists():raise RuntimeError('candidate package exists; no overwrite')
    original={str(p):sha(p) for p in OLD.rglob('*') if p.is_file()}
    expected=load(OLD/'package/FILES.json')
    for rel,h in expected.items():assert sha(OLD/'package'/rel)==h,rel
    PKG.mkdir();(H/'delivery').mkdir()
    for folder in ('C','E','evidence'):shutil.copytree(OLD/'package'/folder,PKG/folder)
    inp=PKG/'inputs';inp.mkdir()
    # Registered inventory bytes and classification evidence remain exact v0.4.
    for name in ('BUDGET_INVENTORY_EFFECTIVE.json','BUDGET.json','autobot_expected.json','autobot_read_config.json','formal.json','identities.json','sample.json','train_anchors_stride_02s_cap500.csv.gz'):
        shutil.copyfile(OLD/'package/inputs'/name,inp/name)
    policy=move(load(OLD/'package/inputs/SNAPSHOT_POLICY.json'));put(inp/'SNAPSHOT_POLICY.json',policy)
    registry=move(load(OLD/'package/inputs/revalidation/ISOLATION_REGISTRY.json'))
    registry['relocation_provenance']['snapshot_policy']=binding(inp/'SNAPSHOT_POLICY.json')
    registry['approval_basis']=registry['approval_basis'].replace('v0.4','v0.5')
    for e in registry['entries']:
        n=e['batch_ordinal'];req=move(load(OLD/f'package/inputs/revalidation/request-{n}.json'))
        rp=inp/f'revalidation/request-{n}.json';put(rp,req)
        rec=move(load(OLD/f'package/inputs/revalidation/record-{n}.json'));rec['request']=binding(rp)
        cp=inp/f'revalidation/record-{n}.json';put(cp,rec);e['record']=binding(cp)
    reg=inp/'revalidation/ISOLATION_REGISTRY.json';put(reg,registry)
    cfg=move(load(OLD/'package/inputs/ledger_config.json'));put(inp/'ledger_config.json',cfg)
    plan=move(load(OLD/'package/inputs/c_plan.json'));plan['historical_revalidation_registry']=binding(reg);put(inp/'c_plan.json',plan)
    req=move(load(OLD/'package/inputs/c_request.json'));req['plan']=binding(inp/'c_plan.json')
    req['admission']['plan_sha256']=req['plan']['sha256'];req['source']['revalidation_registry']=binding(reg)
    req['ledger_config']=binding(inp/'ledger_config.json');req['index']['task_id']=req['index']['task_id'].replace('v04','v05');put(inp/'c_request.json',req)
    runtime=move(load(OLD/'package/inputs/e_runtime_unbound_index.json'));runtime['ledger_config']=binding(inp/'ledger_config.json');put(inp/'e_runtime_unbound_index.json',runtime)
    for name in ('shared_budget.py','frozen_bindings.py','preflight.py'):
        shutil.copyfile(OLD/name,H/name)
    for name in ('link_checks.py','supervise_once.py','remote_run.py'):
        text=(OLD/'package'/name).read_text(encoding='utf-8').replace(OROOT,NROOT).replace('v0_4_attempt1','v0_5_attempt1').replace('v04','v05')
        with (PKG/name).open('x',encoding='utf-8',newline='\n') as f:f.write(text)
    for name in ('deploy_once.py','test_local.py','test_final.py','run_tests_once.py','run_final_test_once.py'):
        text=(OLD/name).read_text(encoding='utf-8').replace(OROOT,NROOT).replace('v0_4_attempt1','v0_5_attempt1')
        with (H/name).open('x',encoding='utf-8',newline='\n') as f:f.write(text)
    put(H/'delivery/ORIGINAL_HASHES.json',original)
    put(H/'delivery/READINESS.json',{'execution_authorized':False,'production_authorized':False,'missing_bindings':0,'status':'LOCAL_ONLY_NOT_SERVER_AUTHORIZED'})
    print(json.dumps({'copied_C_E_unchanged':True,'inventory_sha256':sha(inp/'BUDGET_INVENTORY_EFFECTIVE.json'),'new_root':NROOT}))
if __name__=='__main__':main()
