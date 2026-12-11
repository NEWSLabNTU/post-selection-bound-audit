import hashlib,json
from pathlib import Path
R=Path(__file__).resolve().parent;E=R/'server_evidence'
def load(p):return json.loads(p.read_text(encoding='utf-8'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
controls=load(R/'DEPLOY_CONTROL_SSH.stdout');control=load(E/'reports/CONTROL_RESULT.json');c=json.loads(control['stdout'])
failure=json.loads((E/'regular/run/isolated-full151-plus1/dispatch.stderr').read_text().splitlines()[0])['native_failure']
cur=failure['current'];result=load(E/'reports/LIFECYCLE_RESULT.json')
before=load(E/'reports/lifecycle_production_before.json');after=load(E/'reports/lifecycle_production_after.json')
assert before['sha256']==after['sha256'] and before['counts']==after['counts']
status=load(E/'regular/final_status.json');remaining=[r for r in status['reservations'] if r['state'] in ('ACTIVE','HELD')]
receipt=load(E/'reports/lifecycle_actual_D_CLI.receipt.json')
summary={'schema':'task-d-c1101-real-acceptance-v1','status':'BLOCKED_SDK_IMPORT_REQUIRED_FC_LIST_CHILD_REJECTED',
 'production_authorized':False,'production_modified':False,'production_business_sha256':after['sha256'],'production_counts':after['counts'],
 'C_handoff_sha256':sha(Path(r'D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\task_C_v1_10_1\HANDOFF.json')),
 'actual_deployment_manifest_sha256':sha(R/'package/RUN_FILES.json'),
 'actual_D_plan_sha256':sha(E/'regular/plan.json'),
 'linux_controls':c,'known_unrelated_stat':controls['known_unrelated_stat'],
 'actual_CLI':receipt,'CLI_elapsed_seconds':(receipt['finished_ns']-receipt['started_ns'])/1e9,
 'SDK_direct_branch_review':'COMPLETED_LIMITED_SOURCE_REVIEW_NO_ARBITRARY_NATIVE_ESCAPE_CLAIM',
 'original_full_recording_test':{'locked_scenes':152,'locked_recordings':2,'completed_recordings':0,'converted_scenes':0,'second_recording_started':False},
 'failure':{'phase':'load_sdk / Matplotlib font discovery','call':"subprocess.check_output(['fc-list', '--help'])",'rejection':'recording worker may not launch/exec another process',
 'worker':cur['worker_identity'],'wait_evidence':cur['wait_evidence'],'worker_result':cur['worker_result'],'C_process_boundary_unchanged':True},
 'isolated_unsettled':remaining,'isolated_scheduler_exit':load(E/'regular/scheduler.exit.json'),
 'six_acceptance_items':[
 {'id':1,'name':'real regular lifecycle, terminal before next, postexit publication zero drift','state':'BLOCKED_BEFORE_FIRST_SCENE'},
 {'id':2,'name':'complete151 original/new scene SHA comparison','state':'NOT_RUN_NO_NEW_SCENES'},
 {'id':3,'name':'startup / conversion / cleanup timing','state':'FAILED_IMPORT_ONLY_NO_USABLE_CONVERSION_RATE'},
 {'id':4,'name':'batch6 real index-only and exact/minusunit/overmax/extraheld/oldpath controls','state':'NOT_RUN_THIS_VERSION'},
 {'id':5,'name':'historical2-6 exact revalidation','state':'CONTRACT_READ_NOT_EXECUTED_THIS_VERSION'},
 {'id':6,'name':'four hard budget gates plus headroom','state':'RUNTIME_WIRED_IN_ACTUAL_D_TEST_CLI; PRODUCTION_DRAFT_INCOMPLETE_NOT_AUTHORIZED'}],
 'next_owner_action':'C to resolve required synchronous fc-list font-discovery compatibility without silently disabling process fence; no retry by D until corrected contract/version.',
 'no_production_close_resume_no_H5_no_model':True,'retry_count':0}
with (R/'RESULT.json').open('x',encoding='utf-8') as f:json.dump(summary,f,ensure_ascii=False,indent=2)
handoff={'ready_state':summary['status'],'scope':'isolated acceptance only','production_authorized':False,
 'report':'REPORT.md','result':{'path':'RESULT.json','sha256':sha(R/'RESULT.json')},
 'real_control_result':{'path':'server_evidence/reports/CONTROL_RESULT.json','sha256':sha(E/'reports/CONTROL_RESULT.json')},
 'actual_D_plan':{'path':'server_evidence/regular/plan.json','sha256':sha(E/'regular/plan.json')},
 'actual_code_manifest':{'path':'package/RUN_FILES.json','sha256':sha(R/'package/RUN_FILES.json')},
 'original_failure':{'path':'server_evidence/regular/run/isolated-full151-plus1/dispatch.stderr','sha256':sha(E/'regular/run/isolated-full151-plus1/dispatch.stderr')},
 'server_root':'/mnt/disk1/thsxw/unitraj_av2_v1/isolation/d41_life_a1','remaining_blocker':summary['next_owner_action'],
 'production_business_sha256':after['sha256'],'production_records_unchanged':True}
with (R/'HANDOFF.json').open('x',encoding='utf-8') as f:json.dump(handoff,f,ensure_ascii=False,indent=2)
print(json.dumps(handoff,indent=2))
