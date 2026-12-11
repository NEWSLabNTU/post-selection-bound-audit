"""One bounded LOCAL synthetic CLI suite; new run-name required, raw inputs kept."""
import argparse
import copy
import csv
import gzip
import hashlib
import json
import os
import sqlite3
import subprocess
import sys
from pathlib import Path
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[1]
R=Path(os.environ.get('D_GLUE_RESEARCH_ROOT', str(ROOT.parent)))
C=R/'task_C_batch6_external_approval_v0_2/code'
E=R/'task_E_batch6_readonly_scene_reuse_v0_1/code'
sys.path.insert(0,str(E));sys.path.insert(0,str(ROOT/'code'))
import external_approval_contract as auth
import run_dynamic_autobot_sample as native_e
from budget_forecast import Forecast
from bound_io import binding,load_bound,write_new


def put(p,x):write_new(p,x);return binding(p)
def fixture(root,case):
    root.mkdir();rows=[];batches=[]
    for n in range(1,21):
        targets=['track-'+str(n)]+(['ego'] if n%2==0 else [])
        rows.append({'recording_id':'SYNTHETIC-rec-'+str(n),'actual_anchor_timestamp_us':n*1000000,
          'actual_anchor_token':'SYNTHETIC-token-'+str(n),'member_path':'SYNTHETIC.db',
          'model_timestamps_sha256':'a'*64,'expected_timestamps_sha256':'a'*64,
          'eligible_vehicle_track_ids_json':json.dumps(targets),'eligible_vehicle_target_count':len(targets),
          'batch_id':auth.BATCH_IDS[n-1]})
    def csvfile(p):
        with gzip.open(p,'wt',encoding='utf-8',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
        return binding(p)
    a=csvfile(root/'A.csv.gz');dispatch=csvfile(root/'dispatch.csv.gz')
    rc=binding(R/'task_E_batch6_recovery_approval_v0_1/config/autobot_read_config.json')
    for row in rows:
        bid=row['batch_id'];d=root/bid;d.mkdir()
        ids=put(d/'identities.json',[[row['recording_id'],row['actual_anchor_timestamp_us']]])
        sm=put(d/'sample.json',{'batch_id':bid,'anchors':[row]})
        triples=sorted([[row['recording_id'],row['actual_anchor_timestamp_us'],t] for t in json.loads(row['eligible_vehicle_track_ids_json'])])
        ex=put(d/'expected.json',{'batch_id':bid,'model':'autobot','a_sha256':a['sha256'],
          'sample_sha256':sm['sha256'],'read_config_sha256':rc['sha256'],'expected_training_triplets':triples,
          'expected_target_count':len(triples),'expected_ego_training_targets':sum(t[2]=='ego' for t in triples),
          'expected_scene_sdc_mappings':1})
        batches.append({'batch_id':bid,'recordings':1,'identities':ids,'sample':sm,'a_targets':a,'models':{'autobot':ex}})
    source={'a_list':a,'fixed_dispatch':dispatch,'batches':batches,'read_configs':{'autobot':rc},
      'budget':{'strata':{'scenario_allocated_mean_per_anchor_bytes':{q:4096 for q in ('Q1','Q2','Q3','Q4')}}}}
    formal=put(root/'formal.json',source)
    endpoint={'kind':'unix','path':str(root/'NEVER_OPEN.sock')};db=root/'state.sqlite'
    cfg=put(root/'scheduler.json',{'ledger_path':str(db),'endpoint':endpoint,
         'allocation_quantum_bytes':4096,'per_artifact_allocation_margin_bytes':65536})
    old_binding=binding(R/'task_D_v0_12_held_preserving_gate_recovery/config/HELD_EXCEPTION_BINDING.json')
    old=load_bound(old_binding)['reservation']
    bridge=ROOT/'tests/held_live_stub.py'
    held={'binding':old_binding,'bridge':binding(bridge),'checker':binding(bridge)}
    completed={}
    for b in batches[:5]:
        d=root/b['batch_id']; bid=b['batch_id']; p=put(d/'historical_plan.json',{'synthetic':True,'batch_id':bid})
        ap=put(d/'historical_approval.json',{'approved':True,'scope':'ISOLATION_SYNTHETIC_ONLY','plan_sha256':p['sha256']})
        man=put(d/'historical_manifest.json',{'synthetic':True,'batch_id':bid})
        ix=put(d/'historical_index.json',{'synthetic':True,'batch_id':bid})
        gate=put(d/'historical_gate.json',{'synthetic':True,'status':'PASS'})
        accepted=put(d/'historical_accepted.json',{'status':'PASS','batch_id':bid,'plan_sha256':p['sha256'],'manifest':man,'index':ix})
        completed[bid]=put(d/'completed_proof.json',{'schema':'task-d-completed-batch-binding-v1','batch_id':bid,
            'plan':p,'approval':ap,'accepted_receipt':accepted,'manifest':man,'index':ix,'gate_result':gate})
    registry=put(root/'registry.json',{'SYNTHETIC_ONLY':True,'production_authorized':False})
    risk=put(root/'risk.json',{'SYNTHETIC_ONLY':True,'historical_gap':213})
    original=[{'recording_id':rows[5]['recording_id'],'reservation':{'task_id':'SYNTHETIC-original-rec'},
        'commit':{'token':'SYNTHETIC-original-rec','committed_bytes':4096},'output_root':str(root/'old_recording')}]
    failure=put(root/'old_failure.json',{'completed_recordings':original})
    dummy=put(root/'old_binding.json',{'SYNTHETIC_ONLY':True})
    index_source=put(root/'index_source.json',{'schema':'task-c-index-only-v1','batch_id':auth.BATCH_IDS[5],
        'isolation_root':str(root),'source':{'plan':dummy,'dispatch_spec':dummy,'failure_receipt':failure,
             'ledger_snapshot':dummy,'revalidation_registry':registry}})
    template=load_bound(binding(R/'task_E/v0_13_external_approval/config/runtime_production.template.json'))
    template.update(mode='REAL_SNAPSHOT_ISOLATION',continuation_mode=auth.RECOVERY_TAG)
    temp=put(root/'E_template.json',template)
    ecodes={p.name:binding(p)['sha256'] for p in E.glob('*.py')};ccodes={p.name:binding(p)['sha256'] for p in C.glob('*.py')}
    e={'entry':binding(E/'run_dynamic_autobot_sample.py'),'python':sys.executable,'timeout_seconds':30,
       'code_sha256':ecodes,'template':temp,'read_config':rc,'artifact_root_field':'batch_artifact_root',
       'unitraj':{'root':str(root/'NO_UNITRAJ'),'source_sha256':{}}}
    limits={}
    for b,row in zip(batches[5:],rows[5:]):
        size=native_e.limits_for(int(row['eligible_vehicle_target_count']),template['limits'])
        limits[b['batch_id']]={'autobot_logical_bytes':size['logical_limit_bytes'],'autobot_reservation_bytes':size['reservation_bytes'],
           'recording_order':[row['recording_id']],'recording_limits':{row['recording_id']:{'logical_limit_bytes':5242880,
               'reservation_bytes':5308416,'runtime':{'logical_limit_bytes':67108864,'reservation_bytes':67174400}}},
           'max_recording_reservation_bytes':72482816,'index_maximum_reservation_bytes':134217728}
    cb={row['batch_id']:put(root/('rows-'+row['batch_id']+'.json'),{'rows':[row]}) for row in rows[6:]}
    policy=put(root/'POLICY_SYNTHETIC.json',{'SYNTHETIC_ONLY':True})
    plan={'schema':'task-d-executable-continuation-v1','mode':'ISOLATION_E2E','continuation_mode':auth.RECOVERY_TAG,
      'authorization':{k:False for k in ('production','continuation','index_only_recovery','training','full_h5','wayformer')},
      'run_id':'SYNTHETIC-'+case,'execution':copy.deepcopy(auth.EXECUTION),'controller':binding(ROOT/'code/production_cli.py'),
      'controller_support_files':[binding(p) for p in (ROOT/'code').glob('*.py') if p.name!='production_cli.py'],
      'formal_plan':formal,'batch_ids':auth.BATCH_IDS[5:],'already_completed_batch_ids':auth.BATCH_IDS[:5],
      'batches':[{'batch_id':b['batch_id'],'identities':b['identities']} for b in batches[5:]],
      'scheduler_config':cfg,'endpoint':endpoint,'rpc_timeout_seconds':10,'isolation_root':str(root),
      'output_namespace':str(root/'run'),'forbidden_production_paths':['/NEVER/PRODUCTION'],
      'native_E':e,'native_C':{'code_root':str(C),'code_sha256':ccodes,'dbroot':str(root/'NO_DB'),'map_root':str(root/'NO_MAP')},
      'components':{'dispatcher':{'entry':binding(ROOT/'code/c_dispatch_adapter.py'),'python':sys.executable,'timeout_seconds':30},
                    'sample_writer':{'entry':e['entry'],'python':sys.executable,'timeout_seconds':30}},
      'corrected_checker':binding(E/'corrected_target_gate.py'),'shared_reservation_function':binding(E/'reservation_semantics_v1.py'),
      'gate_environment':'unitraj_cu128','runtime_cbound':cb,'readonly_maps':policy,'sync_font_discovery':policy,
      'batch_limits':limits,'budget_policy':{'future_index_policy':'MAXIMUM_RESERVED_PER_REMAINING_INDEX'},
      'historical_revalidation_registry':registry,'held_exception':held,'index_recovery_source':index_source,
      'completed_batch_evidence':list(completed.values())}
    rec={'schema':auth.RECOVERY_SCHEMA,'start_batch_id':auth.BATCH_IDS[5],'batch_actions':copy.deepcopy(auth.RECOVERY_ACTIONS),
      'completed_batch_evidence':completed,'batch6_source_registry':registry,
      'source_213_risk':{'accepted':True,'scene_count':213,'evidence':risk},
      'old_held_exact_exception':{'token':auth.OLD_HELD_TOKEN,'state':'HELD','reserved_bytes':1073741824,
        'actual_written_bytes':0,'close_or_release':False,'broaden':False,'binding':old_binding},
      'general_resume':False,'automatic_failed_resume':False,'reconvert_completed_batches':False,
      'code_config_scope':auth.recovery_code_config_scope(plan)}
    plan['recovery_contract']=rec
    status={'current_free_bytes':8000000000000,'inflight_unwritten_bytes':1073741824,'reserve_free_bytes':4000000000000,
      'stages':{s:{'committed_bytes':8192,'reserved_bytes':1073741824 if s=='autobot_h5' else 0,
             'fixed_overhead_bytes':4294967296,'cap_bytes':900000000000 if s=='scenes' else 1100000000000}
             for s in ('scenes','autobot_h5','wayformer_h5')}}
    state_rows=[old,{'token':'SYNTHETIC-original-rec','task_id':'SYNTHETIC-original-rec','state':'COMMITTED',
       'output_root':original[0]['output_root'],'actual_written_bytes':4096}]
    by={r['batch_id']:[(r['recording_id'],r['actual_anchor_timestamp_us'])] for r in rows}
    f=Forecast(plan,source,by,rows); future=f.check({**status,'reservations':state_rows})
    future_total=sum(v['future_bytes'] for v in future['stages'].values())
    if case=='extra_held':state_rows.append({**old,'token':'SYNTHETIC-new-held'})
    if case=='changed_old_held':state_rows[0]={**old,'actual_written_bytes':4096}
    if case=='budget_completion':status['stages']['scenes']['cap_bytes']=future['stages']['scenes']['projected_completion_bytes']-1
    if case=='df_completion':status['current_free_bytes']=4000000000000+status['inflight_unwritten_bytes']+future_total-1
    if case=='df_realtime':status['current_free_bytes']=4000000000000+status['inflight_unwritten_bytes']-1
    # budget_next is an explicit test-only oversized next-call argument injection
    # in the harness, not an invalid index maximum rejected by earlier validation.
    with sqlite3.connect(db) as conn:
        conn.execute('create table status(value text)');conn.execute('insert into status values (?)',(json.dumps(status),))
        conn.execute('create table reservations(value text)')
        conn.executemany('insert into reservations values (?)',[(json.dumps(x),) for x in state_rows])
    if case=='bad_code':plan['controller_support_files'][0]['sha256']='0'*64
    if case=='bad_source':plan['index_recovery_source']['sha256']='0'*64
    if case=='bad_sample':
        source=copy.deepcopy(source);source['batches'][5]['sample']['sha256']='0'*64
        plan['formal_plan']=put(root/'bad_formal.json',source)
    if case=='wrong_range':plan['batch_ids']=auth.BATCH_IDS[6:]
    if case=='isolation_as_production':plan['mode']='PRODUCTION'
    rec['code_config_scope']=auth.recovery_code_config_scope(plan)
    pb=put(root/'plan.json',plan)
    approval={'approved':case!='false_approval','scope':'ISOLATION_SYNTHETIC_ONLY','mode':'ISOLATION_E2E',
      'continuation_mode':auth.RECOVERY_TAG,'plan_sha256':pb['sha256'],'batch_ids':plan['batch_ids'],
      'endpoint':endpoint,'scheduler_config_sha256':cfg['sha256'],'output_namespace':plan['output_namespace'],
      'cpu_processes':1,'internal_threads':1,'load_data_workers':1,'gate_environment':'unitraj_cu128',
      'recovery_contract':rec,**{k:False for k in ('wayformer','full_h5','training','retry','scheduler_restart','close_held',
          'general_resume','automatic_failed_resume','reconvert_completed_batches')}}
    ab=put(root/'SYNTHETIC_ONLY_APPROVAL.json',approval)
    if case=='approval_mode_mismatch':
        approval['mode']='PRODUCTION'
        ab=put(root/'MISMATCHED_SYNTHETIC_APPROVAL.json',approval)
    if case in ('existing_run','existing_output'):
        (root/'run').mkdir()
        if case=='existing_output':(root/'run'/auth.BATCH_IDS[5]).mkdir()
    hb=put(root/'HARNESS.json',{'case':case,'database':str(db),'original_recordings':original})
    return pb,ab,hb


def main():
    p=argparse.ArgumentParser();p.add_argument('--run-name',required=True);p.add_argument('--supplement-only',action='store_true');a=p.parse_args()
    out=ROOT/'test_results'/a.run_name;out.mkdir(parents=True,exist_ok=False)
    cases=['positive_boundary','index_fail','gate_identity','gate_nonpass','gate_wrong_receipt','gate_wrong_manifest',
      'bad_plan','bad_code','bad_source','bad_sample','false_approval','isolation_as_production','wrong_range',
      'extra_held','changed_old_held','df_realtime','df_completion','budget_completion','budget_next',
      'old_index_path','wrong_batch','wrong_manifest','existing_run','existing_output','batch7_fail','batch8_fail','gate7_fail']
    if a.supplement_only:cases=['approval_mode_mismatch','actual_C_index_isolation_reject','actual_C_dispatch_isolation_reject']
    results=[]
    for case in cases:
        d=out/case;pb,ab,hb=fixture(d,case)
        argv=[sys.executable,'-B',str(ROOT/'tests/local_cli_harness.py'),hb['path'],'run','--plan',pb['path'],
          '--plan-sha256','0'*64 if case=='bad_plan' else pb['sha256'],'--approval',ab['path'],'--approval-sha256',ab['sha256']]
        proc=subprocess.run(argv,stdin=subprocess.DEVNULL,capture_output=True,text=True,encoding='utf-8',errors='replace',timeout=60)
        raw=json.loads((d/'RAW_RESULT.json').read_text(encoding='utf-8')) if (d/'RAW_RESULT.json').exists() else {}
        ops=[x['operation'] for x in raw.get('trace',[]) if x['operation'] not in
             ('actual_C_index_validation_record','test_fault_oversized_next_reservation_argument','actual_C_index_entry','actual_C_dispatch_entry')]
        wanted=(['index6','gate0006','dispatch0007'] if case in ('positive_boundary','batch7_fail','actual_C_dispatch_isolation_reject') else
          ['index6','gate0006','dispatch0007','gate0007','dispatch0008'] if case=='batch8_fail' else
          ['index6','gate0006','dispatch0007','gate0007'] if case=='gate7_fail' else
          ['index6','gate0006'] if case.startswith('gate_') else
          ['index6'] if case in ('index_fail','old_index_path','wrong_batch','wrong_manifest','actual_C_index_isolation_reject') else [])
        expected_exit=0 if case=='positive_boundary' else 1
        errors={'budget_next':'next reservation exceeds stage budget',
          'budget_completion':'forecast exceeds stage budget','df_realtime':'live df next-write floor rejected',
          'df_completion':'forecast completion disk floor rejected'}
        predicate_ok=case not in errors or errors[case] in proc.stderr
        item={'case':case,'argv':argv,'exit_code':proc.returncode,'stdout':proc.stdout,'stderr':proc.stderr,
          'actual_calls':ops,'expected_calls':wanted,'matched':ops==wanted and proc.returncode==expected_exit and predicate_ok,
          'budget_failure_predicate_verified':predicate_ok if case in errors else None,
          'plan':pb,'approval':ab,'raw_result':binding(d/'RAW_RESULT.json') if raw else None}
        put(d/'CASE_RESULT.json',item);results.append(item)
    report={'scope':'LOCAL_CLI_SYNTHETIC_ONLY_NOT_NATIVE_E2E','cases':results,
      'matched':sum(x['matched'] for x in results),'total':len(results),'production_authorized':False}
    put(out/'RESULT.json',report);print(json.dumps({'matched':report['matched'],'total':len(results),'output':str(out)}))
    return 0 if all(x['matched'] for x in results) else 1

if __name__=='__main__':raise SystemExit(main())
