import sys,json,shutil,time,random,copy,zipfile
from pathlib import Path
from common import *
sys.path.insert(0,str(P/'impl_v2'));import train_wrapper as tw
tw.torch.set_num_threads(1)
class Missing(Exception):pass
class Corrupt(Exception):pass
class Contradiction(Exception):pass
def require(ok,reason):
 if not ok:raise Contradiction(reason)
def equal(a,b):
 if tw.torch.is_tensor(a) or tw.torch.is_tensor(b):return tw.torch.is_tensor(a) and tw.torch.is_tensor(b) and a.dtype==b.dtype and a.shape==b.shape and a.cpu().numpy().tobytes()==b.cpu().numpy().tobytes()
 if isinstance(a,tw.np.ndarray) or isinstance(b,tw.np.ndarray):return isinstance(a,tw.np.ndarray) and isinstance(b,tw.np.ndarray) and a.dtype==b.dtype and a.shape==b.shape and a.tobytes()==b.tobytes()
 if isinstance(a,dict):return isinstance(b,dict) and set(a)==set(b) and all(equal(a[k],b[k]) for k in a)
 if isinstance(a,(list,tuple)):return type(a)==type(b) and len(a)==len(b) and all(equal(x,y) for x,y in zip(a,b))
 if isinstance(a,float):return isinstance(b,float) and struct.pack('>d',a)==struct.pack('>d',b)
 return type(a)==type(b) and a==b
def load(p):
 try:return tw.load_checkpoint(p)
 except Exception as e:raise Corrupt(str(p)+': 文件损坏，原因未定: '+type(e).__name__) from e
def check_npz(run,e,rec,windows):
 p=run/f'eval_epoch_{e:03d}.npz'
 if not p.exists():raise Missing('eval NPZ missing')
 try:
  with tw.np.load(p,allow_pickle=False) as z:a={k:z[k] for k in z.files}
 except Exception as ex:raise Missing('direct-written NPZ incomplete') from ex
 require(set(a)=={'ids','traj','prob','top1','minADE6'},'NPZ fields contradict schema')
 require(a['traj'].shape==(windows,6,30,2) and a['prob'].shape==(windows,6),'NPZ dimensions contradict metadata')
 require(all(tw.np.isfinite(a[k]).all() for k in ['traj','prob','top1','minADE6']),'NPZ nonfinite')
 require(hashlib.sha256(a['traj'].tobytes()+a['prob'].tobytes()).hexdigest()==rec['prediction_sha256'],'NPZ prediction hash contradicts history')
def validate(run,p,spec,expected=None):
 ck=load(p);meta=json.loads((run/'run_meta.json').read_text());k=ck['epoch'];bs=meta['steps_per_epoch']
 require(isinstance(k,int) and 0<k<=100,'checkpoint epoch invalid')
 if p.name.startswith('ckpt_epoch_'):require(int(p.stem.rsplit('_',1)[1])==k,'checkpoint filename epoch contradiction')
 require(ck['global_step']==k*bs and ck['model_kind']==meta['model'],'step/model contradiction')
 require(set(ck['rng'])=={'python','numpy','torch','cuda'},'RNG keys missing')
 try:
  random.Random(0).setstate(ck['rng']['python']);tw.np.random.RandomState(0).set_state(ck['rng']['numpy']);tw.torch.Generator().set_state(ck['rng']['torch'])
 except Exception as e:raise Contradiction('CPU RNG invalid') from e
 require(len(ck['rng']['cuda'])==1 and all(t.dtype==tw.torch.uint8 and t.device.type=='cpu' and t.ndim==1 and t.numel()>0 for t in ck['rng']['cuda']),'CUDA RNG incomplete')
 require(ck['sampler']==dict(tw.SAMPLER_SPEC,next_set_epoch=k),'sampler contradiction')
 require(ck['order_sha']==meta['order_sha'],'base order contradiction')
 ss=rows(run/'steps.jsonl');oo=rows(run/'order.jsonl');ee=rows(run/'epochs.jsonl');hh=rows(run/'eval_history.jsonl')
 ss=[r for r in ss if r['epoch']<=k];oo=[r for r in oo if r['epoch']<=k];ee=[r for r in ee if r['epoch']<=k];hh=[r for r in hh if r['epoch']<=k]
 if len(ss)<bs*k or len(oo)<k or len(ee)<k or len(hh)<k//5:raise Missing('epoch output prefix incomplete')
 require([r['global_step'] for r in ss]==list(range(1,k*bs+1)),'step log contradiction')
 require([r['epoch'] for r in oo]==list(range(1,k+1)) and [r['epoch'] for r in ee]==list(range(1,k+1)),'epoch/order log contradiction')
 require([r['epoch'] for r in hh]==list(range(5,k+1,5)) and equal(hh,ck['eval_history']),'eval history contradiction')
 if expected:
  require(ck['order_sha']==expected['order_sha'],'expected base order contradiction')
  for r in oo:require(r['indices']==expected['epochs'][r['epoch']-1]['indices'],'expected sampler contradiction')
  for r in ee:require(r['order_ids_sha256']==expected['epochs'][r['epoch']-1]['wrapper_order_ids_sha256'],'expected identities contradiction')
 cfg,_=tw.build_cfg(spec,meta['model'],None if meta['model']=='autobot' else meta['lr'])
 model=tw.AutoBotEgo(cfg) if meta['model']=='autobot' else tw.sm.GateSimple(with_agents=meta['model']=='gate');opt,sched,*_=tw.build_optim(model,meta['model'],None if meta['model']=='autobot' else meta['lr'],cfg)
 try:model.load_state_dict(ck['model']);opt.load_state_dict(ck['optimizer']);sched.load_state_dict(ck['scheduler'])
 except Exception as e:raise Contradiction('state load structure mismatch') from e
 ms,os_=tw.state_sha(model,opt);record=ee[k-1]
 require(ms==record['model_sha256'] and os_==record['optimizer_state_sha256'],'model/optimizer state hash contradiction')
 hyper=[{x:list(v) if isinstance(v,tuple) else v for x,v in g.items() if x!='params'} for g in opt.param_groups]
 require(equal(hyper,record['group_hyper']),'optimizer parameter-group contradiction')
 require(sched.last_epoch==record['scheduler_last_epoch']==k and sched._step_count==record['scheduler_step_count'],'scheduler count contradiction')
 lr=meta['lr']
 for milestone in cfg['learning_rate_sched']:
  if milestone<=k:lr*=.5
 require([g['lr'] for g in opt.param_groups]==record['lr_after_scheduler_step']==ck['lr_after_epoch']==[lr],'learning-rate schedule contradiction')
 require(dict(sched.milestones)=={int(x):1 for x in cfg['learning_rate_sched']} and sched.gamma==.5,'scheduler hyperparameter contradiction')
 require(tw.all_finite(ck['model']) and tw.all_finite(ck['optimizer']),'state nonfinite')
 for r in hh:check_npz(run,r['epoch'],r,meta['val_windows'])
 return ck
