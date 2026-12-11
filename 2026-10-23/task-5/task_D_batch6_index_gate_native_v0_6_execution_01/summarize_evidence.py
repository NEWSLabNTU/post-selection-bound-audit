"""Mechanical local report from collected original receipts; no remote operations."""
import hashlib,json
from pathlib import Path
H=Path(__file__).resolve().parent
S=H/'snapshot05';F=S/'files';P=H.parent/'task_D_batch6_index_gate_native_v0_6'
def load(p):return json.loads(p.read_bytes())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def bind(p):return {'path':str(p.relative_to(H)),'sha256':sha(p)}
def save(p,d):
 with p.open('x',encoding='utf-8') as f:json.dump(d,f,ensure_ascii=False,sort_keys=True,indent=2);f.write('\n')
f=load(F/'reports/FINAL.json');e=f['E']['result'];c=e['checker'];i=f['index']['result']
before=load(F/'reports/production_before.json');after=load(F/'reports/production_after.json')
deployment=load(F/'DEPLOYMENT.json');pkg=load(P/'package/FILES.json')
deployment_expected={**pkg,'FILES.json':sha(P/'package/FILES.json')}
readback=load(S/'READBACK.json');runtime=load(F/'reports/E_runtime.json');batch=runtime['batches'][0]
products=i['index_validation_record']['products']
edge={k:{'C_product':products[n],'E_input':batch[k],'exact_equal':products[n]==batch[k]} for k,n in [('scene_manifest','scene_manifest.json'),('conversion_binding','conversion_binding.json'),('dataset_mapping','dataset_mapping.pkl'),('batch_index','production_manifest.json')]}
observed_index={Path(x['path']).name:x for x in readback['index_files']}
index_verified={n:observed_index[n]['sha256']==b['sha256'] for n,b in products.items()}
budgets={}
for name in ('before_index','before_E'):
 b=load(F/'reports'/('budget_'+name+'.json'))
 budgets[name]={k:v for k,v in b.items() if k!='ledgers'}
 budgets[name]['inventory_entries']=len(b['ledgers'])
 budgets[name]['inventory_role_counts']={k:sum(x['kind']==k for x in b['ledgers']) for k in sorted({x['kind'] for x in b['ledgers']})}
 budgets[name]['raw_evidence']=bind(F/'reports'/('budget_'+name+'.json'))
