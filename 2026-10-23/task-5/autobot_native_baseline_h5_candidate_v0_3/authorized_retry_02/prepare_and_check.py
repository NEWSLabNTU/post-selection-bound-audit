"""Local stdlib budget integration checks. Never calls ledger/RPC/SDK/SSH."""
import ast,copy,difflib,hashlib,json,sys,time
from pathlib import Path
HERE=Path(__file__).resolve().parent;CAND=HERE.parent;WORK=CAND.parent
OLD=WORK/'autobot_native_baseline_h5_candidate_v0_2'
sys.path.insert(0,str(CAND))
import future_obligations as F
import h5_budget as B
import h5_contract as C
import shared_budget as S
def raw(p):return Path(p).read_bytes()
def sha(p):return hashlib.sha256(raw(p)).hexdigest()
def load(p):return json.loads(raw(p).decode('utf-8-sig'))
def put(p,obj):
    p=Path(p);p.parent.mkdir(parents=True,exist_ok=True)
    data=obj if isinstance(obj,bytes) else (json.dumps(obj,ensure_ascii=True,indent=2,sort_keys=True)+'\n').encode('ascii')
    with p.open('xb') as f:f.write(data)
def replace_derived(p,obj):
    # Preserve previous handoff byte-for-byte before refreshing derived files.
    put(HERE/'prior_handoff'/p.name,raw(p))
    p.write_bytes((json.dumps(obj,ensure_ascii=True,indent=2,sort_keys=True)+'\n').encode('ascii'))
def bind(p):return {'path':str(Path(p).resolve()),'sha256':sha(p)}

def prepare_documents():
    cfgpath=WORK/'task_D_recovery_morning_snapshot_20261026/evidence/files/configs/task_C_cross_stage_ledger_v1_0/production.json'
    assert sha(cfgpath)=='1fea061fd6537ea27f01a47fafac49291ede93b0faae82860f2a567474e7d7a3'
    cfg=load(cfgpath);groups=[];rows=[]
    for split in ('train','dev'):
        src=WORK/'h5_native_baseline_inputs_draft_v0_2'/('PARTIAL_REGISTRY_'+split.upper()+'.json')
        recs=[r['recording_id'] for r in load(src)['recordings']]
        ids=F.h5_ids(split,recs)
        groups.append({'id':'autobot_h5/'+split,'recording_ids':recs,'task_ids':ids,'evidence':[bind(src)],
                       'note':'roster only; no H5 authorization or per-task ceiling established'})
        for ident in ids:
            kind=ident.rsplit('/',1)[1]
            mode=('CURRENT_RECORDING' if kind in ('publication','runtime') else 'CURRENT_CONTROL_POOL' if kind=='@control' else 'CURRENT_DIRECTORIES') if split=='train' else 'EXTERNAL_TASK'
            rows.append({'id':ident,'scope':'autobot_h5/'+split,'stage':'autobot_h5','mode':mode,
                         'ceiling_bytes':None,'amount_evidence':None,'task':None})
    for stage in sorted(set(cfg['budgets'])-{'autobot_h5'}):
        groups.append({'id':stage+'/all_registered','task_ids':None,'evidence':[bind(cfgpath)],
                       'zero_remaining_evidence':None,'note':'complete future task roster/ceilings not established; null is not zero'})
    scope={'schema':'h5-future-scope-v1','status':'DRAFT_NOT_EXECUTION_AUTHORIZATION','complete':False,
           'stage_budgets':cfg['budgets'],'stage_budget_evidence':bind(cfgpath),'scopes':groups}
    amounts={'schema':'h5-future-amounts-v1','status':'DRAFT_NOT_EXECUTION_AUTHORIZATION','complete':False,
             'tasks':rows,'unknown_stage_tasks':['scenes/all_registered','wayformer_h5/all_registered']}
    put(CAND/'FUTURE_SCOPE_DRAFT.json',scope);put(CAND/'FUTURE_OBLIGATIONS_DRAFT.json',amounts)
    plan=load(CAND/'PLAN_CANDIDATE.json');plan['version']='local_candidate_v0_3'
    plan['future_scope']=bind(CAND/'FUTURE_SCOPE_DRAFT.json');plan['future_obligations']=bind(CAND/'FUTURE_OBLIGATIONS_DRAFT.json')
    plan['readiness']['complete_future_inventory']='WIRED; incomplete independent scope/amounts reject; no numeric forecast available'
    assert not any(plan['permissions'].values())
    replace_derived(CAND/'PLAN_CANDIDATE.json',plan)
    pending=load(CAND/'APPROVAL_PENDING.json');pending['binding'].update(plan_sha256=sha(CAND/'PLAN_CANDIDATE.json'),
        future_scope_sha256=sha(CAND/'FUTURE_SCOPE_DRAFT.json'),future_obligations_sha256=sha(CAND/'FUTURE_OBLIGATIONS_DRAFT.json'))
    assert pending['approved'] is False and pending['h5_build_authorized'] is False
    replace_derived(CAND/'APPROVAL_PENDING.json',pending)
    return cfg

