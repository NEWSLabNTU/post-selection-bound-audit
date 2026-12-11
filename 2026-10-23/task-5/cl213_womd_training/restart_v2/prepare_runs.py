import pathlib,json,hashlib,copy,shutil,sys,os
BASE=pathlib.Path('/home/thsxw/womd_training/cl213/restart_v2')
SOURCE=pathlib.Path('/home/thsxw/unitraj_formal/code/task_CL129_formal_s20261008')
DATA=pathlib.Path('/mnt/evo/thsxw/womd_train')
REF=json.loads((BASE/'formal_reference.json').read_text());ORIG={k:x['value'] for k,x in REF['fields'].items()}
PAYLOAD=json.loads((BASE/'payload_reference.json').read_text())
SUMMARY=json.loads((BASE/'cl211_aggregate.json').read_text())
def sha(p):return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
def put(p,obj):
 with pathlib.Path(p).open('x') as f:json.dump(obj,f,sort_keys=True,indent=1)
def roots():
 out=[]
 for x in SUMMARY['shards']:
  assert x['status']=='DONE'
  shard=x['shard'];out.append(dict(root_id='training-'+shard,artifact_sha256=x['h5_sha256'],h5_dir=str(DATA/'cache_v2'/('training-'+shard)),train_data_path=str(DATA/'converted_v2'/('training-'+shard)/'cache_v2'),h_count=x['samples'],max_data_num=x['samples'],starting_frame=0))
 assert len(out)==100 and sum(r['h_count'] for r in out)==486484
 return out
def create(name,seed,gpu,short=False,evidence=None):
 d=BASE/name;d.mkdir(exist_ok=False)
 for n in ('frozen','configs','logs','job','control','runtime','runtime/tmp','runtime/mpl','runtime/cache','runtime/torch'):(d/n).mkdir()
 for f in (BASE/'code').glob('*.py'):shutil.copyfile(f,d/f.name)
 for n,h in ORIG['entry_code_sha256'].items():assert sha(d/n)==h
 manifest=DATA/'cl211_logs/full_sample_identity_manifest.jsonl';assert sha(manifest)=='9ca2b31fb50cef415458f31f64dadc41100e7bc60faa5fb2fe25585d7232415c'
 shutil.copyfile(manifest,d/'frozen/frozen_h_manifest.jsonl')
 shutil.copyfile(BASE/'REPORT_CL211.md',d/'frozen/REPORT_CL211.md')
 basis=dict(path=str(d/'frozen/REPORT_CL211.md'),sha256=sha(d/'frozen/REPORT_CL211.md'))
 rs=roots();fr=dict(schema='cl94-frozen-roots-v1',roots=[dict(root_id=r['root_id'],artifact_sha256=r['artifact_sha256'],h5_name='0.h5',file_list_sha256=x['file_list_sha256'],acceptance=dict(state='ACCEPTED',basis=basis)) for r,x in zip(rs,SUMMARY['shards'])])
 put(d/'frozen/frozen_roots.json',fr)
 vals=copy.deepcopy(ORIG)
 vals.update(seed=seed,data_order_seed=seed,first_seed_lineage_sha256=evidence,run_identity=name,exp_name=name,output_dir=str(d/'runtime'/name),write_domain=str(d/'runtime'),cache_path=str(DATA),train_roots=rs,h5_path_map=None,gpu_bus_id=('00000000:02:00.0' if gpu==0 else '00000000:04:00.0'),frozen_h_manifest=dict(path=str(d/'frozen/frozen_h_manifest.jsonl'),sha256=sha(manifest)),frozen_root_record=dict(path=str(d/'frozen/frozen_roots.json'),sha256=sha(d/'frozen/frozen_roots.json')),controlled_stop=dict(control_path=str(d/'control'/('stop_request.json'))))
 vals['required_process_env']=dict(ORIG['required_process_env'],CUDA_VISIBLE_DEVICES=str(gpu),PYTHONHASHSEED=str(seed))
 if short:
  vals['run_phase']='server_test'
  vals['test_application']=None
  for k in ['first_seed_lineage_sha256','preregistered_recovery_reasons','formal_stage_cap_bytes','formal_run_application','controlled_stop']:vals[k]='__PENDING_DECISION__'
  put(d/'frozen/indices64.json',list(range(64*128)))
  vals['segment']=dict(max_epochs=1,sample_indices_file=dict(path=str(d/'frozen/indices64.json'),sha256=sha(d/'frozen/indices64.json')),compare_checkpoint_epochs=[1])
  vals['coverage_declared']=dict(scope='first 64 optimization steps, batch 128, same full dataset and order; no official training output')
 else:
  app=json.loads((SOURCE/'frozen/formal_application.json').read_text())
  ar=app['runs'][0]
  for k in list(ar):
   if k in vals:ar[k]=copy.deepcopy(vals[k])
  put(d/'frozen/formal_application.json',app)
  vals['formal_run_application']=dict(path=str(d/'frozen/formal_application.json'),sha256=sha(d/'frozen/formal_application.json'))
 doc=copy.deepcopy(REF)
 for k,v in vals.items():doc['fields'][k]['value']=v
 changes=[dict(key=k,before=ORIG[k],after=v) for k,v in vals.items() if ORIG[k]!=v]
 allowed={'data_order_seed','seed','first_seed_lineage_sha256','run_identity','exp_name','output_dir','write_domain','cache_path','train_roots','h5_path_map','gpu_bus_id','required_process_env','frozen_h_manifest','frozen_root_record','controlled_stop','formal_run_application'}
 if short:allowed|={'run_phase','preregistered_recovery_reasons','formal_stage_cap_bytes','segment','coverage_declared','test_application'}
 assert all(x['key'] in allowed for x in changes)
 put(d/'config_diff.json',changes)
 put(d/'configs'/('prepared_'+name+'.json'),doc)
 return d,doc,vals
if __name__=='__main__':
 sys.path.insert(0,str(BASE/'code'))
 import entry_config
 for name in ('short_a','short_b'):
  d,doc,vals=create(name,20261006,int(sys.argv[1]),True)
  resolved=entry_config.resolve(doc,'segment');entry_config.check_flow(resolved,'segment','segment')
  print('PREPARED',name,sha(d/'configs'/('prepared_'+name+'.json')))
