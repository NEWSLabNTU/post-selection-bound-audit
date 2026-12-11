import hashlib,json
from pathlib import Path
R=Path(__file__).resolve().parent
E=R/'server_evidence'
def read(p):return json.loads(p.read_text(encoding='utf-8'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(name,obj):
 with (R/name).open('x',encoding='utf-8') as f:json.dump(obj,f,ensure_ascii=False,indent=2)
native=json.loads((E/'regular/run/isolated-full151-plus1/dispatch.stderr').read_text().splitlines()[0])['native_failure']
cur=native['current'];wr=cur['worker_result'];control=read(E/'reports/CONTROL_RESULT.json');controls=json.loads(control['stdout'])
run=read(E/'reports/lifecycle_actual_D_CLI.receipt.json');before=read(E/'reports/lifecycle_production_before.json');after=read(E/'reports/lifecycle_production_after.json');status=read(E/'regular/final_status.json');stopped=read(R/'STOPPED_STATE.json')
assert controls['status']=='PASS' and control['exit_code']==0
assert before['sha256']==after['sha256']=='53ea93eac51f2bce94bf5f18703c3793e30809489f00034707a09cbc29ecb771'
assert stopped['scene_file_count']==0 and not stopped['second_publication_root_exists']
held=[r for r in status['reservations'] if r['state'] in ('ACTIVE','HELD')]
assert len(held)==2 and all(r['state']=='HELD' for r in held)
helpers=wr['process_boundary']['child_calls']
assert len(helpers)==2 and all(h['status']=='SYNCHRONOUS_WAIT_RETURNED' and h['returncode']==0 and h['wait_return_unix_ns']<cur['child_exit_observed_unix_ns'] for h in helpers)
assert all(h['identity']['parent_pid']==cur['worker_identity']['pid'] and h['identity']['session_id']==cur['worker_identity']['session_id'] and h['identity']['process_group_id']==cur['worker_identity']['process_group_id'] for h in helpers)
for h in helpers:h['observed_call_seconds']=(h['wait_return_unix_ns']-h['started_unix_ns'])/1e9
result={
 'status':'BLOCKED_SDK_MAP_LOCK_WRITE_OUTSIDE_RESERVED_ROOTS_NO_RETRY',
 'tool_approval_denied':False,'runtime_guard_denied_operation':{'operation':'os.mkdir via os.makedirs(exist_ok=True)','target':'/mnt/disk1/thsxw/unitraj_av2_v1/data/raw/nuplan/maps/extracted/nuplan-maps-v1.0/.maplocks','error':wr['error'],'filesystem_change_at_rejected_call':'NOT_PROVEN; Python audit rejection occurs before syscall; no claim that target was newly created'},
 'round_attempts':1,'retry':False,'production_authorized':False,'production_records_unchanged':True,
 'actual_d_plan_sha256':sha(E/'regular/plan.json'),'code_manifest_sha256':sha(R/'package/RUN_FILES.json'),
 'controls':controls,'synchronous_font_helpers':helpers,
 'regular':{'attempted_recordings':1,'completed_recordings':len(native['completed_recordings']),'scene_files':0,'second_recording_dispatched':False,'writer':cur['worker_identity'],'writer_wait':cur['wait_evidence'],'actual_d_cli_exit':run['exit_code'],'actual_d_cli_seconds':(run['finished_ns']-run['started_ns'])/1e9,'source_scene_sha_comparison':'NOT_RUN_ZERO_NEW_SCENES','postexit_commit_immutability':'NOT_RUN_NO_PUBLICATION_COMMIT','runtime_hold':wr['runtime_hold'],'runtime_close':'NOT_CALLED','publish_commit':'NOT_CALLED','next_recording':'NOT_DISPATCHED'},
 'six_items':{'1_regular_lifecycle':'FAIL_CLOSED_AT_FIRST_SCENE_MAP_INITIALIZATION','2_full_recording_scene_sha':'NOT_RUN','3_spawn_ready_convert_cleanup':'FULL_PHASE_TIMES_UNAVAILABLE_ON_FAILURE; outer CLI interval and helper intervals only','4_real_batch6_index_and_boundary_cases':'NOT_RUN_STOP_RULE','5_historical_2_to_6_revalidation':'NOT_RUN_THIS_VERSION; prior evidence preserved, no new approval registry','6_budget':'ISOLATED_INITIAL_AND_RESERVE_GATES_PASSED; production draft not freshly validated or authorized'},
 'retained_isolated_reservations':held,'isolated_inflight_unwritten_bytes':status['inflight_unwritten_bytes'],'control_evidence_committed_bytes':status['stages']['scenes']['committed_bytes'],
 'headroom_rows':[{'task_id':r['task_id'],'actual_committed_bytes':0,'held_actual_recorded_bytes':r['actual_written_bytes'],'reserved_bytes':r['reserved_bytes'],'maximum_reserved_bytes':r['reserved_bytes'],'write_preflight_peak_requirement_bytes':None,'peak_note':'not retained as a full maximum in this failed path; do not infer from final allocation'} for r in held],
 'production_business_sha256':after['sha256'],'production_counts':after['counts'],'production_unsettled':after['unsettled'],
 'owned_process_end_evidence':stopped['processes'],'isolated_scheduler_exit':read(E/'regular/scheduler.exit.json'),
 'remaining_decision':'Root evaluate actual SDK map-lock write boundary before any further implementation/test. No guard weakening, map relocation, new reservation scope, close, or retry performed.'}
save('RESULT.json',result)
bindings={str(p.relative_to(R)).replace('\\','/'):sha(p) for p in [R/'RESULT.json',R/'REPORT.md',R/'STOPPED_STATE.json',E/'reports/CONTROL_RESULT.json',E/'reports/lifecycle_actual_D_CLI.receipt.json',E/'regular/run/isolated-full151-plus1/dispatch.stderr',E/'regular/final_status.json',E/'regular/plan.json',R/'package/RUN_FILES.json',R/'package/code/runtime_contract.py',R/'package/code/recording_worker.py',R/'package/D/production_cli.py']}
save('HANDOFF.json',{'task':'D','version':'v0.43','ready_state':result['status'],'production_authorized':False,'retry_authorized':False,'official_delivery':r'D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\task_D_v0_43_c1102_full_isolated_acceptance','server_isolation_root':'/mnt/disk1/thsxw/unitraj_av2_v1/isolation/d43_full_a1','upstream_C_handoff_sha256':'f44f2e34e6f8e46dff7f23500f5871526debddb6a62937823a24088a1fc1fbe7','actual_plan_sha256':result['actual_d_plan_sha256'],'code_manifest_sha256':result['code_manifest_sha256'],'evidence':bindings,'remaining_blocker':result['remaining_decision'],'no_production_close_restore_resume':True})
print(json.dumps({'result_sha256':sha(R/'RESULT.json'),'handoff_sha256':sha(R/'HANDOFF.json'),'actual_cli_seconds':result['regular']['actual_d_cli_seconds'],'helpers_seconds':[h['observed_call_seconds'] for h in helpers],'bindings':bindings},indent=2))