tokens=[{**r,'unused_capacity_released_bytes':r['reserved_bytes']-r['actual_written_bytes']} for r in f['test_reservations']]
durations={k:{'start_ns':r['start_ns'],'finish_ns':r['finish_ns'],'duration_ns':r['finish_ns']-r['start_ns'],'seconds':(r['finish_ns']-r['start_ns'])/1e9,'exit_code':r['exit_code']} for k,r in [('C_index_only',f['index']['receipt']),('E_native_autobot',f['E']['receipt'])]}
controller=load(F/'CONTROLLER_EXIT.json')
durations['controller']={'start_ns':controller['started_ns'],'finish_ns':controller['finished_ns'],'duration_ns':controller['finished_ns']-controller['started_ns'],'seconds':(controller['finished_ns']-controller['started_ns'])/1e9,'exit_code':controller['exit_code']}
report={
 'status':f['status'],'production_authorized':False,'scope':f['scope'],
 'server_root':readback['root'],'package_manifest_sha256':sha(P/'package/FILES.json'),'launch_manifest_sha256':sha(P/'LAUNCH_FILES.json'),'deploy_source_sha256':sha(P/'deploy_once.py'),
 'readiness_before':bind(H/'READINESS.before.json'),'readiness_after':bind(H/'READINESS.after.json'),
 'deployment':{'ssh_exit_code':load(H/'DEPLOY_RESULT.json')['exit_code'],'file_count':len(deployment['files']),'exact_expected_hash_map':deployment['files']==deployment_expected,'raw':bind(F/'DEPLOYMENT.json')},
 'budget_checks':budgets,'predeploy':{'reached_deployment_boundary':True,'detailed_return_value_persisted':False,'basis':'Frozen deploy_once BODY calls deploy_boundary(preflight,write_deployment,payload); successful deployment receipt establishes boundary reached. Numeric predeploy return was not persisted by approved code.'},
 'index':{'status':i['status'],'source_recordings':len(i['referenced_recordings']),'source_scenes':c['cheap_identity_check']['published_count'],'new_recording_reservations':i['new_recording_reservations'],'sizing':i['index_sizing'],'commit':i['index_commit'],'five_file_readback':readback['index_files'],'product_sha_comparisons':index_verified,'validated_record':bind(F/'reports/VALIDATED_INDEX.json')},
 'C_to_E_bindings':edge,'E_runtime_sha256':sha(F/'reports/E_runtime.json'),
 'gate':{k:c[k] for k in ('status','targets_expected','targets_actual','missing_count','unexpected_count','duplicate_identity_count','unmapped_count','expected_ego_training_targets','expected_ego_training_targets_present','scene_sdc_mappings_expected','scene_sdc_mappings_passed','scene_sdc_status','cheap_identity_check','checker_execution')},
 'E':{'status':e['status'],'writer_sha256':e['writer_sha256'],'actual_bytes':e['actual_bytes'],'h5':e['h5'],'commit':e['commit'],'checker_returncode':e['checker_returncode'],'gpu':e['gpu'],'threads':e['threads'],'workers':e['workers'],'cohort_binding':e['cohort_binding'],'limits':e['limits']},
 'timings':durations,'processes':readback['processes'],'scheduler':f['scheduler'],
 'production_before':before,'production_after':after,'production_business_digest_equal':before['business_sha256']==after['business_sha256'],'production_counts_equal':before['counts']==after['counts'],'production_two_HELD_rows_exact_equal':before['unsettled']==after['unsettled'],
 'test_reservations':tokens,'test_unsettled_count':sum(x['state'] in ('ACTIVE','HELD') for x in tokens),'test_allocated_at_controller_finalize':f['test_allocated_bytes'],'test_allocated_after_exit':load(H/'final_tail/READBACK.json')['post_exit_allocated_bytes'],'test_cap_bytes':4294967296,
 'logs':{'C_stderr':bind(F/'reports/C_index_only.stderr'),'E_stderr':bind(F/'reports/E_native_autobot.stderr'),'checker_stderr':bind(H/'final_tail/checker.stderr')},
 'raw_results':{'FINAL':bind(F/'reports/FINAL.json'),'C_receipt':bind(F/'reports/C_index_only.receipt.json'),'E_receipt':bind(F/'reports/E_native_autobot.receipt.json'),'checker':bind(F/'autobot_sample/checker.stdout.json'),'controller_exit':bind(F/'CONTROLLER_EXIT.json'),'test_ledger':bind(F/'reports/test_ledger_final.json')},
 'evidence_limits':['Detailed predeploy budget return and known_deployment sizing were not persisted by the approved script; before_index and before_E full numeric reports are preserved.','Supervisor own OS exit code was not captured by an external parent; its absence is observed after controller OS exit 0.','Checker PID and exit 0 are recorded, but its start_ticks and separate elapsed time are not present in these receipts.','H5 SHA is from the original writer receipt; no redundant full-H5 hash or H5 download was performed.','Success covers this ISOLATION new-index to native AutoBot frozen-sample chain only. PRODUCTION recovery CLI, original HELD closure, batch7-20, Wayformer/full-H5/training were not executed.']}
save(H/'RESULTS.json',report)
handoff={'status':report['status'],'scope':report['scope'],'production_authorized':False,'results':bind(H/'RESULTS.json'),'raw_FINAL':report['raw_results']['FINAL'],'gate':report['gate'],'timings':durations,'test_unsettled_count':report['test_unsettled_count'],'test_allocated_after_exit':report['test_allocated_after_exit'],'production_business_digest_equal':report['production_business_digest_equal'],'production_two_HELD_rows_exact_equal':report['production_two_HELD_rows_exact_equal'],'evidence_limits':report['evidence_limits']}
save(H/'HANDOFF.json',handoff)
manifest={p.relative_to(H).as_posix():sha(p) for p in sorted(H.rglob('*')) if p.is_file() and p.name!='SHA256_MANIFEST.json'}
save(H/'SHA256_MANIFEST.json',manifest)
print(json.dumps({'status':report['status'],'files':len(manifest),'RESULTS_sha256':sha(H/'RESULTS.json'),'HANDOFF_sha256':sha(H/'HANDOFF.json'),'manifest_sha256':sha(H/'SHA256_MANIFEST.json'),'deployment_hash_map_equal':report['deployment']['exact_expected_hash_map'],'index_hashes_match':all(index_verified.values()),'C_to_E_bindings_equal':all(x['exact_equal'] for x in edge.values()),'production_rows_equal':report['production_two_HELD_rows_exact_equal']},ensure_ascii=False))