def choose(run,spec,expected=None):
 run=Path(run);files=sorted(run.glob('ckpt_epoch_*.pt'));last=run/'last.pt'
 all_loaded={str(p):load(p) for p in files+([last] if last.exists() else [])}
 complete={}
 for p in files:
  try:complete[str(p)]=validate(run,p,spec,expected)
  except Missing:pass
 if last.exists():
  ck=all_loaded[str(last)];k=ck['epoch']
  try:
   validate(run,last,spec,expected)
   if k%5==0:
    peer=run/f'ckpt_epoch_{k:03d}.pt'
    if str(peer) not in complete:
     prev=[(c['epoch'],Path(p)) for p,c in complete.items() if c['epoch']<k]
     if not prev:return dict(action='restart',epoch=0,reason='first evaluation last complete but evaluation checkpoint missing')
     e,p=max(prev);return dict(action='resume',epoch=e,source=str(p),reason='evaluation checkpoint incomplete; previous evaluation boundary')
    require(equal(ck,complete[str(peer)]),'last/peer checkpoint contradiction')
   complete[str(last)]=ck
  except Missing:pass
 if not complete:return dict(action='stop',reason='no complete saved state')
 p,ck=max(complete.items(),key=lambda x:x[1]['epoch']);return dict(action='resume',epoch=ck['epoch'],source=p,reason='largest retained complete state')
def backup(run):
 run=Path(run).resolve();require(run.is_relative_to(N.resolve()),'run outside allowed task directory')
 dst=N/'interruptions_r3'/(run.name+'_'+str(time.time_ns()));dst.parent.mkdir(exist_ok=True);shutil.copytree(run,dst)
 put(dst/'SHA256_MANIFEST.json',[dict(path=str(p.relative_to(dst)),sha256=sha(p)) for p in dst.rglob('*') if p.is_file()]);return dst
def readonly(root):
 for p in sorted(root.rglob('*'),key=lambda p:len(p.parts),reverse=True):p.chmod(0o555 if p.is_dir() else 0o444)
 root.chmod(0o555)
def prepare(run,spec,expected=None,dry=False):
 run=Path(run);decision=choose(run,spec,expected)
 if decision['action']=='stop' or dry:return decision
 saved=backup(run);decision['backup']=str(saved)
 if decision['action']=='restart':
  readonly(saved);new=run.with_name(run.name+'_restart_'+str(time.time_ns()));decision['new_run']=str(new);return decision
 k=decision['epoch'];source=saved/Path(decision['source']).name
 for name in ['steps.jsonl','order.jsonl','epochs.jsonl','eval_history.jsonl']:
  rr=[r for r in rows(saved/name) if r['epoch']<=k];(run/name).write_text(''.join(json.dumps(r)+'\n' for r in rr))
 for pattern in ['ckpt_epoch_*.pt','eval_epoch_*.npz','state_epoch_*.pt']:
  for p in run.glob(pattern):
   if int(p.stem.rsplit('_',1)[1])>k:p.unlink()
 for p in run.glob('*.tmp'):p.unlink()
 shutil.copy2(source,run/'last.pt');require(sha(run/'last.pt')==sha(source),'checkpoint copy differs')
 if k<5:require(load(run/'last.pt')['eval_history']==[],'early empty-history condition')
 readonly(saved);put(run/'RECOVERY_RECEIPT.json',decision);return decision
