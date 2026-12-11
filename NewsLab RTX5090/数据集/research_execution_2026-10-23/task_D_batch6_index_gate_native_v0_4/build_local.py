"""Mechanical local candidate build only. No SSH, imports of runtime, or execution."""
import copy,difflib,hashlib,json,shutil
from pathlib import Path
from frozen_bindings import sha,closure,snapshot_proof
from budget_inventory import policy_gaps
H=Path(__file__).resolve().parent
R=Path(r'D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23')
OLD=R/'task_D_batch6_index_gate_native_v0_3'
CL=R/'task_CL_v0_51_recovery_prep/C_index_only_b/evidence_b/readback_final/files'
P='/mnt/disk1/thsxw/unitraj_av2_v1'
OROOT=P+'/isolation/task_D_batch6_index_gate_native_v0_3_attempt1'
NROOT=P+'/isolation/task_D_batch6_index_gate_native_v0_4_attempt1'
PKG=H/'package'
def load(p):return json.loads(Path(p).read_text(encoding='utf-8'))
def write(p,d):
    p=Path(p);p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('x',encoding='utf-8',newline='\n') as f:json.dump(d,f,ensure_ascii=False,sort_keys=True,indent=2);f.write('\n')
def textnew(p,s):
    with Path(p).open('x',encoding='utf-8',newline='\n') as f:f.write(s)
def binding(p):return {'path':NROOT+'/package/'+p.relative_to(PKG).as_posix(),'sha256':sha(p)}
def resolve(p):
    prefix=NROOT+'/package/'
    if not p.startswith(prefix):raise ValueError('not local packaged binding: '+p)
    return PKG/p[len(prefix):]
def relocate(x):
    if isinstance(x,str):return x.replace(OROOT,NROOT)
    if isinstance(x,list):return [relocate(v) for v in x]
    if isinstance(x,dict):return {k:relocate(v) for k,v in x.items()}
    return x
