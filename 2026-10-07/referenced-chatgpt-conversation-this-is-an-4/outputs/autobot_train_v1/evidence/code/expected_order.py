import os,sys,socket,json,hashlib,time
from pathlib import Path
assert socket.gethostname()=='autodl-container-cf62499659-e84c6e05'
N=Path('/root/autodl-tmp/autobot_train_v1');D=Path('/root/autodl-tmp/autobot_data_check_v1');P=Path('/root/autodl-tmp/autobot_prep_v1')
assert json.loads((N/'A1/result.json').read_text())['passed']
name,kind,lr=sys.argv[1:];lr=None if lr=='none' else float(lr)
(N/'logs/pids.jsonl').open('a').write(json.dumps(dict(name=name,pid=os.getpid(),time=time.time()))+'\n')
sys.path.insert(0,str(P/'impl_v2'));import train_wrapper as tw
import unitraj.datasets.base_dataset as bd
import sqlite3,h5py
def deny(*a,**k):raise RuntimeError('raw data or cache rebuild forbidden')
bd.read_dataset_summary=deny;bd.read_scenario=deny;sqlite3.connect=deny
tw.torch.set_num_threads(1);tw.set_numeric_state();spec=json.loads((N/'formal_spec.json').read_text());cfg,diff=tw.build_cfg(spec,kind,lr)
model=tw.AutoBotEgo(cfg) if kind=='autobot' else tw.sm.GateSimple(with_agents=kind=='gate')
train=tw.AutoBotDataset(cfg,is_validation=False);val=tw.AutoBotDataset(cfg,is_validation=True)
assert len(train)==8819 and len(val)==218
def keys(ds):
 out=[]
 for group in ds.data_loaded_keys:
  with h5py.File(ds.data_loaded[group]['h5_path'],'r') as f:
   g=f[group];out.append(dict(group=group,scenario_id=g['scenario_id'][()].decode(),target=g['center_objects_id'][()].decode()))
 return out
tr=keys(train);va=keys(val);ids=[r['scenario_id'] for r in tr];assert len(set(ids))==8819
loader=tw.make_loader(train,list(range(len(train))),128,cfg.load_num_workers);epochs=[]
for e in range(100):
 idx=tw.epoch_order(loader,e);seen=[ids[j] for j in idx]
 epochs.append(dict(epoch=e,indices=idx,sample_ids=seen,indices_sha256=tw.ints_sha(idx),sample_ids_sha256=hashlib.sha256(json.dumps(seen,sort_keys=True,separators=(',',':')).encode()).hexdigest(),wrapper_order_ids_sha256=hashlib.sha256('|'.join(seen).encode()).hexdigest()))
if kind=='autobot':
 for refname in ['index_48329_A2.json','index_48329_B.json']:
  ref=json.loads((D/'item7'/refname).read_text())
  assert tr==ref['dataset_train'] and va==ref['dataset_validation']
  for e in [0,1]:
   for k in ['indices','sample_ids','indices_sha256','sample_ids_sha256']:assert epochs[e][k]==ref['epochs'][e][k],k
else:
 ref=json.loads((N/'A4/expected_order_autobot.json').read_text());assert tr==ref['dataset_train'] and va==ref['dataset_validation'] and epochs==ref['epochs'],'model-dependent order differs; stop'
result=dict(run_name=name,model=kind,lr=lr,dataset_train=tr,dataset_validation=va,validation_evaluation_order=sorted(r['scenario_id'] for r in va),sampler=tw.sampler_desc(loader.sampler),epochs=epochs,model_constructed_before_datasets=True,no_forward=True,no_training=True,cuda_initialized=tw.torch.cuda.is_initialized(),spec_sha256=tw.file_sha(N/'formal_spec.json'),config_diff=diff)
assert not result['cuda_initialized']
out=N/'A4'/('expected_order_'+name+'.json');out.write_text(json.dumps(result,separators=(',',':')))
(N/'A4'/('expected_order_'+name+'.sha256')).write_text(tw.file_sha(out)+'\n')
train.close_files();val.close_files();print('EXPECTED_ORDER_PASS',name,'100 epochs',len(tr),len(va),tw.file_sha(out),flush=True)
