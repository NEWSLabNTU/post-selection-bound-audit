"""One real D CLI lifecycle run: locked complete151 + original companion1.

No production mutations, H5, retries or resume. C source is frozen/unmodified.
"""
import copy,csv,gzip,hashlib,json,os,sqlite3,subprocess,sys,time,traceback
from pathlib import Path
import base_isolated as m
P=m.P;ROOT=P/'isolation/d46_final_a1';PKG=Path(__file__).resolve().parent
PY=m.PY;BID='isolated-full151-plus1';RUNTIME=67108864
m.ROOT=ROOT;m.PKG=PKG
os.environ.update(m.ENV)
os.environ.update(NUPLAN_DATA_STORE='local',NUPLAN_CACHE_FROM_S3='false')
sys.path[:0]=[str(PKG/'D'),str(PKG/'code')]
from bound_io import read_bound,load_bound,configure_accounting
from production_cli import csv_rows,key
from reservation_semantics_v1 import reservation_for_logical_limit
from runtime_contract import tree_snapshot
from ledger_client import LedgerClient

def start_service():
 d=ROOT/'regular';d.mkdir();(d/'work').mkdir()
 cfg={'schema':'cross-stage-budget-config-v1','project_root':str(d),
  'reserve_free_bytes':4000000000000,'allocation_quantum_bytes':4096,'per_artifact_allocation_margin_bytes':65536,
  'budgets':{s:{'cap_bytes':n,'fixed_overhead_bytes':4294967296} for s,n in [('scenes',900000000000),('autobot_h5',1100000000000),('wayformer_h5',2250000000000)]},'legacy_committed':[],
  'ledger_path':str(d/'test.sqlite3'),'endpoint':{'kind':'unix','path':str(d/'s')}}
 cp=d/'config.json';m.save(cp,cfg)
 argv=[str(PY),'-B',str(PKG/'code/production_entry.py'),'--config',str(cp),'serve']
 out=(d/'scheduler.stdout').open('xb');err=(d/'scheduler.stderr').open('xb')
 proc=subprocess.Popen(argv,stdin=subprocess.DEVNULL,stdout=out,stderr=err,cwd=d/'work',start_new_session=True)
 ident={'pid':proc.pid,'start_ticks':m.ticks(proc.pid),'argv':argv}
 m.save(d/'scheduler.launch.json',ident)
 for _ in range(100):
  if Path(cfg['endpoint']['path']).exists():break
  if proc.poll() is not None:raise RuntimeError('test service exited')
  time.sleep(.1)
 else:raise RuntimeError('test service not ready')
 client=LedgerClient(cfg['endpoint']);client.status()
 return d,cp,cfg,client,ident,proc,out,err

