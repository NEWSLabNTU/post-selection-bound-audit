import os,sys,json,pickle,hashlib,sqlite3,time,csv,copy
from pathlib import Path
os.environ.update(CUDA_VISIBLE_DEVICES='',CUBLAS_WORKSPACE_CONFIG=':4096:8',WANDB_MODE='disabled',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1')
sys.dont_write_bytecode=True
N=Path('/root/autodl-tmp/autobot_data_check_v1');P=Path('/root/autodl-tmp/autobot_prepare_v1')
assert (N/'item7/FINAL_WINDOWS.json').exists() and (N/'item7/cache_keys.json').exists(), 'required frozen input metadata missing before importing wrapper'
sys.path.insert(0,str(N/'impl_v2'));import train_wrapper as tw
import unitraj.datasets.base_dataset as bd
from omegaconf import OmegaConf
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(8<<20),b''):h.update(b)
 return h.hexdigest()
mode,tag=sys.argv[1:3]
split=list(csv.DictReader((N/'source/mini_split.csv').open()));U=lambda d:'mini_'+d.replace('|','_').replace('.','')
spec=dict(production_root=str(P),train_units=[U(r['vehicle_day']) for r in split if r['role']=='train'],val_units=[U(r['vehicle_day']) for r in split if r['role']=='validation'],expected_train_samples=8819,expected_val_samples=218)
meta=json.loads((N/'item7/FINAL_WINDOWS.json').read_text())['windows'];spec['val_meta']={w['sn_id']:{k:w[k] for k in ['recording','vehicle_day','city']} for w in meta if w['role']=='validation'}
if mode=='generate':(N/'item7/formal_data_spec_v2.json').write_text(json.dumps(spec,indent=1))
denied_attempts=[]
def deny(*a,**kw):
 denied_attempts.append('raw DB or ScenarioNet access attempted')
 raise RuntimeError('raw DB and ScenarioNet access forbidden during cache-only verification')
sqlite3.connect=deny;bd.read_dataset_summary=deny;bd.read_scenario=deny
assert not (P/'raw').exists() if mode in ['verify','forward'] else True
assert not (P/'sn').exists() if mode in ['verify','forward'] else True
def cache_state():
 return [dict(path=str(p),bytes=p.stat().st_size,mtime_ns=p.stat().st_mtime_ns,sha256=sha(p)) for p in sorted((P/'cache').rglob('*')) if p.is_file()]
before=cache_state();tw.set_numeric_state();tw.torch.set_num_threads(1);cfg,diff=tw.build_cfg(spec,'autobot',None)
cfg_keys=['past_len','future_len','max_num_agents','max_num_roads','max_points_per_lane','num_points_each_polyline','point_sampled_interval','vector_break_dist_thresh','center_offset_of_map','only_train_on_ego','remove_outliers','map_range','line_type','trajectory_sample_interval','store_data_in_memory']
cache_cfg=OmegaConf.load(N/'source/cache_config.yaml');equal={k:cfg.get(k)==cache_cfg.get(k) for k in cfg_keys};assert all(equal.values())
model=tw.AutoBotEgo(cfg);assert not tw.torch.cuda.is_initialized()
train=tw.AutoBotDataset(cfg,is_validation=False);val=tw.AutoBotDataset(cfg,is_validation=True);assert len(train)==8819 and len(val)==218
expected=json.loads((N/'item7/cache_keys.json').read_text());by_group={x['group']:x for x in expected}
def keys(ds,role):
 out=[]
 for group in ds.data_loaded_keys:
  entry=ds.data_loaded[group]
  with __import__('h5py').File(entry['h5_path'],'r') as f:
   g=f[group];sid=g['scenario_id'][()].decode();target=g['center_objects_id'][()].decode()
  assert sid==by_group[group]['scenario_id'] and target==by_group[group]['target'] and role==by_group[group]['role']
  out.append(dict(scenario_id=sid,target=target,group=group))
 return out
