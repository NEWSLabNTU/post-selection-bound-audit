"""Summarize already retrieved evidence. No network or production actions."""
import hashlib,json,time
from datetime import datetime,timezone
from pathlib import Path
BASE=Path(__file__).resolve().parent
OUT=BASE/'execution_01'
SNAP=OUT/'snapshot_20261025T134950Z'
W=SNAP/'files/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0006'
def read(p):return json.loads(Path(p).read_text(encoding='utf-8-sig'))
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def write(n,d):
 with (OUT/n).open('x',encoding='utf-8',newline='\n') as f:json.dump(d,f,ensure_ascii=False,sort_keys=True,indent=2);f.write('\n')
def events(n):return {r['kind']:r['data'] for r in map(json.loads,(OUT/n).read_text(encoding='utf-8').splitlines())}
dep=events('deploy.stdout.jsonl');close=events('close.stdout.jsonl');launch=events('launch.stdout.jsonl')
state=read(SNAP/'SNAPSHOT.json');c=read(W/'recovered_index.result.json');e=read(W/'e_native_receipt.json');model=read(W/'autobot.result.json');v=read(W/'INDEX_VALIDATION_RECORD.json');req=read(W/'e_writer.request.json');accepted=read(W/'ACCEPTED_BATCH.json')
assert accepted['status']=='PASS' and e['status']=='PASS' and c['status']=='PASS'
assert close['close_final']['status']=='PASS' and close['close_final']['call_count']==1
assert state['failed'] is None and state['final'] is None and state['controller_exit'] is None
assert accepted['plan_sha256']=='9aa4e119498d86e66e563727007f23d3bb5a4cb82be873153ca4a5e6071c3ffd'
assert e['external_authorization']['controller_plan_sha256']==accepted['plan_sha256']
assert e['external_authorization']['approval_sha256']==sha(OUT/'USER_EXECUTION_APPROVAL.json')
edges={k:{'C':v['products'][fn],'E_request':req[k],'equal':v['products'][fn]==req[k]} for k,fn in [('scene_manifest','scene_manifest.json'),('batch_index','production_manifest.json'),('conversion_binding','conversion_binding.json'),('dataset_mapping','dataset_mapping.pkl')]}
assert all(x['equal'] for x in edges.values())
checker=e['checker'];wanted=('status','targets_expected','targets_actual','missing_count','unexpected_count','duplicate_identity_count','unmapped_count','expected_ego_training_targets','expected_ego_training_targets_present','scene_sdc_mappings_expected','scene_sdc_mappings_passed','cheap_identity_check')
timings={}
for label in ('index_only','e_native'):
 l=read(W/(label+'.launch.json'));x=read(W/(label+'.exit.json'));assert x['exit_code']==0 and not x['timed_out']
 timings[label]={'pid':l['pid'],'start_ticks':l['start_ticks'],'start_ns':l['started_unix_ns'],'finish_ns':x['finished_unix_ns'],'elapsed_ns':x['finished_unix_ns']-l['started_unix_ns'],'exit_code':x['exit_code'],'argv':l['argv']}
