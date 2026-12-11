"""Native singleton subset evaluation, own labels and complete trajectories."""
import os,sys,argparse,time
os.environ['CUDA_VISIBLE_DEVICES']='0';os.environ['CUBLAS_WORKSPACE_CONFIG']=':4096:8'
from common import *
def load(p):
 import numpy as np
 with np.load(p,allow_pickle=False) as z:return {k:z[k] for k in z.files}
def save(p,**a):
 import numpy as np
 p=Path(p);p.parent.mkdir(parents=True,exist_ok=True);q=p.with_suffix('.partial')
 with q.open('wb') as f:np.savez_compressed(f,**a)
 q.replace(p)
def subset(tokens,index,k):
 if index is None:return tuple(tokens[:k])
 assert len(tokens)>k and 0<=index<k*(len(tokens)-k)
 o,i=divmod(index,len(tokens)-k);r=sorted(set(range(k))-{o}|{k+i});assert len(r)==len(set(r))==k
 return tuple(tokens[j] for j in r)
def metrics(modes,gt):
 import numpy as np
 assert modes.ndim==3 and modes.shape[1:]==gt.shape==(30,2) and np.isfinite(modes).all()
 d=np.linalg.norm(modes.astype(np.float64)-gt.astype(np.float64)[None],axis=-1);ade=d.mean(-1);fde=d[:,-1]
 return dict(top1_ADE=float(ade[0]),top1_FDE=float(fde[0]),MR1=int(fde[0]>2.),minADE=float(ade.min()),minFDE=float(fde.min()),MR=int(fde.min()>2.),mode_count=len(modes))
def main(name):
 register();tm=read(ROOT/'teacher_manifest.json');assert tm['passed'] and read(ROOT/'features_complete.json')['passed'];sys.path.insert(0,str(SC/'dev_vendor'))
 import numpy as np,torch
 from cross_backbone.adapters import SkillFormerAdapter,WayformerAdapter
 assert torch.cuda.is_available();torch.set_num_threads(1);torch.use_deterministic_algorithms(True);torch.backends.cuda.matmul.allow_tf32=False;torch.backends.cudnn.allow_tf32=False
 spec=tm['specs'][name];os.chdir(spec['project_root']);ad=(SkillFormerAdapter if name=='SF' else WayformerAdapter)(spec,'cuda:0',20261006);torch.set_num_threads(1);k=ad.get_K()
 write(ROOT/f'GPU_{name}.json',dict(torch=torch.__version__,cuda=torch.version.cuda,device=torch.cuda.get_device_name(),actual_cuda=True,pid=os.getpid(),TF32=False))
 for q in tm['cohort']:
  sid=q['scene_id'];folder=ROOT/'evaluation'/name/sid;done=folder/'complete.json'
  if done.exists():
   old=read(done)
   for n,h in old.get('files',{}).items():assert sha(folder/n)==h
   continue
  fm=read(ROOT/'features'/name/sid/'complete.json');row=dict(scene_id=sid,group=q['group'],model=name,status=fm['status'],files={})
  if fm['status']!='passed':row['reason']=fm['reason'];write(done,row);continue
  nm=read(V3/'native'/name/sid/'complete.json');inp=V3/'native'/name/sid/'inputs.npz';assert sha(inp)==nm['files']['inputs.npz'];a=load(inp);tokens=nm['tokens'];scene=dict(entry=dict(q,timestamp_us=nm['timestamp_us']),arrays=a,metadata=dict(agent_tokens=tokens,native_order=tokens));base=subset(tokens,None,k);count=k*(len(tokens)-k);chosen=[]
  for policy in tm['policies']:
   if policy['model']!=name:continue
   fp=ROOT/'features'/name/sid/(policy['policy_id']+'.npz');assert sha(fp)==fm['files'][fp.name];score=load(fp)['scores'];assert len(score)==count
   idx=int(score.argmax()) if count and score.max()>0 else None;chosen.append(dict(policy_id=policy['policy_id'],objective=policy['objective'],fold=policy['fold'],seed=policy['seed'],action_index=idx,score=float(score[idx]) if idx is not None else None))
  primary=ad.evaluate_subset(scene,base);repeat=ad.evaluate_subset(scene,base);rev=ad.evaluate_subset(scene,tuple(reversed(base)));assert abs(primary['J']-repeat['J'])<=1e-5 and np.max(np.abs(primary['prediction']-rev['prediction']))<=1e-5
  if name=='WF':native=ad.predict_native_baseline(scene)
  else:
   mapping=dict(agents=a['baseline_agents'],matrix=a['matrix'],token=q['scenario_token'])
   with torch.inference_mode():native=ad.native.model.net.predict([mapping],ad.native.model.device)[0].cpu().numpy()
  assert np.max(np.abs(native-primary['prediction']))<=1e-5,'Native no-op changed'
  cache={};torch.cuda.reset_peak_memory_stats();started=time.monotonic()
  for idx in [None]+sorted({p['action_index'] for p in chosen if p['action_index'] is not None}):
   selected=subset(tokens,idx,k);one=primary if idx is None else ad.evaluate_subset(scene,selected);twice=ad.evaluate_subset(scene,selected);assert abs(one['J']-twice['J'])<=1e-5
   modes=ad.predict_modes(scene,selected,6) if name=='WF' else one['prediction'][None];assert np.max(np.abs(modes[0]-one['prediction']))<=1e-5,'Supplementary top6 changes primary'
   if name=='WF':assert modes.shape==(6,30,2)
   m=metrics(modes,a['labels'][:,:2]);m['primary_J']=one['J'];m['primary_FDE']=one['FDE'];cache[idx]=m
   fn=('baseline' if idx is None else f'action{idx}')+'.npz';save(folder/fn,trajectories=modes,GT=a['labels'][:,:2]);row['files'][fn]=sha(folder/fn)
  v3=read(V3/'gains'/sid/'complete.json') if name=='WF' else None
  for p in chosen:
   m=cache[p['action_index']];p.update(metrics=m,D=primary['J']-m['primary_J'],executed=p['action_index'] is not None,catastrophic=primary['J']-m['primary_J']<-.5)
   if name=='WF' and p['objective']=='B':
    old=next(z for z in v3['policies'] if z['policy_id']==p['policy_id']);assert old['Top1_index']==p['action_index'] and abs(old['D']-p['D'])<=2e-5,'V3 B exact identity/gain mismatch';p['v3_D_replay_error']=abs(old['D']-p['D'])
  row.update(status='passed',baseline=cache[None],policies=chosen,K=k,N=len(tokens),native_mode_count=1 if name=='SF' else 6,GT_only_metrics=True,source_input_sha256=sha(inp),teacher_sha256=sha(ROOT/'teacher_manifest.json'),sanity=dict(repeat_error=abs(primary['J']-repeat['J']),ordering_prediction_error=float(np.max(np.abs(primary['prediction']-rev['prediction']))),native_error=float(np.max(np.abs(native-primary['prediction']))),same_K=True,GPU_peak_allocated_bytes=int(torch.cuda.max_memory_allocated()),GPU_seconds=time.monotonic()-started));write(done,row);print('EVALUATED',name,sid,len(cache),flush=True)
 write(ROOT/f'evaluation_{name}_complete.json',dict(complete=True,cohort_size=len(tm['cohort']),no_training=True,confirmation_used=False))
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('model',choices=['SF','WF']);main(a.parse_args().model)