def main():
    if PKG.exists():raise RuntimeError('new package exists; no overwrite')
    (H/'delivery').mkdir();PKG.mkdir()
    old_manifest=load(OLD/'package/FILES.json')
    for rel,h in old_manifest.items():
        if sha(OLD/'package'/rel)!=h:raise RuntimeError('old package SHA mismatch: '+rel)
    old_files={str(p):sha(p) for p in (OLD/'package').rglob('*') if p.is_file()}
    for directory in ('C','E'):
        shutil.copytree(OLD/'package'/directory,PKG/directory)
    inputs=PKG/'inputs';inputs.mkdir()
    for name in ('autobot_expected.json','autobot_read_config.json','formal.json','identities.json','sample.json','train_anchors_stride_02s_cap500.csv.gz'):
        shutil.copyfile(OLD/'package/inputs'/name,inputs/name)
    evidence=PKG/'evidence';evidence.mkdir()
    for name,expected in [('source_snapshot.json','21b28f701a7d4a1067c9ac0fa8afaae0c2e66f8b32878c1a6b063474225689d4'),('item1_exact_regenerated.json','dc9a5b1f5ea8be4c5a5f549f1d8e15da5fd09cb37231ce6047b5215d1a1009a8')]:
        src=CL/'reports'/name
        if sha(src)!=expected:raise RuntimeError('CL receipt SHA mismatch: '+name)
        shutil.copyfile(src,evidence/name)
    snap=load(evidence/'source_snapshot.json')['binding']
    target={'path':NROOT+'/source_snapshot.sqlite3','sha256':snap['sha256']}
    policy={'original':snap,'target':target,'backup_receipt':binding(evidence/'source_snapshot.json'),
      'successful_receipt':binding(evidence/'item1_exact_regenerated.json'),
      'meaning':'Exact original main-file bytes only; original sidecars kept, no claim of historical repair.'}
    write(inputs/'SNAPSHOT_POLICY.json',policy);snapshot_proof(policy,resolve)
    registry=load(CL/'revalidation/ISOLATION_REGISTRY.json')
    if sha(CL/'revalidation/ISOLATION_REGISTRY.json')!='785809e53a0b4f95509fbf20b168502b182a5557e0a5e4a65beb2db83ffc4bd6':raise RuntimeError('registry SHA')
    registry['approval_basis']='CURRENT v0.4 ISOLATION relocation fixture only; not new historical PASS or production approval.'
    registry['relocation_provenance']={'original_registry':{'path':P+'/isolation/cl51b_idx_a1/revalidation/ISOLATION_REGISTRY.json','sha256':sha(CL/'revalidation/ISOLATION_REGISTRY.json')},'snapshot_policy':binding(inputs/'SNAPSHOT_POLICY.json')}
    changes=[]
    for entry in registry['entries']:
        n=entry['batch_ordinal'];oldrec=CL/'revalidation'/('record-%s.json'%n)
        if sha(oldrec)!=entry['record']['sha256']:raise RuntimeError('old record SHA')
        record=load(oldrec);reqp=CL/'revalidation'/('request-%s.json'%n)
        if sha(reqp)!=record['request']['sha256']:raise RuntimeError('old request SHA')
        req=load(reqp)
        if req['ledger_snapshot']!=snap:raise RuntimeError('original inner snapshot inconsistent')
        req['ledger_snapshot']=target
        nr=inputs/'revalidation'/reqp.name;write(nr,req)
        record['request']=binding(nr)
        rc=inputs/'revalidation'/oldrec.name;write(rc,record)
        changes.append({'batch':n,'old_request_sha256':sha(reqp),'new_request':binding(nr),'old_record_sha256':sha(oldrec),'new_record':binding(rc),'changed_fields':['request.ledger_snapshot','record.request']})
        entry['record']=binding(rc)
    reg=inputs/'revalidation/ISOLATION_REGISTRY.json';write(reg,registry)
    config=relocate(load(OLD/'package/inputs/ledger_config.json'));write(inputs/'ledger_config.json',config)
    plan=relocate(load(OLD/'package/inputs/c_plan.json'));plan['historical_revalidation_registry']=binding(reg)
    write(inputs/'c_plan.json',plan)
    req=relocate(load(OLD/'package/inputs/c_request.json'));req['source']['ledger_snapshot']=target
    req['source']['revalidation_registry']=binding(reg);req['plan']=binding(inputs/'c_plan.json')
    req['admission']['plan_sha256']=req['plan']['sha256'];req['ledger_config']=binding(inputs/'ledger_config.json')
    req['index']['task_id']=req['index']['task_id'].replace('v03','v04')
    write(inputs/'c_request.json',req)
    runtime=relocate(load(OLD/'package/inputs/e_runtime_unbound_index.json'));runtime['ledger_config']=binding(inputs/'ledger_config.json')
    write(inputs/'e_runtime_unbound_index.json',runtime)
    edges=closure(req,resolve,target);write(H/'delivery/SNAPSHOT_REFERENCE_CLOSURE.json',edges)
    write(H/'delivery/RELOCATION_DIFF.json',changes)
    inventory=load(OLD/'BUDGET_INVENTORY.json')
    # Only extract actual path+SHA bindings from existing captured receipts.
    known={snap['path']:[{'sha256':snap['sha256'],'evidence':binding(evidence/'source_snapshot.json')} ]}
    def walk(x,origin):
        if isinstance(x,dict):
            p=x.get('path');h=x.get('sha256')
            if isinstance(p,str) and p.endswith('.sqlite3') and isinstance(h,str) and len(h)==64:
                known.setdefault(p,[]).append({'sha256':h,'evidence':origin})
            for v in x.values():walk(v,origin)
        elif isinstance(x,list):
            for v in x:walk(v,origin)
    for path in (OLD/'audit/stdout.json',OLD/'provenance/stdout.json'):
        data=load(path);origin={'path':str(path),'sha256':sha(path)};walk(data,origin)
        for file in data.get('files',[]):
            if isinstance(file.get('text'),str):
                try:walk(json.loads(file['text']),{'path':file['path'],'sha256':file['sha256']})
                except json.JSONDecodeError:pass
        for item in data.get('adjacent_evidence',[]):
            if isinstance(item,dict) and 'content' in item:walk(item['content'],{'path':item.get('path'),'sha256':item.get('sha256')})
    for e in inventory['entries']:
        if e['kind'] in ('SNAPSHOT','MUTATION_FIXTURE','NON_CAPACITY_CONTROL') and e['path'] in known:
            bindings=known[e['path']];hashes={b['sha256'] for b in bindings}
            if len(hashes)==1:e['frozen_binding']={'main_sha256':next(iter(hashes)),'evidence':[b['evidence'] for b in bindings]}
    gaps=policy_gaps(inventory['entries']);write(inputs/'BUDGET_INVENTORY.json',inventory)
    write(H/'delivery/MISSING_BINDINGS.json',gaps)
    budget=load(OLD/'package/inputs/BUDGET.json');budget.pop('current_package_logical_bytes_before_manifest',None)
    write(inputs/'BUDGET.json',budget)
    for name in ('budget_inventory.py','shared_budget.py','preflight.py','frozen_bindings.py'):
        shutil.copyfile(H/name,PKG/name)
    for name in ('link_checks.py','supervise_once.py'):
        textnew(PKG/name,(OLD/name).read_text(encoding='utf-8').replace(OROOT,NROOT).replace('v0_3_attempt1','v0_4_attempt1'))
    remote=(OLD/'remote_run.py').read_text(encoding='utf-8').replace(OROOT,NROOT).replace('v0_3_attempt1','v0_4_attempt1').replace('v03','v04')
    begin=remote.index('    from budget_inventory import collect',remote.index('def global_gates'))
    end=remote.index('\ndef execute(',begin)
    remote=remote[:begin]+'''    from preflight import run
    result=run(P,ROOT,load(PKG/'inputs/BUDGET_INVENTORY.json'),load(PRODCFG),
      load(PKG/'inputs/ledger_config.json'),load(PKG/'inputs/BUDGET.json'),label,
      load(PKG/'inputs/SNAPSHOT_POLICY.json')['original'])
    save(ROOT/'reports'/('budget_'+label+'.json'),result)
    return result
'''+remote[end:]
    begin=remote.index("        source=P/'isolation/cl51b_idx_a1/source_snapshot.sqlite3'")
    end=remote.index('        # No production records',begin)
    remote=remote[:begin]+'''        from frozen_bindings import copy_frozen,closure
        policy=load(PKG/'inputs/SNAPSHOT_POLICY.json')
        closure(load(PKG/'inputs/c_request.json'),expected_snapshot=policy['target'])
        copy_frozen(policy)
'''+remote[end:]
    textnew(PKG/'remote_run.py',remote)
    # Deployment module is generated from the old wrapper with only the budget/
    # in-memory binding preflight moved ahead of its existing write/start boundary.
    deploy=(OLD/'deploy_once.py').read_text(encoding='utf-8').replace(OROOT,NROOT)
    start=deploy.index("assert shutil.disk_usage(P).free-__FUTURE__")
    stop=deploy.index('ROOT.mkdir();',start)
    pre='''import sys,types
rawfiles={n:base64.b64decode(v) for n,v in payload['files'].items()}
for n,b in rawfiles.items():assert hashlib.sha256(b).hexdigest()==payload['hashes'][n],n
for name in ('frozen_bindings','budget_inventory','shared_budget','preflight'):
 module=types.ModuleType(name);module.__file__='<stdin-bound-'+name+'>'
 sys.modules[name]=module;exec(compile(rawfiles[name+'.py'],module.__file__,'exec'),module.__dict__)
from frozen_bindings import closure_documents
from preflight import run as run_preflight
from shared_budget import deploy_boundary
def document(n):return json.loads(rawfiles[n])
def load_bound(b):
 prefix=str(ROOT)+'/package/';assert b['path'].startswith(prefix)
 raw=rawfiles[b['path'][len(prefix):]];assert hashlib.sha256(raw).hexdigest()==b['sha256']
 return json.loads(raw)
policy=document('inputs/SNAPSHOT_POLICY.json')
closure_documents(document('inputs/c_request.json'),load_bound,policy['target'])
def preflight():
 return run_preflight(P,ROOT,document('inputs/BUDGET_INVENTORY.json'),cfg,
  document('inputs/ledger_config.json'),document('inputs/BUDGET.json'),'predeploy',policy['original'],rawfiles)
def write_deployment(payload,budget_result):
'''
    tail=deploy.index("'''\ndef main():",stop)
    oldbody=deploy[stop:tail]
    indented=''.join(' '+line+'\n' for line in oldbody.splitlines())
    deploy=deploy[:start]+pre+indented+"deploy_boundary(preflight,write_deployment,payload)\n"+deploy[tail:]
    # No server call can be made by this unapproved/incomplete local candidate.
    marker="    assert not (H/'DEPLOY_ATTEMPT.json').exists()"
    deploy=deploy.replace(marker,"    ready=json.loads((H/'delivery/READINESS.json').read_text())\n    assert ready['execution_authorized'] is True and ready['missing_bindings']==0,'local candidate not authorized/complete'\n"+marker)
    textnew(H/'deploy_once.py',deploy)
    write(H/'delivery/READINESS.json',{'execution_authorized':False,'production_authorized':False,'missing_bindings':len(gaps),'status':'LOCAL_CANDIDATE_NOT_EXECUTED'})
    files={p.relative_to(PKG).as_posix():sha(p) for p in sorted(PKG.rglob('*')) if p.is_file()}
    write(PKG/'FILES.json',files)
    after={str(p):sha(p) for p in (OLD/'package').rglob('*') if p.is_file()}
    write(H/'delivery/ORIGINAL_UNCHANGED.json',{'before':old_files,'after':after,'identical':old_files==after,
      'C_E_unchanged':all(sha(PKG/rel)==h for rel,h in old_manifest.items() if rel.startswith(('C/','E/')))})
    diffs=[]
    for name in ('budget_inventory.py','remote_run.py','deploy_once.py'):
        new=H/name if name!='remote_run.py' else PKG/name
        diffs.extend(difflib.unified_diff((OLD/name).read_text(encoding='utf-8').splitlines(True),new.read_text(encoding='utf-8').splitlines(True),fromfile='v03/'+name,tofile='v04/'+name))
    textnew(H/'delivery/WRAPPER.diff',''.join(diffs))
    write(H/'delivery/BUILD_RESULT.json',{'package_manifest_sha256':sha(PKG/'FILES.json'),'C_plan_sha256':sha(inputs/'c_plan.json'),
      'C_request_sha256':sha(inputs/'c_request.json'),'E_template_sha256':sha(inputs/'e_runtime_unbound_index.json'),
      'registry_sha256':sha(reg),'snapshot_policy_sha256':sha(inputs/'SNAPSHOT_POLICY.json'),'missing_inventory_bindings':len(gaps),
      'files':len(files),'source_snapshot_present_locally':False,'source_copy_not_executed':True})
    print(json.dumps(load(H/'delivery/BUILD_RESULT.json')))
if __name__=='__main__':main()
