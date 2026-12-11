"""Actual D PRODUCTION control path, local non-executable approvals only.

Frozen formal/A identities are read, no scenes/DBs/SDK/H5 are consumed. All
external actions use explicitly captured local stubs. A temporary PROJECT
constant remaps Linux geometry to Windows; validation predicates are unchanged.
"""
import copy,json,os,sqlite3,subprocess,sys,time
from pathlib import Path
sys.dont_write_bytecode=True
O=Path(__file__).resolve().parents[1]
R=Path(os.environ['D_GLUE_RESEARCH_ROOT'])
E=R/'task_E_batch6_readonly_scene_reuse_v0_1/code'
sys.path.insert(0,str(E));sys.path.insert(0,str(O/'code'))
import external_approval_contract as auth
from bound_io import binding,load_bound,write_new

def put(p,v):
    p.parent.mkdir(parents=True,exist_ok=True);write_new(p,v);return binding(p)

def fixture(d,fault):
    d.mkdir();project=d/'ISOLATED_TEST_PROJECT';project.mkdir()
    p=load_bound(binding(R/'task_D_batch6_recovery_glue_v0_4/delivery_final/MACHINE_PLAN_CANDIDATE.json'))
    p['controller']=binding(O/'code/production_cli.py')
    p['controller_support_files']=[binding(x) for x in sorted((O/'code').glob('*.py')) if x.name!='production_cli.py']
    p['candidate_only']=False;p['approved']=False;p['production_authorized']=False
    p['test_fixture']='ISOLATED_TEST_FIXTURE_NOT_A_PRODUCTION_APPROVAL'
    p['run_id']='ISOLATED-TEST-'+fault;p['output_namespace']=str(project/'run');p['mode']='PRODUCTION'
    p['isolation_root']=None
    # Purely local test ledger representation; no socket opened and no prod DB exists here.
    db=project/'test_state.sqlite';endpoint={'kind':'unix','path':str(project/'NEVER_OPEN.sock')}
    p['endpoint']=endpoint
    p['scheduler_config']=put(d/'test_config.json',{'ledger_path':str(db),'endpoint':endpoint,
        'allocation_quantum_bytes':4096,'per_artifact_allocation_margin_bytes':65536})
    p['held_exception']['bridge']=binding(O/'tests/held_live_stub.py')
    p['held_exception']['checker']=binding(O/'tests/held_live_stub.py')
    p['native_E']['entry']=binding(E/'run_dynamic_autobot_sample.py')
    p['native_E']['code_sha256']={x.name:binding(x)['sha256'] for x in sorted(E.glob('*.py'))}
    p['native_E']['python']=sys.executable
    p['native_E']['unitraj']={'root':str(project/'SDK_NOT_EXECUTED'),'source_sha256':{}}
    p['components']['dispatcher'].update(entry=binding(O/'code/c_dispatch_adapter.py'),python=sys.executable)
    p['components']['sample_writer'].update(entry=p['native_E']['entry'],python=sys.executable)
    p['corrected_checker']=binding(E/'corrected_target_gate.py')
    p['shared_reservation_function']=binding(E/'reservation_semantics_v1.py')
    # Formal batch JSON itself is unchanged; relocate each bound leaf to its existing local evidence.
    src=load_bound(p['formal_plan'])
    p['batches']=[{'batch_id':b['batch_id'],'identities':{'path':p['relocations'].get(b['identities']['sha256'],b['identities']['path']),'sha256':b['identities']['sha256']}} for b in src['batches'][5:]]
    template=load_bound(p['index_recovery_source'])
    original=load_bound(template['source']['failure_receipt'])['completed_recordings']
    registry=put(d/'SYNTHETIC_REGISTRY_NOT_FOR_C_EXECUTION.json',{'scope':'ISOLATED_TEST_FIXTURE','production_authorized':False})
    p['historical_revalidation_registry']=registry;p['recovery_contract']['batch6_source_registry']=registry
    template['source']['revalidation_registry']=registry
    p['index_recovery_source']=put(d/'SYNTHETIC_INDEX_REQUEST_TEMPLATE.json',template)
    p['recovery_contract']['source_213_risk']={'accepted':True,'scene_count':213,
        'evidence':put(d/'SYNTHETIC_RISK_NOT_USER_ACCEPTANCE.json',{'ISOLATED_TEST_FIXTURE':True,'accepts_real_risk':False})}
    source=put(d/'SYNTHETIC_SOURCE_MANIFEST_NOT_SCENES.json',{'ISOLATED_TEST_FIXTURE':True})
    p['readonly_scene_reuse_by_batch']={auth.BATCH_IDS[5]:{'schema':auth.READONLY_REUSE_SCHEMA,
         'source_manifest':source,'source_root':str(project/auth.READONLY_REUSE_ROOT)}}
    if fault=='module_sha':
        # Wrong actual module bytes (test copy only), while D retains its strict expected hash.
        import shutil
        local=d/'modified_E';shutil.copytree(E,local)
        q=local/'external_approval_contract.py';q.write_bytes(q.read_bytes()+b'\n# SYNTHETIC WRONG MODULE\n')
        p['native_E']['entry']=binding(local/'run_dynamic_autobot_sample.py')
        p['native_E']['code_sha256']={x.name:binding(x)['sha256'] for x in sorted(local.glob('*.py'))}
        p['components']['sample_writer']['entry']=p['native_E']['entry']
        p['corrected_checker']=binding(local/'corrected_target_gate.py')
    p['recovery_contract']['code_config_scope']=auth.recovery_code_config_scope(p)
    pb=put(d/'SYNTHETIC_PLAN.json',p)
    a={'approved':True,'scope':'ISOLATED_TEST_FIXTURE','production_permission':False,'mode':'PRODUCTION',
       'plan_sha256':pb['sha256'],'batch_ids':p['batch_ids'],'endpoint':endpoint,
       'scheduler_config_sha256':p['scheduler_config']['sha256'],'output_namespace':p['output_namespace'],
       'cpu_processes':1,'internal_threads':1,'load_data_workers':1,'gate_environment':'unitraj_cu128',
       'continuation_mode':auth.RECOVERY_TAG,'recovery_contract':p['recovery_contract'],
       **{k:False for k in ('wayformer','full_h5','training','retry','scheduler_restart','close_held','general_resume','automatic_failed_resume','reconvert_completed_batches')}}
    ab=put(d/'SYNTHETIC_ONLY_APPROVAL_NOT_PRODUCTION.json',a)
    old=load_bound(p['held_exception']['binding'])['reservation']
    status={'current_free_bytes':8000000000000,'inflight_unwritten_bytes':1073741824,'reserve_free_bytes':4000000000000,
      'stages':{s:{'committed_bytes':8192,'reserved_bytes':1073741824 if s=='autobot_h5' else 0,
                  **v} for s,v in p['stage_budgets'].items()}}
    rr=[old]+[{'token':x['commit']['token'],'task_id':x['reservation']['task_id'],'output_root':x['output_root'],
              'state':'COMMITTED','actual_written_bytes':x['commit']['committed_bytes']} for x in original]
    with sqlite3.connect(db) as c:
        c.execute('create table status(value text)');c.execute('insert into status values (?)',(json.dumps(status),))
        c.execute('create table reservations(value text)');c.executemany('insert into reservations values (?)',[(json.dumps(x),) for x in rr])
    hb=put(d/'HARNESS.json',{'production_local':True,'e_code_root':str(E),'synthetic_project':str(project),'database':str(db),
        'case':'batch8_fail' if fault=='batch7_no_reuse' else 'positive_boundary','production_fault':fault,'original_recordings':original})
    return pb,ab,hb

