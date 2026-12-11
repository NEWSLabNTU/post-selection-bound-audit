import hashlib,json
from pathlib import Path
R=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
result=json.loads((R/'RESULT.json').read_text(encoding='utf-8'))
names=['REPORT.txt','RESULT.json','READ_REQUEST.json','structure_compare.py','remote_readonly_driver.py','LOCAL_SELFTEST.json','SERVER_SELFTEST.json','BINDING_VERIFICATION.json','A_TARGETS_VERIFICATION.json','PAIR_RESULTS.jsonl','ORDER_DIFFERENCES.jsonl','AGGREGATE.json','SERVER_RECORDS.jsonl','NEXT_PREPROCESSING_PROPOSAL.json','autobot_read_config.json','wayformer_read_config.json','READONLY_EXIT.json']
h={'task':'D','version':'v0.47','ready_state':result['status'],'scope':'read-only structural diagnosis only','production_authorized':False,'preprocessing_authorized':False,'close_held_authorized':False,'conversion_executed':False,'preprocessing_executed':False,
 'official_delivery':r'D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\task_D_v0_47_scene_structure_readonly',
 'pairs':151,'deep_equal_pairs':151,'content_difference_pairs':0,'dictionary_order_difference_instances':624,'a_targets_per_model':1463,'ego_targets_per_model':125,
 'evidence':{n:sha(R/n) for n in names},'remaining_blockers':['Tensor equivalence under both frozen AutoBot and Wayformer configurations is NOT tested.','Existing runners are cohort/model restricted; next scoped comparison adapter and Wayformer source binding need review.','Index-only, historical rebinding, source/budget acceptance are not replaced by structural equality.'],
 'next_action':'Review non-executable proposal; no additional server execution without next instruction. SSH finished, no monitoring loop.'}
with (R/'HANDOFF.json').open('x',encoding='utf-8') as f:json.dump(h,f,ensure_ascii=False,indent=2)
files=[{'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(R.rglob('*')) if p.is_file()]
with (R/'VERSION_MANIFEST.json').open('x',encoding='utf-8') as f:json.dump({'files':files,'production_authorized':False,'preprocessing_authorized':False},f,indent=2)
print(json.dumps({'files':len(files),'handoff_sha256':sha(R/'HANDOFF.json'),'manifest_sha256':sha(R/'VERSION_MANIFEST.json'),'result_sha256':sha(R/'RESULT.json'),'report_sha256':sha(R/'REPORT.txt')}))
