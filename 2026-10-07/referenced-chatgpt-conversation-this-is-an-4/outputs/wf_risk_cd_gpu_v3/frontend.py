"""Original 184D and frozen donor/policy pairing; observable whitelist only."""
import os,sys,argparse
os.environ['CUDA_VISIBLE_DEVICES']='';os.environ['OMP_NUM_THREADS']='1';os.environ['MKL_NUM_THREADS']='1'
from common import *
from native import load,save

def main(start,end):
 register();tm=read(ROOT/'teacher_manifest.json');sc=ROOT.parent/'selector_selection_conditioned_v1';prev=ROOT.parent/'selector_risk_veto_v1';base=ROOT.parent/'selector_listwise_v1';sys.path.insert(0,str(prev/'vendor'));sys.path.insert(0,str(sc/'dev_vendor'));sys.path.insert(0,str(base))
 import numpy as np,torch
 from shared_ranker import ranker
 from skill_context_selector_v2.motion import load as load_motion,predict
 from cross_backbone.features import build184
 from cross_backbone.legacy_core import future_features,cv_predictions
 torch.set_num_threads(1);torch.use_deterministic_algorithms(True)
 c=read(prev/'assets/motion_protocol.json');c['model']['vae_weights']=str(prev/'assets/vae_weights.pt');c['model']['z_stats']=str(prev/'assets/z_stats.pt');assert sha(c['model']['vae_weights'])==c['vae_sha256'] and sha(c['model']['z_stats'])==c['z_stats_sha256']
 queue=read(ROOT/'D_preparation/queue.json');donors={d['fold']:load_motion(d['path'],c,'cpu') for d in tm['donors']};policies=[]
 for row in tm['policies']:
  assert sha(row['checkpoint'])==row['sha256'];m=ranker();m.load_state_dict(torch.load(row['checkpoint'],map_location='cpu',weights_only=True)['state_dict']);m.eval().requires_grad_(False);policies.append((row,m))
 names=['pool','ego','present','history_times','ego_present','skill_eligible']
 for item in queue[start:end]:
  sid=item['scene_id'];out=ROOT/'features'/sid;done=out/'complete.json'
  if done.exists():
   meta=read(done)
   for n,h in meta.get('files',{}).items():assert sha(out/n)==h
   continue
  row=dict(scene_id=sid,status='frontend_unusable',files={},future_GT_in_features=False,new_scene_seen_by_teacher=False)
  try:
   wr=read(ROOT/'native/WF'/sid/'complete.json');sr=read(ROOT/'native/SF'/sid/'complete.json')
   if wr['status']!='passed':row.update(status='WF_technical_failure',reason=wr['error']);write(done,row);continue
   if wr['N']==19:
    # Structural no-op needs no learned feature; SF context availability cannot reject it.
    rows=[]
    for f in range(5):
     fp=out/f'fold{f}.npz';save(fp,X=np.empty((0,184),np.float32));row['files'][fp.name]=sha(fp)
    for policy,m in policies:
     q=out/(policy['policy_id']+'.npz');save(q,scores=np.empty(0,np.float32));row['files'][q.name]=sha(q);rows.append(dict(policy_id=policy['policy_id'],fold=policy['fold'],seed=policy['seed'],checkpoint_sha256=policy['sha256'],structural_noop=True))
    row.update(status='passed',policies=rows,legal_actions=0,N=19,structural_noop=True,observable_keys=names);write(done,row);continue
   if sr['status']!='passed':raise ValueError('Native SF frontend context unavailable: '+sr['error'])
   sf0=load(ROOT/'native/SF'/sid/'inputs.npz');wf0=load(ROOT/'native/WF'/sid/'inputs.npz');sf={k:sf0[k] for k in names};wf={k:wf0[k] for k in names};assert sr['timestamp_us']==wr['timestamp_us'];st=sr['tokens'];wt=wr['tokens'];assert len(st)==len(set(st)) and len(wt)==len(set(wt))
   for token in set(st)&set(wt):
    i=st.index(token);j=wt.index(token);assert np.array_equal(sf['pool'][i][:,[0,1,2,3,5,6,7,8]],wf['pool'][j][:,[0,1,2,3,5,6,7,8]]) and np.array_equal(sf['present'][i],wf['present'][j]),'Native shared history/current identity mismatch'
   count=19*(len(wt)-19);rows=[]
   for f in range(5):
    desc=future_features(sf,predict(donors[f],sf)).astype(np.float32);wdesc=future_features(wf,cv_predictions(wf))
    for j,t in enumerate(wt):
     if t in st:wdesc[j]=desc[st.index(t)]
     else:assert not wf['skill_eligible'][j],'Eligible WF token missing from original SF context'
    x=build184(wf,wdesc,19) if count else np.empty((0,184),np.float32);fp=out/f'fold{f}.npz';save(fp,X=x);row['files'][fp.name]=sha(fp)
    for policy,m in policies:
     if policy['fold']!=f:continue
     with torch.inference_mode():score=m(torch.from_numpy(x)).numpy() if count else np.empty(0,np.float32)
     assert score.shape==(count,) and np.isfinite(score).all();q=out/(policy['policy_id']+'.npz');save(q,scores=score);row['files'][q.name]=sha(q);rows.append(dict(policy_id=policy['policy_id'],fold=f,seed=policy['seed'],checkpoint_sha256=policy['sha256'],donor_sha256=tm['donors'][f]['sha256']))
   assert len(rows)==15;row.update(status='passed',policies=rows,legal_actions=count,N=len(wt),native_SF_N=len(st),shared_tokens=len(set(st)&set(wt)),native_pools_equal=set(st)==set(wt),observable_keys=names)
  except Exception as exc:row.update(error=type(exc).__name__+': '+str(exc))
  write(done,row);print('FEATURES',sid,row['status'],row.get('legal_actions',row.get('error')),flush=True)
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('start',type=int);a.add_argument('end',type=int);v=a.parse_args();main(v.start,v.end)
