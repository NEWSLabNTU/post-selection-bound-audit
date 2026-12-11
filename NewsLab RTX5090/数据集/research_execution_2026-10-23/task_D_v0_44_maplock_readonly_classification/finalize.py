import hashlib,json
from pathlib import Path
r=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
e=json.loads((r/'READONLY_EVIDENCE.json').read_text())
result={'status':'READONLY_CLASSIFICATION_COMPLETE_NO_RETRY','mkdir_call_rejected':True,'new_directory_write_required_at_failure':'UNPROVEN','pretest_maplocks_existence':'UNPROVEN_NO_PRETEST_STAT','current_maplocks':e['maplocks'],'lock_file_path':'CONDITIONAL_ON_MISSING_GPKG','lock_lifecycle':['open w','LOCK_EX','save_to_disk','LOCK_UN','close'],'lock_unlink_in_this_function':False,'failed_call_reached_lock_creation':False,'sdk_invoked':False,'server_written':False,'close_held_invoked':False,'production_authorized':False,'test_retry':False,'source_bindings':e['sources']}
with (r/'RESULT.json').open('x',encoding='utf-8') as f:json.dump(result,f,ensure_ascii=False,indent=2)
paths=['REPORT.md','RESULT.json','READONLY_EVIDENCE.json','source/gpkg_mapsdb.py','source/map_factory.py']
handoff={'task':'D','version':'v0.44','ready_state':result['status'],'production_authorized':False,'retry_authorized':False,'evidence':{p:sha(r/p) for p in paths},'remaining_decision':'Root/C route evaluation only; no implementation or further acceptance authorized by this report.','official_delivery':r'D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\task_D_v0_44_maplock_readonly_classification'}
with (r/'HANDOFF.json').open('x',encoding='utf-8') as f:json.dump(handoff,f,ensure_ascii=False,indent=2)
files=[{'path':p.relative_to(r).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(r.rglob('*')) if p.is_file()]
with (r/'VERSION_MANIFEST.json').open('x',encoding='utf-8') as f:json.dump({'files':files,'server_write_actions':0},f,indent=2)
print(json.dumps({'files':len(files)+1,'handoff_sha256':sha(r/'HANDOFF.json'),'report_sha256':sha(r/'REPORT.md'),'manifest_sha256':sha(r/'VERSION_MANIFEST.json')},indent=2))