def checks(cfg):
    results=[];code_before={p.name:sha(p) for p in CAND.glob('*.py')}
    def check(name,fn,want=None):
        if want is None:
            observed=fn();results.append({'name':name,'status':'PASS','observed':observed})
        else:
            try:fn()
            except C.Rejected as exc:
                assert want in str(exc),(name,str(exc));results.append({'name':name,'status':'EXPECTED_REJECTION','error':str(exc)})
            else:raise AssertionError('did not reject: '+name)
    fixture=HERE/'SYNTHETIC_ONLY';fixture.mkdir()
    evidence=fixture/'evidence.json';put(evidence,{'synthetic':True,'not_authorization':True})
    e=bind(evidence)
    plan={'split':'train','limits':{'publication_reserved_bytes':100,'runtime_reserved_bytes':20,
            'allocation_quantum':4096,'artifact_margin':65536},
          'control':{'maximum_files':4,'file_bytes':1,'directory_allowance_bytes':4096},
          'publication_root':'/synthetic/p','runtime_root':'/synthetic/r','project_root':'/synthetic/absent'}
    registry={'recordings':[{'recording_id':'T'}]};groups=[];rows=[]
    for split,rid in (('train','T'),('dev','D')):
        ids=F.h5_ids(split,[rid]);groups.append({'id':'autobot_h5/'+split,'recording_ids':[rid],'task_ids':ids,'evidence':[e]})
        for i,ident in enumerate(ids):
            kind=ident.rsplit('/',1)[1]
            if split=='train':
                mode='CURRENT_RECORDING' if i<2 else 'CURRENT_CONTROL_POOL' if i==2 else 'CURRENT_DIRECTORIES'
                ceiling=[100,20,278528,4096][i];task=None
            else:mode='EXTERNAL_TASK';ceiling=7;task={'task_id':'dev'+str(i),'stage':'autobot_h5','component':'fixture','output_root':'/synthetic/dev/'+str(i)}
            rows.append({'id':ident,'scope':'autobot_h5/'+split,'stage':'autobot_h5','mode':mode,'ceiling_bytes':ceiling,'amount_evidence':[e],'task':task})
    for stage,ceiling in (('scenes',11),('wayformer_h5',13)):
        ident=stage+'/fixture';groups.append({'id':stage+'/all_registered','task_ids':[ident],'evidence':[e]})
        rows.append({'id':ident,'scope':stage+'/all_registered','stage':stage,'mode':'EXTERNAL_TASK','ceiling_bytes':ceiling,'amount_evidence':[e],
                     'task':{'task_id':stage+'-future','stage':stage,'component':'fixture','output_root':'/synthetic/'+stage}})
    scope={'schema':'h5-future-scope-v1','complete':True,'stage_budgets':cfg['budgets'],'scopes':groups}
    amounts={'schema':'h5-future-amounts-v1','complete':True,'tasks':rows}
    def validate(s=scope,a=amounts):return len(F.validate_documents(s,a,cfg,plan,registry))
    check('complete_train_dev_other_stages',lambda:validate())
    missing=copy.deepcopy(scope);missing['scopes']=[g for g in missing['scopes'] if g['id']!='autobot_h5/dev']
    check('omit_dev_rejected',lambda:validate(missing),'scope omitted')
    missing2=copy.deepcopy(scope);missing2['scopes']=missing2['scopes'][:-1]
    check('omit_registered_other_stage_rejected',lambda:validate(missing2),'scope omitted')
    dup=copy.deepcopy(amounts);dup['tasks'].append(dup['tasks'][0])
    check('duplicate_obligation_rejected',lambda:validate(scope,dup),'omitted/extra/duplicated')
    unknown=copy.deepcopy(amounts);unknown['tasks'][4]['ceiling_bytes']=None
    check('unknown_bytes_rejected',lambda:validate(scope,unknown),'unknown/invalid')
    duplicate=copy.deepcopy(amounts);duplicate['tasks'][5]['task']=duplicate['tasks'][4]['task']
    check('duplicate_external_identity_rejected',lambda:validate(scope,duplicate),'duplicate/conflicting')
    for name,obj in [('scope.json',scope),('amounts.json',amounts),('config.json',cfg),('inventory.json',{'entries':[]})]:put(fixture/name,obj)
    plan.update(future_scope=bind(fixture/'scope.json'),future_obligations=bind(fixture/'amounts.json'),scheduler_config=bind(fixture/'config.json'),inventory=bind(fixture/'inventory.json'))
    empty={'reservations':[],'artifacts':[],'inventory':[],'unwritten':0}
    budget=B.Budget(plan,registry,'a'*64)
    expected={'autobot_h5':282772,'scenes':11,'wayformer_h5':13}
    def forecast_all():
        v,_=budget.future.forecast(empty,4,69632,False);assert v==expected;return {'expected':expected,'actual':v}
    check('forecast_all_registered_stages',forecast_all)
    task=rows[4]['task']
    for state in ('ACTIVE','HELD','COMMITTED'):
        r={**task,'token':'synthetic','state':state,'reserved_bytes':7,'actual_written_bytes':3}
        art={k:v for k,v in task.items() if k!='output_root'};art.update(path=task['output_root'],actual_allocated_bytes=3)
        sums={'reservations':[r],'artifacts':[art] if state=='COMMITTED' else [],'unwritten':0 if state=='COMMITTED' else 4,'inventory':[]}
        def accounted(s=sums,state=state):
            future,_=budget.future.forecast(s,4,69632,False);assert future['autobot_h5']==282765
            gate=S.evaluate(s,cfg,4000001000000,future,{})
            assert gate['stages']['autobot_h5']['reserved']==(0 if state=='COMMITTED' else 7)
            return {'state':state,'future':future,'unchanged_gate':gate}
        check(state+'_mutually_exclusive_future_vs_ledger',accounted)
    bad={**task,'token':'x','state':'CLOSED_RESIDUAL','reserved_bytes':7,'actual_written_bytes':3}
    check('external_failed_residual_not_completion',lambda:F.ledger_coverage(task,7,{'reservations':[bad],'artifacts':[]}),'closed residual')
    collision={**task,'token':'x','state':'ACTIVE','reserved_bytes':7,'actual_written_bytes':0,'output_root':'/different'}
    check('ledger_identity_collision',lambda:F.ledger_coverage(task,7,{'reservations':[collision],'artifacts':[]}),'identity collision')
    own=budget.future.recording_task(0,'publication');row={**own,'token':'own','state':'ACTIVE','reserved_bytes':100,'actual_written_bytes':0}
    ownsum={'reservations':[row],'artifacts':[],'unwritten':100,'inventory':[]}
    check('old_current_task_not_resume',lambda:budget.future.forecast(ownsum,4,69632,False),'current attempt task already exists')
    budget.reserved(0,'publication',{'token':'own'})
    check('actual_cli_receipt_consumes_pending',lambda: {'future':budget.future.forecast(ownsum,4,69632,False)[0],'pending':budget.pending})
    assert budget.future.forecast(ownsum,4,69632,False)[0]['autobot_h5']==282672
    # Exercise the real Budget.check call into the unchanged formula, replacing
    # only live inventory collection and filesystem free-space with plain data.
    old_collect,old_disk=B.collect,B.shutil.disk_usage
    B.collect=lambda *a,**k:ownsum
    class Space:free=4000001000000
    B.shutil.disk_usage=lambda p:Space()
    try:check('actual_Budget_check_shared_formula_synthetic_io',lambda:budget.check(5))
    finally:B.collect=old_collect;B.shutil.disk_usage=old_disk
    check('real_draft_unknowns_reject',lambda:F.validate_documents(load(CAND/'FUTURE_SCOPE_DRAFT.json'),load(CAND/'FUTURE_OBLIGATIONS_DRAFT.json'),cfg,load(CAND/'PLAN_CANDIDATE.json'),registry),'inventory incomplete')
    check('approval_cannot_omit_future_bindings',lambda:C.validate_approval({'sha256':'p'},'m',{'sha256':'r'},{'binding':{}},
       {**plan,'expected':{'train':{'scenes':1,'targets':1,'recordings':1}},'control_root':'/synthetic/c'}),'full binding differs')
    for p in CAND.glob('*.py'):compile(p.read_bytes(),str(p),'exec')
    code_after={p.name:sha(p) for p in CAND.glob('*.py')};assert code_before==code_after
    put(HERE/'CHECKS.json',{'status':'LOCAL_STDLIB_SYNTHETIC_ONLY','results':results,'code_before':code_before,'code_after':code_after,
       'live_ledger_rpc':0,'sdk_imports':0,'h5_builds':0,'linux_tests':0,'source_bytes_unchanged_during_tests':True})
    print(json.dumps({'checks':len(results),'all_expected':True,'runtime_ledger_sdk':'NOT_RUN','code_unchanged':True}))

if __name__=='__main__':
    if (HERE/'CHECKS.json').exists():raise RuntimeError('checks already recorded')
    cfg=prepare_documents();checks(cfg)