oldtokens={r['token']:r for r in close['before_business']['records']['reservations']}
assert len(c['recordings'])==24 and all(r['token'] in oldtokens and oldtokens[r['token']]['state']=='COMMITTED' for r in c['recordings'])
new_scene_rows=[r for r in state['this_run_reservations'] if 'train-s02-batch-0006-rec-' in r['task_id']]
assert not new_scene_rows
e_state=next(r for r in state['this_run_reservations'] if r['token']==e['commit']['token']);i_state=next(r for r in state['this_run_reservations'] if r['token']==v['index_commit']['token'])
assert e_state['state']==i_state['state']=='COMMITTED'
old=next(r for r in state['unsettled'] if r['token'].startswith('973e'));assert old==oldtokens[old['token']]
summary={
 'status':'PRODUCTION_BATCH6_ACCEPTED_BATCH7_STARTED_CONTINUING',
 'observation_local_utc':'2026-10-25T13:49:50Z','observation_server_ns':state['server_ns'],'observation_server_utc':datetime.fromtimestamp(state['server_ns']/1e9,timezone.utc).isoformat(),
 'plan_sha256':accepted['plan_sha256'],'approval_sha256':sha(OUT/'USER_EXECUTION_APPROVAL.json'),'approval_evidence_sha256':sha(OUT/'USER_OPERATION_APPROVAL_EVIDENCE.json'),
 'unchanged_frozen_plan':sha(BASE/'final/MACHINE_PLAN_FINAL_PENDING_EXECUTION_APPROVAL.json')==accepted['plan_sha256'],
 'deployment':{'bound_package_files':199,'additional_approval_records':2,'deployed_count':dep['deployment_final']['count'],'local_deployment_manifest_sha256':sha(BASE/'final/DEPLOYMENT_FILES_PROPOSED.json'),'transport_exit':read(OUT/'DEPLOY_EXIT.json'),'fresh_four_gates':dep['four_gates']},
 'close':{'final':close['close_final'],'native_receipt':json.loads(close['close_call_returned']['stdout']),'native_exit':close['close_call_returned']['exit_code'],'independent_writer_four_way':close['writer_identity'],'existing_scan':close['existing_process_scan'],'before_tree':close['before_tree'],'after_tree':close['after_tree'],'business_before_sha256':close['before_business']['sha256'],'business_after_sha256':close['after_business']['sha256'],'before_counts':close['before_business']['counts'],'after_counts':close['after_business']['counts']},
 'launch':{'supervisor':launch['supervisor_launch'],'controller':launch['CONTROLLER_LAUNCH.json'],'fresh_four_gates':launch['four_gates_before_launch']},
 'batch6':{'accepted':accepted,'accepted_sha256':sha(W/'ACCEPTED_BATCH.json'),'index_validation_sha256':sha(W/'INDEX_VALIDATION_RECORD.json'),'index_products':v['products'],'index_reservation':i_state,'index_actual_commit':v['index_commit'],'C_to_E_bindings':edges,'original_recording_tokens_reused':24,'new_original_scene_reservations':len(new_scene_rows),'scene_conversion_invocation':'index_only_entry, no recording converter invoked for batch6; original committed tokens reused','E_receipt_sha256':sha(W/'e_native_receipt.json'),'E_result_sha256':sha(W/'autobot.result.json'),'checker_result':model['checker_result'],'checker_counts':{k:checker[k] for k in wanted},'checker_exit_code':e['checker_returncode'],'H5':e['h5'],'actual_bytes':e['actual_bytes'],'logical_and_reservation_limits':e['limits'],'E_reservation':e_state,'E_commit':e['commit'],'timings':timings,'sample_gate_targets_per_second':859/(timings['e_native']['elapsed_ns']/1e9),'rate_scope':'Observed batch6 frozen sample gate including native writer/checker; not whole-H5 throughput prediction','external_authorization':e['external_authorization'],'warnings':(W/'autobot_sample/checker.stderr').read_text(encoding='utf-8')},
 'handoff_current_state':{'controller':state['controller'],'supervisor':state['supervisor'],'service':state['service'],'batch7_admission':state['batch7_admission'],'unsettled':state['unsettled'],'free_bytes':state['free_bytes'],'counts':state['counts'],'stages':state['stages'],'controller_exit':None,'FAILED':None,'FINAL':None},
 'monitoring':'Ended after batch6 accepted and actual batch7 publication/runtime reservations with observed bytes. No continuing SSH, timers, automation, signals or restart.',
 'boundaries':['Batch7-20 still running, not yet accepted or completed.','No Wayformer/full H5/training/dev/reconversion authorized or initiated.','Only specified historical index HELD closed once; old 1GiB HELD unchanged.','New normal runtime closures are authorized only by fixed successful lifecycle; no failed residual cleanup.','213-scene accepted provenance boundary and ordering-before-full-H5/training restrictions remain.','No code/plan/list changes; all frozen package hashes preserved.']}
write('SUMMARY.json',summary)
write('HANDOFF.json',{'status':summary['status'],'summary':'SUMMARY.json','summary_sha256':sha(OUT/'SUMMARY.json'),'plan_sha256':summary['plan_sha256'],'approval_sha256':summary['approval_sha256'],'batch6_accepted_sha256':summary['batch6']['accepted_sha256'],'last_snapshot':'snapshot_20261025T134950Z/SNAPSHOT.json','last_snapshot_sha256':sha(SNAP/'SNAPSHOT.json'),'production_continues':True,'monitoring_active':False,'close_calls':1,'controller_start_calls':1,'service_restart_calls':0,'remaining':'Future batch7-20 terminal results not observed in this approved monitoring turn.','initial_reviewer_denial':'Local helper apply_patch denied as stale stop instruction; original absent confirmed. One retry succeeded after parent supplied authenticated later approval. No workaround.'})
paths=sorted(p for p in OUT.rglob('*') if p.is_file())
manifest={'files':[{'path':str(p.relative_to(OUT)),'bytes':p.stat().st_size,'sha256':sha(p)} for p in paths],'operational_transport':{'path':str(BASE/'execute_authorized_once.py'),'sha256':sha(BASE/'execute_authorized_once.py')},'production_package_changed':False}
write('FILES_SHA256.json',manifest)
print(json.dumps({'handoff':str(OUT/'HANDOFF.json'),'handoff_sha256':sha(OUT/'HANDOFF.json'),'summary_sha256':sha(OUT/'SUMMARY.json'),'files_manifest_sha256':sha(OUT/'FILES_SHA256.json'),'files':len(paths),'sample_targets_per_second':summary['batch6']['sample_gate_targets_per_second']},ensure_ascii=True))