def main():
    out=O/'test_results'/('production_propagation'+os.environ.get('D_TEST_SUFFIX',''));out.mkdir(parents=True,exist_ok=False)
    cases=['positive','module_sha','request_missing_reuse','request_wrong_reuse',
           'runtime_missing_reuse','runtime_wrong_reuse','runtime_missing_index','runtime_wrong_index','batch7_no_reuse']
    rows=[]
    for fault in cases:
        d=out/fault;pb,ab,hb=fixture(d,fault)
        argv=[sys.executable,'-B',str(O/'tests/local_cli_harness.py'),hb['path'],'run','--plan',pb['path'],'--plan-sha256',pb['sha256'],
              '--approval',ab['path'],'--approval-sha256',ab['sha256']]
        start=time.time_ns();proc=subprocess.run(argv,stdin=subprocess.DEVNULL,capture_output=True,text=True,encoding='utf-8',errors='replace',timeout=180)
        raw=load_bound(binding(d/'RAW_RESULT.json'));trace=raw['trace']
        ops=[x['operation'] for x in trace if x['operation'] in ('index6','gate0006','dispatch0007','gate0007','dispatch0008')]
        checks=[x for x in trace if x['operation']=='actual_new_E_validate_production_return']
        native=[x for x in trace if x['operation']=='native_inputs_boundary_NOT_EXECUTED']
        wanted=(['index6','gate0006','dispatch0007'] if fault=='positive' else
           ['index6','gate0006','dispatch0007','gate0007','dispatch0008'] if fault=='batch7_no_reuse' else [] if fault=='module_sha' else ['index6'])
        # The production CLI intentionally rejects the outer dispatch7 hard-stop
        # receipt. Reaching it proves wiring, not a successful production run.
        expected_code=1
        positive_details=(len(checks)==(2 if fault=='batch7_no_reuse' else 1) and
             all(x['request']['batch']==next(b for b in load_bound(load_bound(pb)['formal_plan'])['batches'] if b['batch_id']==x['batch_id']) for x in native)) if fault in ('positive','batch7_no_reuse') else len(checks)==0
        if fault=='batch7_no_reuse':
            z=native[-1];positive_details=positive_details and z['batch_id']==auth.BATCH_IDS[6] and 'readonly_scene_reuse' not in z['request'] and 'readonly_scene_reuse' not in z['runtime']['batches'][0]
        expected_error={'positive':'mock boundary receipt forbidden in production','module_sha':'missing/changed bound file','request_missing_reuse':'request readonly scene reuse',
          'request_wrong_reuse':'request readonly scene reuse','runtime_missing_reuse':'entire readonly reuse batch',
          'runtime_wrong_reuse':'entire readonly reuse batch','runtime_missing_index':'entire readonly reuse batch',
          'runtime_wrong_index':'entire readonly reuse batch','batch7_no_reuse':'SYNTHETIC stop before batch8 work'}.get(fault)
        ok=ops==wanted and proc.returncode==expected_code and positive_details and (expected_error is None or expected_error in proc.stderr)
        row={'case':fault,'argv':argv,'start_ns':start,'finish_ns':time.time_ns(),'exit_code':proc.returncode,
          'stdout':proc.stdout,'stderr':proc.stderr,'calls':ops,'expected_calls':wanted,'expected_error':expected_error,
          'E_actual_whole_object_validation_success_count':len(checks),'matched':ok,'raw':binding(d/'RAW_RESULT.json')}
        put(d/'CASE_RESULT.json',row);rows.append(row);print(json.dumps({'case':fault,'matched':ok,'exit':proc.returncode}),flush=True)
    put(out/'RESULT.json',{'cases':rows,'matched':sum(x['matched'] for x in rows),'total':len(rows),
      'scope':'ACTUAL_D_PRODUCTION_CLI_LOCAL_FIXTURE_E_WHOLE_OBJECT_VALIDATOR_REAL_REMOTE_RPC_SDK_H5_STUB',
      'namespace_mapping':'Linux PROJECT geometry remapped only inside test process; same predicates',
      'native_inputs_and_later':'NOT_EXECUTED','production_authorized':False})
    return 0 if all(x['matched'] for x in rows) else 1
if __name__=='__main__':raise SystemExit(main())
