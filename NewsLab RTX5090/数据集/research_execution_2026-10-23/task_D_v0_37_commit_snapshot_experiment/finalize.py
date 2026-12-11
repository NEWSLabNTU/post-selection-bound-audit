import hashlib,json
from pathlib import Path
root=Path(__file__).resolve().parent
def load(p):return json.loads(p.read_text(encoding='utf-8'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,x):
    with p.open('x',encoding='utf-8') as f:json.dump(x,f,ensure_ascii=False,indent=2,sort_keys=True);f.write('\n')
ev=root/'final_evidence/files';f=load(ev/'reports/FINAL.json');receipt=load(ev/'reports/observed_cli.receipt.json')
pre=load(ev/'reports/production_before.json');post=load(ev/'reports/production_after.json')
status=load(ev/'regular/final_status.json')
assert f['status']=='OBSERVATION_COMPLETE' and pre['sha256']==post['sha256']
assert all(r['state']=='COMMITTED' for r in status['reservations'])
assert f['comparisons'][0]['allocated_difference']==8192 and f['comparisons'][1]['allocated_difference']==0
assert not any(f['rec0_at_second_commit'][k] for k in ('removed','added','changed'))
result={**f,'cli_elapsed_seconds':(receipt['finished_ns']-receipt['started_ns'])/1e9,
 'dispatcher_elapsed_seconds':(f['dispatcher_exit']['finished_unix_ns']-f['dispatcher_identity']['started_unix_ns'])/1e9,
 'isolated_reservations_count':len(status['reservations']),'isolated_unsettled':[],
 'production_business_sha256_before':pre['sha256'],'production_business_sha256_after':post['sha256'],
 'production_counts':post['counts'],'historical_perfile_commit_baseline_recovered':False,
 'source_binding_loosened':False,'production_recovery_authorized':False}
save(root/'RESULT.json',result)
save(root/'HANDOFF.json',{'version':'D-0.37','ready_state':'ONE_REAL_OBSERVER_RUN_COMPLETE_POSTCOMMIT_TORCH_TEMP_CLEANUP_IDENTIFIED',
 'report':'REPORT.md','result':{'path':'RESULT.json','sha256':sha(root/'RESULT.json')},
 'server_root':'/mnt/disk1/thsxw/unitraj_av2_v1/isolation/d37_obs_a1',
 'single_real_test_run':True,'production_ledger_unchanged':True,'C_production_code_changed':False,
 'index_only_recovery_status':'BLOCKED_STRICT_HISTORICAL_SOURCE_BINDING_UNCHANGED',
 'remaining_decision':'C runtime/commit lifecycle and explicitly reviewed historical source binding; no further D experiment or production action',
 'production_close':False,'production_index6':False,'production_gate6':False,'production_continuation':False})
files=[{'path':p.relative_to(root).as_posix(),'sha256':sha(p),'bytes':p.stat().st_size} for p in sorted(root.rglob('*')) if p.is_file()]
save(root/'VERSION_MANIFEST.json',{'version':'D-0.37','files':files})
print(json.dumps({'status':result['status'],'cli_seconds':result['cli_elapsed_seconds'],'dispatcher_seconds':result['dispatcher_elapsed_seconds'],
 'registered_files':len(files),'report_sha256':sha(root/'REPORT.md'),'result_sha256':sha(root/'RESULT.json'),
 'handoff_sha256':sha(root/'HANDOFF.json'),'manifest_sha256':sha(root/'VERSION_MANIFEST.json')},indent=2))
