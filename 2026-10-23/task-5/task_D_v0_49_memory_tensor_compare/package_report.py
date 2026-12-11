"""Generate a minimal local delivery from immutable captured evidence."""
import hashlib,json,shutil
from pathlib import Path
import exact_inputs
HERE=Path(__file__).resolve().parent;OUT=HERE/'delivery';OUT.mkdir()
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(p,x):
    with Path(p).open('x',encoding='utf-8') as f:json.dump(x,f,indent=2,ensure_ascii=False)
shutil.copytree(HERE/'package_v2',OUT/'package')
shutil.copytree(HERE/'readback_20261025_110933',OUT/'evidence')
for name in ['REPORT.txt','FAILURE_READONLY.json','FAILURE_READONLY.stderr','platform.py.source',
             'DEPLOY_RESULT.json','DEPLOY.stdout','DEPLOY.stderr','PREFLIGHT.json','deploy_once.py','readback.py','failure_readonly.py']:
    shutil.copyfile(HERE/name,OUT/name)
save(OUT/'LOCAL_SELFTEST.json',exact_inputs.selftest())
final=json.loads((OUT/'evidence/FINAL.json').read_text())
worker=json.loads((OUT/'evidence/compatibility/reports/result.json').read_text())
readback=json.loads((OUT/'FAILURE_READONLY.json').read_text())
result={'status':'COMPATIBILITY_BLOCKED_H5PY_PLATFORM_SUBPROCESS_REAL_COMPARISON_NOT_RUN',
        'plan_sha256':sha(OUT/'package/plan.json'),'local_comparator_tests':20,'local_comparator_status':'PASS',
        'server_comparator_selftests':'NOT_RUN','hdf5_fileobj_compatibility':'NOT_RUN_IMPORT_FAILED',
        'real_scene_pairs':0,'target_pairs':{'autobot':0,'wayformer':0},'retry_count':0,
        'error':worker['error'],'platform_source':{'path':readback['platform']['path'],'sha256':readback['platform']['sha256']},
        'elapsed_worker_seconds':(worker['finished_ns']-worker['started_ns'])/1e9,'peak_rss_kib':worker['peak_rss_kib'],
        'reservations':final['ledger_final']['reservations'],'test_root_allocated_bytes':readback['allocated_total'],
        'worker_identity':worker['worker'],'worker_exit_code':1,
        'test_scheduler':{'pid':2322945,'start_ticks':637478986,'last_observed':'RUNNING','cleanup':'NOT_EXECUTED_PPID_ASSERTION_FAILED'},
        'production_operations':False,'persistent_h5_created':False,'map_operations':False,
        'blocked_action':'permit additional actual platform subprocess callsite; needs reviewed C-owned boundary decision',
        'action_denied_by_tool':False,'action_rejected_by_runtime_guard':True,'outcome_uncertain':False,
        'pending':['C compatibility scope','D service cleanup identity correction','test HELD/service disposition','all native comparison acceptance']}
save(OUT/'RESULT.json',result)
support={n:sha(OUT/n) for n in ['package/plan.json','package/exact_inputs.py','package/native_memory.py','package/compare_worker.py','package/run_comparison.py','RESULT.json','REPORT.txt','evidence/FINAL.json','evidence/compatibility/reports/result.json']}
save(OUT/'HANDOFF.json',{'task':'D','version':'0.49','ready_state':result['status'],'production_authorized':False,
 'delivery_root':r'D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\task_D_v0_49_memory_tensor_compare',
 'server_root':'/mnt/disk1/thsxw/unitraj_av2_v1/isolation/d49_mem_a1','supporting_hashes':support,
 'completed':['implementation frozen/deployed','local 20 exact-comparator tests','isolated compatibility attempted once','bounded failure readback'],
 'not_run':['151 scene comparison','native memory HDF5 compatibility','production recovery/index/close/conversion/training'],
 'blockers':result['pending']})
files={p.relative_to(OUT).as_posix():sha(p) for p in sorted(OUT.rglob('*')) if p.is_file()}
save(OUT/'VERSION_MANIFEST.json',{'files':files,'count':len(files)})
print(json.dumps({'delivery':str(OUT),'files':len(files)+1,'hashes':support,'manifest_sha256':sha(OUT/'VERSION_MANIFEST.json')}))
