import collections,hashlib,json
from pathlib import Path
R=Path(__file__).resolve().parent;E=R/'server_evidence'
def read(p):return json.loads(p.read_text(encoding='utf-8'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(name,obj):
 with (R/name).open('x',encoding='utf-8') as f:json.dump(obj,f,ensure_ascii=False,indent=2)
native=read(E/'regular/run/isolated-full151-plus1/dispatch.result.json')['native_receipt']
run=read(E/'reports/lifecycle_actual_D_CLI.receipt.json');status=read(E/'regular/final_status.json')
before=read(E/'reports/lifecycle_production_before.json');after=read(E/'reports/lifecycle_production_after.json')
details=read(R/'FAILURE_DETAILS_READONLY_V2.json');events=details['test_events']
controls=json.loads(read(E/'reports/CONTROL_RESULT.json')['stdout'])
comparison=read(E/'reports/FULL_RECORDING_SHA_COMPARISON.json')
assert comparison['compared']==comparison['mismatch_count']==151
assert controls['status']=='PASS' and run['exit_code']==0
assert before['sha256']==after['sha256']=='53ea93eac51f2bce94bf5f18703c3793e30809489f00034707a09cbc29ecb771'
assert all(r['state'] in ('COMMITTED','CLOSED_RESIDUAL') for r in status['reservations'])
assert all(p['state']=='ABSENT' for p in details['processes'].values())
assert details['test_openers']['returncode']==1 and not details['test_openers']['stdout']
event_map={}
peaks={}
for row in events:
 p=json.loads(row['payload_json']);token=p.get('token')
 event_map.setdefault(token,[]).append({**row,'payload':p})
 if row['kind']=='write_authorized':
  amount=p['actual_written_bytes']+p['next_write_bytes']
  peaks[token]=max(peaks.get(token,0),amount)
records=[]
for rec in native['recordings']:
 t=rec['timing'];hold=rec['runtime_hold'];rt=rec['runtime_close']['token'];pt=rec['commit']['token']
 he=next(x for x in event_map[rt] if x['kind']=='reservation_held')
 ce=next(x for x in event_map[rt] if x['kind']=='held_reservation_closed')
 pe=next(x for x in event_map[pt] if x['kind']=='reservation_committed')
 assert hold['hold_return_unix_ns']<t['exit_observed_unix_ns']<ce['unix_ns']<pe['unix_ns']
 records.append({'recording_id':rec['recording_id'],'scenes':rec['commit']['scenarios'],'worker':rec['worker'],
  'timing':{**t,'cleanup_from_convert_complete_seconds':(t['publish_committed_unix_ns']-t['convert_complete_unix_ns'])/1e9,'spawn_to_publish_commit_seconds':(t['publish_committed_unix_ns']-t['spawn_unix_ns'])/1e9},
  'runtime_hold':hold,'runtime_close':rec['runtime_close'],'publish_commit':rec['commit'],
  'ledger_sequence':{'runtime_held':he['sequence'],'runtime_closed':ce['sequence'],'publication_committed':pe['sequence']},
  'event_times':{'held_ns':he['unix_ns'],'closed_ns':ce['unix_ns'],'committed_ns':pe['unix_ns']},
  'exit_fence':rec['exit_fence'],'wait_evidence':rec['wait_evidence'],
  'observed_helpers':rec['process_boundary']['child_calls'],'readonly_maps':rec['readonly_maps']})
next_created=min(x['unix_ns'] for x in event_map[records[1]['publish_commit']['token']] if x['kind']=='reservation_created')
assert records[0]['event_times']['closed_ns']<records[0]['event_times']['committed_ns']<next_created<records[1]['timing']['spawn_unix_ns']
headroom=[]
for row in status['reservations']:
 if not row['task_id'].startswith('d46-c1103'):continue
 is_index=row['component']=='batch_index'
 headroom.append({'task_id':row['task_id'],'token':row['token'],'state':row['state'],
  'actual_committed_or_closed_residual_bytes':row['actual_written_bytes'],
  'original_reserved_bytes':row['reserved_bytes'],
  'maximum_reserved_bytes':134217728 if is_index else row['reserved_bytes'],
  'peak_recorded_write_authorization_requirement_bytes':peaks.get(row['token']),
  'peak_scope':'max(actual_written_bytes + next_write_bytes) from retained write_authorized events; not measured physical peak or a future upper-bound guarantee'})
result={'status':'STOPPED_FINAL_ROUND_SCENE_SHA_MISMATCH_NO_RETRY','tool_approval_denied':False,
 'round_attempts':1,'production_authorized':False,'production_close_authorized':False,'production_restore_authorized':False,'continuation_authorized':False,'retry':False,
 'actual_test_plan_sha256':sha(E/'regular/plan.json'),'actual_test_approval_sha256':sha(E/'regular/ISOLATED_APPROVAL.json'),
 'test_approval_scope':'ISOLATION_E2E ONLY; production plan authorization flags remain false',
 'code_manifest_sha256':sha(R/'package/RUN_FILES.json'),
 'upstream_C_handoff_sha256':'8c9b41f01ee01815f65b8785149f121060f0e10998df8acfc636f7f0f52db6e5',
 'map':{'fixture_cases':15,'fixture_exit':read(E/'reports/MAP_FIXTURE_RESULT.json')['exit_code'],'current_baseline_sha256':sha(E/'reports/maps.current.json'),'scope':'NEW_CURRENT_BASELINE_NOT_HISTORICAL_SOURCE_PROOF','real_positive':all(r['readonly_maps']['status']=='READONLY_MAP_BINDING_VERIFIED' for r in records)},
 'linux_controls':controls,
 'regular':{'actual_cli_exit':run['exit_code'],'actual_cli_seconds':(run['finished_ns']-run['started_ns'])/1e9,'recordings':2,'scenes':152,'records':records,'runtime_closed_publish_committed_before_next_reservation_and_spawn':True,
  'publication_post_children_validation':native['publication_post_children_validation'],
  'independent_post_dispatcher_exit_check':{'status':'ASSERTIONS_EXECUTED_WITHOUT_FAILURE_BEFORE_SHA_REJECTION','evidence':'frozen run_lifecycle.py verify_completed lines 113-130 plus traceback at later line136; arrays were not persisted because SHA rejection preceded PUBLISHED_POSTEXIT write','separate_persisted_after_exit_snapshot':False},
  'index_sizing':native['index_sizing'],'index_commit':native['index_commit'],'all_test_tokens_terminal':True,'reservation_count':len(status['reservations']),'inflight_unwritten_bytes':status['inflight_unwritten_bytes']},
 'full_recording_sha':{'compared':151,'match':0,'mismatch':151,'field_comparison':details['first_pair_field_diagnosis'],'all151_field_comparison':'NOT_RUN; stop rule; first pair findings cannot be extrapolated','equivalence_accepted':False},
 'six_items':{'1_regular_lifecycle':'EXECUTED: 2 rec/152 scenes, own tokens terminal, event order verified; parent pre-return snapshot PASS; D post-exit assertion passed but separate output interrupted by later SHA failure',
  '2_full_recording_scene_sha':'FAIL: 151/151 SHA differ; bounded first-pair field diagnosis only',
  '3_timing':'MEASURED: startup/convert/cleanup including hold-wait-close-commit; no extrapolation guarantee',
  '4_batch6_index_only_and_boundary_cases':'NOT_RUN_STOP_RULE; regular small index success is not this acceptance',
  '5_historical_2_to_6_precise_rebinding':'NOT_RUN_THIS_ROUND; original records preserved, no new approved registry',
  '6_budget':'ISOLATED_ACTUAL_GATES_AND_HEADROOM_AVAILABLE; production forecast not freshly validated or approved'},
 'headroom':headroom,'test_final_committed_bytes':status['stages']['scenes']['committed_bytes'],
 'prior_failed_tests':read(E/'reports/RETAINED_PRIOR_ISOLATION.json'),
 'production_records_unchanged':True,'production_business_sha256':after['sha256'],'production_counts':after['counts'],'production_unsettled':after['unsettled'],
 'owned_process_end_evidence':details['processes'],'test_openers':details['test_openers'],'isolated_scheduler_exit':read(E/'regular/scheduler.exit.json'),
 'known_unexecuted_harness_issue':{'path':'package/run_lifecycle.py:138','query':'SELECT * FROM events ORDER BY seq','actual_schema_column':'sequence','executed':False,'reason_unexecuted':'preceding SHA mismatch raised','fixed_or_retried':False},
 'post_stop_collection_notes':['First read-only event query used seq instead of sequence; saved error, corrected local collector only. Frozen package unchanged.','First field decoder excluded collections.defaultdict and stopped decoding; original result retained; standard-library whitelist extended for read-only same one-pair analysis. No tests/conversion repeated.'],
 'remaining_decision':'No production approval package issued. Review all151 byte/field discrepancy and pending acceptance tomorrow; no semantic-equivalence override, code patch, configuration workaround or additional test tonight.'}
save('RESULT.json',result)
save('HEADROOM.json',headroom)
save('EVENT_ORDER_EVIDENCE.json',{'first':records[0]['ledger_sequence'],'second':records[1]['ledger_sequence'],'first_closed_ns':records[0]['event_times']['closed_ns'],'first_committed_ns':records[0]['event_times']['committed_ns'],'second_reservation_created_ns':next_created,'second_spawn_ns':records[1]['timing']['spawn_unix_ns'],'strict_order':True})
save('FROZEN_PACKAGE_REVERIFY.json',{'all_match':all(sha(R/'package'/n)==h for n,h in read(R/'package/RUN_FILES.json').items()),'files':len(read(R/'package/RUN_FILES.json'))})
assert read(R/'FROZEN_PACKAGE_REVERIFY.json')['all_match']
print(json.dumps({'result_sha256':sha(R/'RESULT.json'),'headroom':headroom,'cli_seconds':result['regular']['actual_cli_seconds'],'timing':[r['timing'] for r in records],'states':dict(collections.Counter(x['state'] for x in status['reservations']))},indent=2))
