raise RuntimeError('WITHDRAWN: user requires frozen prep supplement and native sampler semantics; this draft was never executed.')
import os,sys,json,pickle,hashlib,sqlite3,collections,time
from pathlib import Path
os.environ.update(CUDA_VISIBLE_DEVICES='',CUBLAS_WORKSPACE_CONFIG=':4096:8',WANDB_MODE='disabled',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1')
sys.dont_write_bytecode=True
N=Path('/root/autodl-tmp/autobot_data_check_v1');P=Path('/root/autodl-tmp/autobot_prepare_v1')
sys.path.insert(0,str(N/'impl'));import train_wrapper as tw
import unitraj.datasets.base_dataset as bd
def fail(*a,**kw):raise RuntimeError('RAW_DB_AND_SCENARIONET_DENIED_IN_CACHE_ONLY_CHECK')
bd.read_scenario=fail;bd.read_dataset_summary=fail;sqlite3.connect=fail
split=list(__import__('csv').DictReader((P/'source/frozen_lists/mini_split.csv').open())) if (P/'source/frozen_lists/mini_split.csv').exists() else list(__import__('csv').DictReader((N/'source/mini_split.csv').open()))
U=lambda d:'mini_'+d.replace('|','_').replace('.','')
spec=dict(production_root=str(P),train_units=[U(r['vehicle_day']) for r in split if r['role']=='train'],val_units=[U(r['vehicle_day']) for r in split if r['role']=='validation'],expected_train_samples=8819,expected_val_samples=218)
if sys.argv[1]=='generate':(N/'item7/formal_data_spec.json').write_text(json.dumps(spec,indent=1))
tag=sys.argv[2];tw.set_numeric_state();cfg,diff=tw.build_cfg(spec,'autobot',None);model=tw.AutoBotEgo(cfg)
assert not tw.torch.cuda.is_initialized()
train=tw.AutoBotDataset(cfg,is_validation=False);val=tw.AutoBotDataset(cfg,is_validation=True)
def keys(ds,role):
 rr=[]
 for i in range(len(ds)):
  x=ds[i];rr.append(dict(role=role,scenario_id=str(x['scenario_id']),target=str(x['center_objects_id']),group=ds.data_loaded_keys[i]))
 return rr
tr=keys(train,'train');va=keys(val,'validation');assert len(tr)==8819 and len(va)==218
expected=json.loads((N/'item7/cache_keys.json').read_text())
for rr,role in [(tr,'train'),(va,'validation')]:
 assert {(x['scenario_id'],x['target']) for x in rr}=={(x['scenario_id'],x['target']) for x in expected if x['role']==role}
 assert len({(x['scenario_id'],x['target']) for x in rr})==len(rr)
data_config={k:__import__('omegaconf').OmegaConf.to_container(v) if __import__('omegaconf').OmegaConf.is_config(v) else v for k,v in cfg.items() if k in ['past_len','future_len','max_num_agents','max_num_roads','max_points_per_lane','num_points_each_polyline','point_sampled_interval','vector_break_dist_thresh','center_offset_of_map','only_train_on_ego','remove_outliers','map_range','line_type','trajectory_sample_interval']}
source_cfg=__import__('omegaconf').OmegaConf.load(N/'source/cache_config.yaml')
equal={k:source_cfg.get(k)==cfg.get(k) for k in data_config};assert all(equal.values())
res=dict(tag=tag,train=tr,validation=va,config=data_config,config_equal=equal,config_diff=diff,train_sha256=hashlib.sha256(json.dumps(tr,sort_keys=True).encode()).hexdigest(),validation_sha256=hashlib.sha256(json.dumps(va,sort_keys=True).encode()).hexdigest(),cache_only=True,cuda_initialized=tw.torch.cuda.is_initialized(),note='actual dataset order for frozen wrapper; does not settle unresolved Trainer/sampler semantics')
(N/'item7'/f'index_{tag}.json').write_text(json.dumps(res,indent=1,default=str));train.close_files();val.close_files()
# Missing index probe uses a separate new, intentionally absent directory; no deletion of production files.
from omegaconf import OmegaConf
mc=OmegaConf.create(OmegaConf.to_container(cfg));mc.train_data_path=[str(N/'item9/absent_input')];mc.max_data_num=[None];mc.starting_frame=[0];mc.cache_path=str(N/'item9/absent_cache')
missing=False
try:d=tw.AutoBotDataset(mc,is_validation=False)
except (FileNotFoundError,AssertionError,RuntimeError):missing=True
res2=dict(tag=tag,missing_index_raises=missing,samples=[len(tr),len(va)],cuda_initialized=tw.torch.cuda.is_initialized())
(N/'item9'/f'read_{tag}.json').write_text(json.dumps(res2,indent=1));assert missing
print('ORDER_PASS',tag,len(tr),len(va),res['train_sha256'],res['validation_sha256'])
if sys.argv[1]=='forward':
 # Explicit protocol exception: one random-initialized CPU forward/loss; never save numerical results.
 train=tw.AutoBotDataset(cfg,is_validation=False);val=tw.AutoBotDataset(cfg,is_validation=True)
 from torch.utils.data import DataLoader
 batch=next(iter(DataLoader(train,batch_size=128,num_workers=0,collate_fn=train.collate_fn)));vb=val.collate_fn([val[0]])
 shapes={s:{k:dict(shape=list(v.shape),dtype=str(v.dtype)) for k,v in b['input_dict'].items() if tw.torch.is_tensor(v)} for s,b in [('train',batch),('validation',vb)]}
 model.train()
 with tw.torch.no_grad():out,loss=model(batch)
 ok=tw.all_finite(out) and bool(tw.torch.isfinite(loss));assert ok
 (N/'item9/cpu_forward.json').write_text(json.dumps(dict(success=ok,forward_batches=1,backward=False,updated=False,device='cpu',cuda_initialized=tw.torch.cuda.is_initialized(),shapes=shapes),indent=1))
 train.close_files();val.close_files();print('CPU_FORWARD_PASS')