tr=keys(train,'train');va=keys(val,'validation');assert len(set(x['scenario_id'] for x in tr))==8819 and len(set(x['scenario_id'] for x in va))==218
assert {(x['scenario_id'],x['target']) for x in tr}=={(x['scenario_id'],x['target']) for x in expected if x['role']=='train'}
assert {(x['scenario_id'],x['target']) for x in va}=={(x['scenario_id'],x['target']) for x in expected if x['role']=='validation'}
bs=int(cfg['train_batch_size']);assert bs==128;loader=tw.make_loader(train,list(range(len(train))),bs,cfg.load_num_workers)
hash_json=lambda x:hashlib.sha256(json.dumps(x,sort_keys=True,separators=(',',':')).encode()).hexdigest()
epochs=[]
if mode in ['generate','verify']:
 for epoch in [0,1]:
  positions=tw.epoch_order(loader,epoch);seen=[]
  for batch in loader:seen.extend(str(x) for x in batch['input_dict']['scenario_id'])
  want=[tr[j]['scenario_id'] for j in positions];assert seen==want
  epochs.append(dict(epoch=epoch,sampler=tw.sampler_desc(loader.sampler),indices=positions,sample_ids=seen,indices_sha256=tw.ints_sha(positions),sample_ids_sha256=hash_json(seen)))
  print('EPOCH_READ',tag,epoch,len(seen),flush=True)
 result=dict(tag=tag,dataset_train=tr,dataset_validation=va,validation_evaluation_order=sorted(x['scenario_id'] for x in va),dataset_train_sha256=hash_json(tr),dataset_validation_sha256=hash_json(va),epochs=epochs,data_config_equal=equal,cache_only=True,wrapper_sha256=sha(N/'impl_v2/train_wrapper.py'),cuda_initialized=False)
 if mode=='verify':
  ref_tag=sys.argv[3] if len(sys.argv)>3 else '52950_v2'
  ref=json.loads((N/'item7'/f'index_{ref_tag}.json').read_text())
  for k in ['dataset_train','dataset_validation','validation_evaluation_order','dataset_train_sha256','dataset_validation_sha256','epochs','wrapper_sha256']:assert result[k]==ref[k],('cross-machine dataset/sampler read order differs',k)
 (N/'item7'/f'index_{tag}.json').write_text(json.dumps(result,indent=1))
if mode in ['verify','forward']:
 # Verify native errors on missing index and missing H5 without modifying any real cache.
 failures={}
 for name in ['index','h5']:
  root=N/'item9'/('probe_'+tag+'_'+name);root.mkdir();mc=OmegaConf.create(OmegaConf.to_container(cfg));mc.cache_path=str(root/'cache');mc.train_data_path=[str(root/'sn/train/fake')];mc.max_data_num=[None];mc.starting_frame=[0]
  if name=='h5':
   idx=root/'cache/fake/train/file_list.pkl';idx.parent.mkdir(parents=True);e=copy.deepcopy(next(iter(train.data_loaded.values())));e['h5_path']=str(root/'absent.h5');idx.write_bytes(pickle.dumps({'fake-0-0-0':e}))
  try:ds=tw.AutoBotDataset(mc,is_validation=False);ds[0];failures[name]=False
  except (FileNotFoundError,OSError,AssertionError,RuntimeError,ValueError):failures[name]=True
 assert all(failures.values())
 (N/'item9'/f'missing_{tag}.json').write_text(json.dumps(dict(missing_file_errors=failures),indent=1))
if mode=='forward':
 tw.epoch_order(loader,0);batch=next(iter(loader));vb=val.collate_fn([val[next(i for i,x in enumerate(va) if x['scenario_id']==min(z['scenario_id'] for z in va))]])
 shapes={s:{k:dict(shape=list(v.shape),dtype=str(v.dtype)) for k,v in b['input_dict'].items() if tw.torch.is_tensor(v)} for s,b in [('train',batch),('validation',vb)]}
 model.train()
 with tw.torch.no_grad():out,loss=model(batch)
 passed=tw.all_finite(out) and bool(tw.torch.isfinite(loss));assert passed
 (N/'item9/cpu_forward_v2.json').write_text(json.dumps(dict(success=passed,training_batch=128,validation_batch=1,shapes=shapes,forward_calls=1,backward=False,parameter_update=False,cuda_initialized=tw.torch.cuda.is_initialized(),data_config_equal=equal,wrapper_sha256=sha(N/'impl_v2/train_wrapper.py')),indent=1))
 print('CPU_FORWARD_FINITE_PASS',flush=True)
train.close_files();val.close_files();after=cache_state();assert after==before,'cache files changed while reading';assert not denied_attempts,'native loader attempted raw access / rebuild'
(N/'item9'/f'cache_readonly_{tag}.json').write_text(json.dumps(dict(files=len(before),all_size_mtime_sha_equal=True,cuda_initialized=tw.torch.cuda.is_initialized(),raw_access_or_rebuild_attempts=len(denied_attempts)),indent=1))
print('DATA_CHAIN_PASS',mode,tag,flush=True)
