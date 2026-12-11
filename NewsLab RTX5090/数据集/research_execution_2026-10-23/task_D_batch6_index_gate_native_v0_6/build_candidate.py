"""Mechanical local relocation of the frozen v0.5 candidate; never runs it."""
import hashlib,json,shutil
from pathlib import Path
H=Path(__file__).resolve().parent;OLD=H.with_name('task_D_batch6_index_gate_native_v0_5');PKG=H/'package'
P='/mnt/disk1/thsxw/unitraj_av2_v1'
OROOT=P+'/isolation/task_D_batch6_index_gate_native_v0_5_attempt1'
NROOT=P+'/isolation/task_D_batch6_index_gate_native_v0_6_attempt1'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def load(p):return json.loads(Path(p).read_text(encoding='utf-8'))
def put(p,d):
    p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('x',encoding='utf-8',newline='\n') as f:json.dump(d,f,ensure_ascii=False,indent=2,sort_keys=True);f.write('\n')
def binding(p):return {'path':NROOT+'/package/'+p.relative_to(PKG).as_posix(),'sha256':sha(p)}
def move(x):
    if isinstance(x,str) and (x==OROOT or x.startswith(OROOT+'/')):return NROOT+x[len(OROOT):]
    if isinstance(x,list):return [move(v) for v in x]
    if isinstance(x,dict):return {k:move(v) for k,v in x.items()}
    return x
def paths(x,at=()):
    if isinstance(x,dict):
        for k,v in x.items():yield from paths(v,at+(k,))
    elif isinstance(x,list):
        for k,v in enumerate(x):yield from paths(v,at+(k,))
    elif isinstance(x,str) and (x.startswith('/') or (len(x)>2 and x[1:3]==':\\')):yield list(at),x
def main():
    if PKG.exists() or (H/'delivery').exists():raise RuntimeError('new version target conflict')
    original={str(p):sha(p) for p in OLD.rglob('*') if p.is_file()}
    for rel,h in load(OLD/'package/FILES.json').items():assert sha(OLD/'package'/rel)==h,rel
    PKG.mkdir();(H/'delivery').mkdir()
    for folder in ('C','E','evidence'):shutil.copytree(OLD/'package'/folder,PKG/folder)
    inp=PKG/'inputs';inp.mkdir()
    for name in ('BUDGET_INVENTORY_EFFECTIVE.json','BUDGET.json','autobot_expected.json','autobot_read_config.json','formal.json','identities.json','sample.json','train_anchors_stride_02s_cap500.csv.gz'):
        shutil.copyfile(OLD/'package/inputs'/name,inp/name)
    put(inp/'SNAPSHOT_POLICY.json',move(load(OLD/'package/inputs/SNAPSHOT_POLICY.json')))
    registry=move(load(OLD/'package/inputs/revalidation/ISOLATION_REGISTRY.json'))
    registry['relocation_provenance']['snapshot_policy']=binding(inp/'SNAPSHOT_POLICY.json')
    registry['approval_basis']=registry['approval_basis'].replace('v0.5','v0.6')
    for e in registry['entries']:
        n=e['batch_ordinal'];rp=inp/f'revalidation/request-{n}.json'
        put(rp,move(load(OLD/f'package/inputs/revalidation/request-{n}.json')))
        rec=move(load(OLD/f'package/inputs/revalidation/record-{n}.json'));rec['request']=binding(rp)
        cp=inp/f'revalidation/record-{n}.json';put(cp,rec);e['record']=binding(cp)
    reg=inp/'revalidation/ISOLATION_REGISTRY.json';put(reg,registry)
    put(inp/'ledger_config.json',move(load(OLD/'package/inputs/ledger_config.json')))
    plan=move(load(OLD/'package/inputs/c_plan.json'));plan['historical_revalidation_registry']=binding(reg);put(inp/'c_plan.json',plan)
    req=move(load(OLD/'package/inputs/c_request.json'));req['plan']=binding(inp/'c_plan.json')
    req['admission']['plan_sha256']=req['plan']['sha256'];req['source']['revalidation_registry']=binding(reg)
    req['ledger_config']=binding(inp/'ledger_config.json');req['index']['task_id']=req['index']['task_id'].replace('v05','v06');put(inp/'c_request.json',req)
    runtime=move(load(OLD/'package/inputs/e_runtime_unbound_index.json'));runtime['ledger_config']=binding(inp/'ledger_config.json');put(inp/'e_runtime_unbound_index.json',runtime)
    for name in ('budget_inventory.py','preflight.py','shared_budget.py','frozen_bindings.py'):
        shutil.copyfile(OLD/name,H/name);shutil.copyfile(OLD/'package'/name,PKG/name)
    for name in ('link_checks.py','supervise_once.py','remote_run.py'):
        text=(OLD/'package'/name).read_text(encoding='utf-8')
        if name=='remote_run.py':
            assert text.count("EXPECTED_ROOT=P/'isolation/task_D_batch6_index_gate_native_v0_5_attempt1'")==1
            text=text.replace("EXPECTED_ROOT=P/'isolation/task_D_batch6_index_gate_native_v0_5_attempt1'","EXPECTED_ROOT=P/'isolation/task_D_batch6_index_gate_native_v0_6_attempt1'")
            text=text.replace("task_id='D-b6-native-v05-AutoBot-once'","task_id='D-b6-native-v06-AutoBot-once'")
        with (PKG/name).open('x',encoding='utf-8',newline='\n') as f:f.write(text)
    for name in ('deploy_once.py','test_local.py','test_final.py'):
        text=(OLD/name).read_text(encoding='utf-8')
        if name=='deploy_once.py':
            old="ROOT=P+'/isolation/task_D_batch6_index_gate_native_v0_3_attempt1'"
            assert text.count(old)==1
            text=text.replace(old,"ROOT=P+'/isolation/task_D_batch6_index_gate_native_v0_6_attempt1'")
            text=text.replace("def main():\n", "def main():\n    from candidate_chain import check_candidate\n    check_candidate(H)\n",1)
        with (H/name).open('x',encoding='utf-8',newline='\n') as f:f.write(text)
    # Pin exact existing source-path occurrences. No broad project-prefix allowlist.
    historical=[];current=[]
    for p in sorted((OLD/'package').rglob('*.json')):
        if p.name=='FILES.json':continue
        rel=p.relative_to(OLD/'package').as_posix()
        for pointer,value in paths(load(p)):
            row={'document':rel,'pointer':pointer,'value':value}
            if value==OROOT or value.startswith(OROOT+'/'):
                row['value']=NROOT+value[len(OROOT):];current.append(row)
            else:historical.append(row)
    put(H/'CHAIN_PATHS.json',{'expected_root':NROOT,'historical_readonly_exact':historical,'attempt_paths_exact':current,
        'basis':{'v05_package_manifest_sha256':sha(OLD/'package/FILES.json')},'scope':'LOCAL_STATIC_CHECK_ONLY'})
    put(H/'delivery/ORIGINAL_HASHES.json',original)
    put(H/'delivery/READINESS.json',{'execution_authorized':False,'production_authorized':False,'missing_bindings':0,'status':'LOCAL_ONLY_NOT_SERVER_AUTHORIZED'})
    print(json.dumps({'new_root':NROOT,'historical_path_occurrences':len(historical),'attempt_path_occurrences':len(current)}))
if __name__=='__main__':main()
