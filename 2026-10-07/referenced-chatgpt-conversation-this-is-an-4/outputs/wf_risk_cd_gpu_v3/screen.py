"""Frozen WF exact gain queries, primary Top1 singleton; partial labels explicit."""
import os,sys,argparse,math,time
os.environ.setdefault('CUBLAS_WORKSPACE_CONFIG',':4096:8')
from common import *
from native import load,save
# native.py is deliberately CPU-only; restore this separately launched GPU process
# before importing torch. This does not alter inference math or model identity.
os.environ['CUDA_VISIBLE_DEVICES']='0'

def action_subset(tokens,index,k=19):
 n=len(tokens);assert n>k and 0<=index<k*(n-k);o,col=divmod(index,n-k);ranks=sorted(set(range(k))-{o}|{k+col});assert len(ranks)==len(set(ranks))==k
 return tuple(tokens[i] for i in ranks)

def policy_queries(scores):
 import numpy as np
 score=np.asarray(scores);assert np.isfinite(score).all();n=len(score)
 top=int(score.argmax()) if n and score.max()>0 else None
 near=np.argsort(-score,kind='stable')[:int(math.ceil(.1*n))].tolist() if n else []
 return top,[int(i) for i in near]

def main(start,end):
 register();tm=read(ROOT/'teacher_manifest.json');sys.path.insert(0,str(ROOT.parent/'selector_selection_conditioned_v1/dev_vendor'))
 import numpy as np,torch
 from cross_backbone.adapters import WayformerAdapter
 assert torch.cuda.is_available();torch.set_num_threads(1);torch.use_deterministic_algorithms(True);torch.backends.cuda.matmul.allow_tf32=False;torch.backends.cudnn.allow_tf32=False
 spec=tm['WF_spec'];os.chdir(spec['project_root']);adapter=WayformerAdapter(spec,'cuda:0',20261006);torch.set_num_threads(1);queue=read(ROOT/'D_preparation/queue.json')
 write(ROOT/'GPU_RUNTIME.json',dict(CUDA_available=True,device=torch.cuda.get_device_name(),torch=torch.__version__,CUDA=torch.version.cuda,pid=os.getpid(),checkpoint_sha256=spec['checkpoint_sha256'],actual_device=str(adapter.device),deterministic=True,TF32=False))
 for item in queue[start:end]:
  sid=item['scene_id'];out=ROOT/'gains'/sid;done=out/'complete.json'
  if done.exists():
   row=read(done)
   for n,h in row.get('files',{}).items():assert sha(out/n)==h
   continue
  fm=read(ROOT/'features'/sid/'complete.json');row=dict(scene_id=sid,group=item['group'],queue_index=item['queue_index'],seed_timestamp_us=item['seed_timestamp_us'],status=fm['status'],files={},policies=[],confirmation_used=False)
  if fm['status']!='passed':row['error']=fm.get('error',fm.get('reason'));write(done,row);continue
  # Errors in GPU checks abort the batch; they are never swallowed as ordinary negative examples.
  wr=read(ROOT/'native/WF'/sid/'complete.json');a=load(ROOT/'native/WF'/sid/'inputs.npz');tokens=wr['tokens'];count=19*(len(tokens)-19);wanted=set();primary=set();policies=[]
  for policy in tm['policies']:
   score=load(ROOT/'features'/sid/(policy['policy_id']+'.npz'))['scores'];assert len(score)==count;top,near=policy_queries(score);wanted.update(near)
   if top is not None:primary.add(top);wanted.add(top)
   policies.append(dict(policy_id=policy['policy_id'],Top1_index=top,B_executed=top is not None,Top1_score=float(score[top]) if top is not None else None,near_indices=near))
  scene=dict(entry=dict(item,timestamp_us=wr['timestamp_us']),arrays=a,metadata=dict(agent_tokens=tokens,native_order=tokens));baseline=tuple(tokens[:19]);torch.cuda.reset_peak_memory_stats();started=time.monotonic();j0=adapter.evaluate_subset(scene,baseline)['J'];rep=adapter.evaluate_subset(scene,baseline)['J'];rev=adapter.evaluate_subset(scene,tuple(reversed(baseline)))['J'];pred=adapter.predict_subset(scene,baseline);native=adapter.predict_native_baseline(scene)
  assert np.isfinite(j0) and abs(j0-rep)<=1e-5 and abs(j0-rev)<=1e-5 and np.max(np.abs(pred-native))<=1e-5,'Native/no-op/order/repeat sanity failed'
  js={};single={};checks=[]
  for index in sorted(primary):
   subset=action_subset(tokens,index);single[index]=adapter.evaluate_subset(scene,subset)['J'];again=adapter.evaluate_subset(scene,subset)['J'];assert abs(single[index]-again)<=1e-5,'Top1 repeated forward unstable'
  indices=sorted(wanted)
  for pos in range(0,len(indices),32):
   ix=indices[pos:pos+32];subsets=[action_subset(tokens,i) for i in ix];values=adapter.evaluate_subsets(scene,subsets);assert len(values)==len(ix) and np.isfinite(values).all()
   for i,j in zip(ix,values):js[i]=float(j)
   if pos==0 and ix:
    singleton=single.get(ix[0]);singleton=adapter.evaluate_subset(scene,subsets[0])['J'] if singleton is None else singleton;checks.append(dict(action_index=ix[0],singleton_J=singleton,batch_J=js[ix[0]],absolute_difference=abs(singleton-js[ix[0]])))
  for i,j in single.items():checks.append(dict(action_index=i,singleton_J=j,batch_J=js[i],absolute_difference=abs(j-js[i])))
  exact={i:float(j0-single.get(i,js[i])) for i in indices};batch={i:float(j0-js[i]) for i in indices}
  for policy in policies:
   top=policy['Top1_index'];d=0. if top is None else exact[top];policy.update(D=d,catastrophic=d<-.5,J0=j0,Jselected=j0-d,relative_D_over_J0=d/j0 if j0 else None,near_cat_actions=sum(exact[i]<-.5 for i in policy['near_indices']),primary_singleton=True)
  labels=np.full(count,np.nan,np.float64);mask=np.zeros(count,bool)
  for i,d in exact.items():labels[i]=d;mask[i]=True
  assert np.array_equal(np.flatnonzero(mask),np.asarray(indices,int)) and np.isnan(labels[~mask]).all()
  save(out/'gains.npz',D=labels,queried_mask=mask,action_indices=np.asarray(indices,np.int64),D_batch=np.asarray([batch[i] for i in indices]),J0=np.asarray(j0),primary_indices=np.asarray(sorted(primary),np.int64),out_tokens=np.asarray(tokens[:19]),in_tokens=np.asarray(tokens[19:]));sanity=dict(baseline_repeat_error=abs(j0-rep),membership_permutation_error=abs(j0-rev),native_prediction_error=float(np.max(np.abs(pred-native))),same_K=True,ordering_restored=True,partial_action_labels=len(indices)<count,legal_actions=count,queried_actions=len(indices),Top1_singleton_checks=checks,frozen_backbone=True,GT_excluded_from_prediction_mapping=True,GPU_peak_allocated_bytes=int(torch.cuda.max_memory_allocated()),GPU_seconds=time.monotonic()-started)
  row.update(status='passed',policies=policies,selected_dangerous=any(p['catastrophic'] for p in policies),dangerous_policy_count=sum(p['catastrophic'] for p in policies),sanity=sanity,files={'gains.npz':sha(out/'gains.npz')},checkpoint_sha256=spec['checkpoint_sha256'],future_GT_in_features=False);write(done,row);print('GPU_GAIN',item['queue_index'],sid,count,len(indices),row['dangerous_policy_count'],flush=True)
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('start',type=int);a.add_argument('end',type=int);v=a.parse_args();main(v.start,v.end)
