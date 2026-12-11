"""SF native184 plus verified reuse of WF184, all original donor pairings."""
import os,sys
os.environ['CUDA_VISIBLE_DEVICES']='';os.environ['OMP_NUM_THREADS']='1';os.environ['MKL_NUM_THREADS']='1'
from common import *
def load(p):
 import numpy as np
 with np.load(p,allow_pickle=False) as z:return {k:z[k] for k in z.files}
def save(p,**a):
 import numpy as np
 p=Path(p);p.parent.mkdir(parents=True,exist_ok=True);q=p.with_suffix('.partial')
 with q.open('wb') as f:np.savez_compressed(f,**a)
 q.replace(p)
def main():
 register();tm=read(ROOT/'teacher_manifest.json');sys.path.insert(0,str(RISK/'vendor'));sys.path.insert(0,str(SC/'dev_vendor'));sys.path.insert(0,str(BASE))
 import numpy as np,torch
 from shared_ranker import ranker
 from skill_context_selector_v2.motion import load as motion_load,predict
 from cross_backbone.features import build184
 from cross_backbone.legacy_core import future_features
 torch.set_num_threads(1);torch.use_deterministic_algorithms(True)
 c=read(RISK/'assets/motion_protocol.json');c['model']['vae_weights']=str(RISK/'assets/vae_weights.pt');c['model']['z_stats']=str(RISK/'assets/z_stats.pt')
 assert sha(c['model']['vae_weights'])==c['vae_sha256'] and sha(c['model']['z_stats'])==c['z_stats_sha256']
 donors={d['fold']:motion_load(d['path'],c,'cpu') for d in tm['donors']};models=[]
 for row in tm['policies']:
  assert sha(row['checkpoint'])==row['sha256'];m=ranker();state=torch.load(row['checkpoint'],map_location='cpu',weights_only=True);assert set(state)=={'state_dict'} or 'state_dict' in state
  m.load_state_dict(state['state_dict'],strict=True);m.eval().requires_grad_(False);models.append((row,m))
 names=['pool','ego','present','history_times','ego_present','skill_eligible']
 for q in tm['cohort']:
  sid=q['scene_id']
  for name,k in [('SF',18),('WF',19)]:
   dest=ROOT/'features'/name/sid;done=dest/'complete.json'
   if done.exists():
    old=read(done)
    for n,h in old.get('files',{}).items():assert sha(dest/n)==h
    continue
   meta=read(V3/'native'/name/sid/'complete.json');out=dict(scene_id=sid,group=q['group'],model=name,status='unusable',files={},future_GT_in_features=False)
   if meta['status']!='passed' or meta.get('N',0)<k:
    out['reason']=meta.get('error','Native N below K');write(done,out);continue
   src=V3/'native'/name/sid/'inputs.npz';assert sha(src)==meta['files']['inputs.npz'];original=load(src);a={n:original[n] for n in names};count=k*(meta['N']-k);scoresmeta=[]
   for f in range(5):
    if name=='WF':
     oldmeta=read(V3/'features'/sid/'complete.json');fp=V3/'features'/sid/f'fold{f}.npz';assert sha(fp)==oldmeta['files'][fp.name];x=load(fp)['X']
    else:
     desc=future_features(a,predict(donors[f],a)).astype(np.float32);x=build184(a,desc,k) if count else np.empty((0,184),np.float32)
    assert x.shape==(count,184) and np.isfinite(x).all();save(dest/f'fold{f}.npz',X=x);out['files'][f'fold{f}.npz']=sha(dest/f'fold{f}.npz')
    for row,m in models:
     if row['model']!=name or row['fold']!=f:continue
     with torch.inference_mode():score=m(torch.from_numpy(x)).numpy() if count else np.empty(0,np.float32)
     assert score.shape==(count,) and np.isfinite(score).all()
     replay=None
     if name=='WF' and row['objective']=='B':
      prev=load(V3/'features'/sid/f'WF_B80_f{f}_s{row["seed"]}.npz')['scores'];replay=float(np.max(np.abs(score-prev))) if count else 0.;assert replay<=2e-6
      assert (int(score.argmax()) if count and score.max()>0 else None)==(int(prev.argmax()) if count and prev.max()>0 else None)
     fn=row['policy_id']+'.npz';save(dest/fn,scores=score);out['files'][fn]=sha(dest/fn);scoresmeta.append(dict(policy_id=row['policy_id'],WF_B_v3_logit_error=replay))
   out.update(status='passed',N=meta['N'],K=k,legal_actions=count,policies=scoresmeta,input_sha256=sha(src),observable_keys=names);write(done,out);print('FEATURES',name,sid,count,flush=True)
 write(ROOT/'features_complete.json',dict(passed=True,cohort_scenes=len(tm['cohort']),no_training=True,confirmation_used=False))
if __name__=='__main__':main()
