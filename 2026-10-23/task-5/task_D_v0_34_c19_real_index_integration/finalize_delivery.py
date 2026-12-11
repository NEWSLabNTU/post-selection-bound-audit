import hashlib,json
from pathlib import Path
R=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,o):
    with p.open('x',encoding='utf-8') as f:json.dump(o,f,indent=2,ensure_ascii=False,sort_keys=True);f.write('\n')
for run in ('a1','a2'):
    d=R/'server_evidence'/run/'reports'
    before=json.loads((d/'production_before.json').read_text());after=json.loads((d/'production_after.json').read_text())
    assert before['sha256']==after['sha256']
ordinary=R/'server_evidence/ordinary/dispatch.result.json'
assert json.loads(ordinary.read_text())['status']=='PASS'
files=[{'path':p.relative_to(R).as_posix(),'sha256':sha(p),'bytes':p.stat().st_size}
       for p in sorted(R.rglob('*')) if p.is_file() and '__pycache__' not in p.parts]
manifest={'schema':'task-d-minimum-reproducibility-v1','version':'v0.34','files':files,
 'excludes':['VERSION_MANIFEST.json','HANDOFF.json'],'server_files_deleted':False}
save(R/'VERSION_MANIFEST.json',manifest)
save(R/'HANDOFF.json',{'task':'D','version':'v0.34','ready_state':'REAL_REGULAR_PATH_PASS_INDEX_ONLY_SOURCE_COMMIT_CHECK_BLOCKED',
 'official_directory':r'D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\task_D_v0_34_c19_real_index_integration',
 'report':{'path':'reports/REPORT.md','sha256':sha(R/'reports/REPORT.md')},
 'draft_plan':{'path':'config/MACHINE_PLAN_DRAFT_V0_34.json','sha256':sha(R/'config/MACHINE_PLAN_DRAFT_V0_34.json'),'approved':False},
 'C_code_package_sha256':'ebe386883d7b7c87cf9f2f15a1cc49c9f8b59582a128ceb2149661fcb1ebeb2f',
 'D_controller_sha256':sha(R/'package/D/production_cli.py'),'D_adapter_sha256':sha(R/'package/D/c_dispatch_adapter.py'),
 'regular_real_test':{'state':'PASS','recordings':2,'scenes':2,'dispatcher_result_sha256':sha(ordinary),'H5':False},
 'index_only_real_test':{'state':'BLOCKED_PRE_RESERVATION','error':'source allocated bytes changed since commit',
   'first_recording':'2021.05.21.11.47.54_veh-27','allocated_difference_bytes':8192,'file_tree_hash_also_differs':True,
   'source_published_scene_hashes_v0_33':'3532/3532 PASS; distinct from whole-tree commit hash',
   'C_owner_action_required':'Review and bind reusable published content vs original whole-tree/runtime commit; do not silently skip equality/hash',
   'new_index_reservations':0,'new_index_held':0},
 'pending_real_cases':['3532-scene index-only success','summary semantic/key-order equality on new output','old partial locator rejection','overmax pre-reserve rejection','minus-quantum prewrite rejection','extra HELD rejection'],
 'production_records_unchanged':True,'production_service_restarted':False,'production_HELD_changed':False,
 'test_services':'new isolated services exited after finite tests','server_namespaces':['/mnt/disk1/thsxw/unitraj_av2_v1/isolation/d34_idx_a1','/mnt/disk1/thsxw/unitraj_av2_v1/isolation/d34_idx_a2'],
 'production_authorization':False,'budget_snapshot_four_hard_gates':'PASS_NOT_AUTHORIZATION',
 'margin_table':'reports/FOUR_COLUMN_MARGIN_TABLE.json','manifest_sha256':sha(R/'VERSION_MANIFEST.json')})
print(json.dumps({'files_registered':len(files),'manifest_sha256':sha(R/'VERSION_MANIFEST.json'),'handoff_sha256':sha(R/'HANDOFF.json'),
 'report_sha256':sha(R/'reports/REPORT.md'),'plan_sha256':sha(R/'config/MACHINE_PLAN_DRAFT_V0_34.json')}))
