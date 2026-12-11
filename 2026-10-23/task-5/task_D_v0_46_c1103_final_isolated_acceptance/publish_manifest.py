import hashlib,json
from pathlib import Path
R=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
result=json.loads((R/'RESULT.json').read_text(encoding='utf-8'))
evidence=['REPORT.md','RESULT.json','HEADROOM.json','EVENT_ORDER_EVIDENCE.json','FAILURE_DETAILS_READONLY_V2.json','FROZEN_PACKAGE_REVERIFY.json','server_evidence/reports/FULL_RECORDING_SHA_COMPARISON.json','server_evidence/reports/LIFECYCLE_RESULT.json','server_evidence/reports/maps.current.json','server_evidence/reports/CONTROL_RESULT.json','server_evidence/regular/run/isolated-full151-plus1/dispatch.result.json','server_evidence/regular/plan.json','package/RUN_FILES.json']
handoff={'task':'D','version':'v0.46','ready_state':result['status'],'production_authorized':False,'production_close_authorized':False,'production_resume_authorized':False,'retry_authorized':False,
 'server_root':'/mnt/disk1/thsxw/unitraj_av2_v1/isolation/d46_final_a1',
 'official_delivery':r'D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\task_D_v0_46_c1103_final_isolated_acceptance',
 'upstream_C_handoff_sha256':result['upstream_C_handoff_sha256'],'actual_isolation_plan_sha256':result['actual_test_plan_sha256'],
 'evidence':{n:sha(R/n) for n in evidence},'completed':'real map fixtures + Linux controls + 151+1 conversion/runtime close/publication/index; all own test tokens terminal',
 'blocker':'151/151 old/new scene SHA mismatch; first pair shows three key-order differences only, not all151 proof; no semantic override',
 'not_run':['batch6 real index-only/boundary cases','historical 2-6 new rebinding registry','production completion budget approval','H5/gate/Wayformer/training','any production close/restore/resume'],
 'production_business_sha256':result['production_business_sha256'],'production_records_unchanged':True,'next_action':'Stop tonight; root reviews evidence and decides tomorrow; no candidate production approval issued'}
with (R/'HANDOFF.json').open('x',encoding='utf-8') as f:json.dump(handoff,f,ensure_ascii=False,indent=2)
files=[{'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(R.rglob('*')) if p.is_file()]
with (R/'VERSION_MANIFEST.json').open('x',encoding='utf-8') as f:json.dump({'files':files,'production_authorized':False,'status':result['status']},f,indent=2)
print(json.dumps({'files':len(files),'handoff_sha256':sha(R/'HANDOFF.json'),'manifest_sha256':sha(R/'VERSION_MANIFEST.json'),'result_sha256':sha(R/'RESULT.json'),'report_sha256':sha(R/'REPORT.md')}))