def make_plan(d,cp,cfg,ident,oldplan):
 locations=oldplan.get('relocations',{})
 source=load_bound(oldplan['formal_plan']);a_path=read_bound(source['a_list'],locations)
 all_a=csv_rows(a_path);am={key(r):r for r in all_a}
 lock=m.load(PKG/'inputs/ISOLATED_INPUT_LOCK.json')
 assert m.sha(PKG/'inputs/ISOLATED_INPUT_LOCK.json')=='8c777f829e8f9a46ae728459f6a01faa3d9f8ad906a0f36968ae97620ecb33b9'
 full=m.load(PKG/'inputs/FULL_RECORDING_EXPECTED_SCENES.json')
 companion=m.load(PKG/'inputs/TINY_COMPANION_BOUND_ROW.json')['rows']
 ids=[key(x) for x in full['scenes']]+[key(x) for x in companion]
 assert len(ids)==152 and len(set(ids))==152 and len(companion)==1
 original_list=m.OLD/'recording-000023.json'
 assert m.sha(original_list)==lock['full_recording_source']['list_sha256']
 bound=m.load(original_list)['rows']+companion
 assert [key(x) for x in bound]==ids
 selected=[{**am[k],'batch_id':BID} for k in ids]
 fixed=d/'fixed_dispatch.csv.gz'
 with gzip.open(fixed,'xt',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(selected[0]));w.writeheader();w.writerows(selected)
 ip=d/'identities.json';m.save(ip,ids)
 # Synthetic read-binding only; this no-H5 lifecycle test never invokes a gate.
 sample_rows=[selected[0],selected[-1]]
 sample={'batch_id':BID,'anchors':sample_rows,'scope':'ISOLATED_LIFECYCLE_FIXTURE_NOT_PRODUCTION_SAMPLE'}
 sp=d/'sample.json';m.save(sp,sample)
 triple=sorted([r['recording_id'],int(r['actual_anchor_timestamp_us']),tid] for r in sample_rows for tid in json.loads(r['eligible_vehicle_track_ids_json']))
 read_configs={name:m.bind(read_bound(value,locations)) for name,value in source['read_configs'].items()}
 models={}
 for model,config in read_configs.items():
  mp=d/('expected_'+model+'.json');m.save(mp,{'batch_id':BID,'model':model,'a_sha256':source['a_list']['sha256'],
   'sample_sha256':m.sha(sp),'read_config_sha256':config['sha256'],'expected_training_triplets':triple,
   'expected_target_count':len(triple),'expected_ego_training_targets':sum(t[2]=='ego' for t in triple),'expected_scene_sdc_mappings':len(sample_rows)})
  models[model]=m.bind(mp)
 formal=copy.deepcopy(source);formal.update(a_list=m.bind(a_path),fixed_dispatch=m.bind(fixed),read_configs=read_configs,
  batches=[{'batch_id':BID,'identities':m.bind(ip),'sample':m.bind(sp),'a_targets':m.bind(a_path),'models':models}])
 fp=d/'TEST_SOURCE_VIEW.json';m.save(fp,formal)
 rp=d/'runtime_bound.json';m.save(rp,{'rows':bound})
 plan=copy.deepcopy(oldplan)
 plan.update(mode='ISOLATION_E2E',run_id='d46-c1103-full151-plus1',cohort_kind='LOCKED_COMPLETE_RECORDING_V039',
  registered_complete_recording_lock=m.bind(PKG/'inputs/ISOLATED_INPUT_LOCK.json'),
  locked_expected_scenes=m.bind(PKG/'inputs/FULL_RECORDING_EXPECTED_SCENES.json'),locked_companion=m.bind(PKG/'inputs/TINY_COMPANION_BOUND_ROW.json'),
  formal_plan=m.bind(fp),batch_ids=[BID],already_completed_batch_ids=[],completed_batch_evidence=[],
  runtime_cbound={BID:m.bind(rp)},relocations={},isolation_stop_after_index=True,
  scheduler_config=m.bind(cp),endpoint=cfg['endpoint'],isolation_root=str(ROOT),output_namespace=str(d/'run'),
  forbidden_production_paths=[oldplan['output_namespace'],m.load(oldplan['scheduler_config']['path'])['ledger_path']],
  controller=m.bind(PKG/'D/production_cli.py'),controller_support_files=[m.bind(p) for p in sorted((PKG/'D').glob('*.py')) if p.name!='production_cli.py'])
 plan.pop('held_exception',None)
 plan['authorization']={k:False for k in plan['authorization']}
 plan['scheduler_identity']={**ident,'code_files':[m.bind(p) for p in sorted((PKG/'code').glob('*.py'))]}
 plan['components']['dispatcher'].update(entry=m.bind(PKG/'D/c_dispatch_adapter.py'),python=str(PY),timeout_seconds=1800)
 plan['components']['dispatcher']['support_files']=[]
 plan['native_C'].update(code_root=str(PKG/'code'),code_sha256={p.name:m.sha(p) for p in (PKG/'code').glob('*.py')})
 plan['shared_reservation_function']=m.bind(PKG/'code/reservation_semantics_v1.py')
 plan['sync_font_discovery']=m.bind(PKG/'font_discovery_policy.json')
 plan['readonly_maps']=m.bind(ROOT/'reports/maps.current.json')
 plan['stage_budgets']=cfg['budgets']
 plan['budget_policy']={'future_index_policy':'MAXIMUM_RESERVED_PER_REMAINING_INDEX','recording_policy':'SUM_EQUAL_INITIAL_MAX_RESERVATIONS','runtime_policy':'SUM_OWNED_RUNTIME_MAX_RESERVATIONS','next_policy':'PUBLISH_PLUS_RUNTIME_SIMULTANEOUS'}
 lims={};order=lock['order']
 for i,rid in enumerate(order):
  if i==0:old=oldplan['batch_limits']['train-s02-batch-0006']['recording_limits'][rid]['logical_limit_bytes']
  else:old=160*1024**2
  logical=((5*old+16383)//16384)*4096
  lims[rid]={'logical_limit_bytes':logical,'reservation_bytes':reservation_for_logical_limit(logical_limit_bytes=logical).reservation_bytes,
   'runtime':{'logical_limit_bytes':RUNTIME,'reservation_bytes':reservation_for_logical_limit(logical_limit_bytes=RUNTIME).reservation_bytes}}
 e=plan['native_E'];sys.path.insert(0,str(Path(e['entry']['path']).parent))
 from bound_io import load_module
 mod=load_module(e['entry'],'d46_E_limits_only');sz=mod.limits_for(len(triple),load_bound(e['template'])['limits'])
 plan['batch_limits']={BID:{'recording_order':order,'recording_limits':lims,
  'max_recording_reservation_bytes':max(v['reservation_bytes']+v['runtime']['reservation_bytes'] for v in lims.values()),
  'index_maximum_reservation_bytes':134217728,'autobot_logical_bytes':sz['logical_limit_bytes'],'autobot_reservation_bytes':sz['reservation_bytes']}}
 pp=d/'plan.json';m.save(pp,plan)
 approval={'approved':True,'mode':'ISOLATION_E2E','plan_sha256':m.sha(pp),'batch_ids':[BID],
  'endpoint':cfg['endpoint'],'scheduler_config_sha256':m.sha(cp),'output_namespace':plan['output_namespace'],
  'cpu_processes':1,'internal_threads':1,'load_data_workers':1,'isolated_owned_runtime_residual_close':True,
  **{k:False for k in ('wayformer','full_h5','training','retry','scheduler_restart','close_held')}}
 ap=d/'ISOLATED_APPROVAL.json';m.save(ap,approval)
 return pp,ap

def verify_completed(d,client):
 final=m.load(d/'run/FINAL.json');assert final['scenes']==152 and final['recordings']==2
 native=m.load(d/'run'/BID/'dispatch.result.json')['native_receipt']
 comparisons=[]
 for rec in native['recordings']:
  current=tree_snapshot(Path(rec['output_root']));assert current==rec['publish_commit_snapshot'],'post-exit publication mismatch'
  comparisons.append({'recording_id':rec['recording_id'],'postexit_equal_commit':True,'snapshot':current,'timing':rec['timing'],'worker':rec['worker'],'runtime_hold':rec['runtime_hold'],'runtime_close':rec['runtime_close'],'publish_commit':rec['commit'],'wait_evidence':rec['wait_evidence'],'exit_fence':rec['exit_fence']})
  helpers=rec['process_boundary']['child_calls']
  assert len(helpers)==2 and all(h['status']=='SYNCHRONOUS_WAIT_RETURNED' and h['returncode']==0 and h['wait_return_unix_ns']<rec['timing']['exit_observed_unix_ns'] for h in helpers)
  assert all(h['identity']['session_id']==rec['worker']['session_id'] and h['identity']['process_group_id']==rec['worker']['process_group_id'] and h['identity']['parent_pid']==rec['worker']['pid'] for h in helpers)
  comparisons[-1]['observed_synchronous_font_helpers']=helpers
  maps=rec['readonly_maps']
  assert maps['status']=='READONLY_MAP_BINDING_VERIFIED' and maps['store']=='local' and maps['cache_from_s3'] is False
  assert maps['source_write_permission_added'] is False and maps['policy_binding']==m.bind(ROOT/'reports/maps.current.json')
  assert maps['ensure_calls'] and all(c['action']=='ASSERT_EXISTING_DIRECTORY_NO_SYSCALL' and c['actual_store_class']=='nuplan.database.common.blob_store.local_store.LocalStore' for c in maps['ensure_calls'])
  comparisons[-1]['readonly_maps']=maps
 expected=m.load(PKG/'inputs/FULL_RECORDING_EXPECTED_SCENES.json')['scenes'];newroot=Path(native['recordings'][0]['output_root'])/'scenarios'
 hashes=[{'identity':[x['recording_id'],x['actual_anchor_timestamp_us']],'expected':x['expected_sha256'],'actual':m.sha(newroot/Path(x['path']).name)} for x in expected]
 differences=[r for r in hashes if r['actual']!=r['expected']]
 m.save(ROOT/'reports/FULL_RECORDING_SHA_COMPARISON.json',{'compared':len(hashes),'mismatch_count':len(differences),'rows':hashes})
 if differences:raise RuntimeError('SCENE_SHA_DIFFERENCE_REQUIRES_FIELD_DIAGNOSIS_NO_AUTO_EQUIVALENCE')
 status=client.status();assert all(x['state'] in ('COMMITTED','CLOSED_RESIDUAL') for x in status['reservations'])
 conn=m.rodb(d/'test.sqlite3');events=[dict(r) for r in conn.execute('SELECT * FROM events ORDER BY seq')];conn.close()
 m.save(ROOT/'reports/REGULAR_EVENTS.json',events)
 first,second=native['recordings'];assert first['timing']['runtime_closed_unix_ns']<first['timing']['publish_committed_unix_ns']<second['timing']['spawn_unix_ns']
 m.save(ROOT/'reports/PUBLISHED_POSTEXIT.json',comparisons)
 return {'status':'PASS','recordings':2,'scenes':152,'full_recording_scene_hash_matches':151,'published_postexit_zero_diff':2,'all_test_tokens_terminal':True,'runtime_closed_then_publish_commit_then_next_spawn':True,'native_receipt':native,'status_final':status,'no_H5':True}

def main():
 assert Path(sys.executable).resolve()==PY.resolve()
 gpu=m.cmd(['nvidia-smi']);assert gpu['exit_code']==0;m.save(ROOT/'reports/lifecycle_nvidia.json',gpu)
 for n in ('tmp','cache','mpl'):(ROOT/'work'/n).mkdir()
 os.environ.update(TMPDIR=str(ROOT/'work/tmp'),TEMP=str(ROOT/'work/tmp'),TMP=str(ROOT/'work/tmp'),MPLCONFIGDIR=str(ROOT/'work/mpl'),XDG_CACHE_HOME=str(ROOT/'work/cache'))
 files=m.load(PKG/'RUN_FILES.json');assert all(m.sha(PKG/n)==h for n,h in files.items())
 assert m.sha(m.OLDPLAN)==m.OLDSHA;oldplan=m.load(m.OLDPLAN);oldcfg=m.load(oldplan['scheduler_config']['path'])
 before=m.prod_snapshot(oldcfg);m.save(ROOT/'reports/lifecycle_production_before.json',before)
 assert {r['token'] for r in before['unsettled']}=={'973eb53b534e4845af2ae608751484f2','0c32815340eb493787ceeb2b2bb9c852'}
 retained={}
 expected={'d41_life_a1':{'3202cde0e79d45079003f98f1c52b93a','6854a8549d80412b9006baa9342bd7bb'},'d43_full_a1':{'74032d8a92cb420cb8a9661e4fb35e91','01eec45926cd4385b00e34e9aea56311'}}
 for prior,tokens in expected.items():
  rows=m.records(P/'isolation'/prior/'regular/test.sqlite3')
  assert {r['token'] for r in rows['unsettled']}==tokens
  retained[prior]=rows
 held_budget=sum(max(0,r['reserved_bytes']-r['actual_written_bytes']) for rows in retained.values() for r in rows['unsettled'])
 # Prior physical allocation is already deducted from live free space. Keep
 # its unspent isolated reservation conservatively withheld in this preflight.
 assert before['free_bytes']-held_budget-2*4294967296>=4000000000000
 m.save(ROOT/'reports/RETAINED_PRIOR_ISOLATION.json',{'records':retained,'reserved_unwritten_retained_bytes':held_budget,'prior_physical_bytes_already_in_df':True,'closed_or_reused':False})
 service=None;result=None;may_have_live_writer=False
 try:
  service=start_service();d,cp,cfg,client,ident,proc,out,err=service
  pp,ap=make_plan(d,cp,cfg,ident,oldplan)
  argv=[str(PY),'-B',str(PKG/'D/production_cli.py'),'run','--plan',str(pp),'--plan-sha256',m.sha(pp),'--approval',str(ap),'--approval-sha256',m.sha(ap)]
  may_have_live_writer=True
  code,stdout,stderr=m.execute(argv,'lifecycle_actual_D_CLI',1800)
  may_have_live_writer=False
  if code:raise RuntimeError('ACTUAL_D_CLI_FAILED: '+stderr.decode(errors='replace')[-10000:])
  result=verify_completed(d,client)
 except Exception as exc:
  result={'status':'BLOCKED','error':str(exc),'traceback':traceback.format_exc(),'retry':False}
 finally:
  if service:
   d,cp,cfg,client,ident,proc,out,err=service
   m.save(d/'final_status.json',client.status())
   # Only the test-owned scheduler; never a writer or production process.
   if proc.poll() is None and not may_have_live_writer:
    assert m.ticks(proc.pid)==ident['start_ticks'];proc.terminate();proc.wait(timeout=15)
   m.save(d/'scheduler.exit.json',{'pid':proc.pid,'exit_code':proc.returncode,'owned_isolated_service_only':True,'preserved_because_writer_outcome_unknown':may_have_live_writer})
   out.close();err.close()
 after=m.prod_snapshot(oldcfg);m.save(ROOT/'reports/lifecycle_production_after.json',after)
 result['production_records_unchanged']=before['sha256']==after['sha256'];assert result['production_records_unchanged']
 result['production_authorized']=False;m.save(ROOT/'reports/LIFECYCLE_RESULT.json',result)
 print(json.dumps({'status':result['status'],'error':result.get('error'),'production_records_unchanged':True}),flush=True)
 return 0 if result['status']=='PASS' else 1
if __name__=='__main__':raise SystemExit(main())
