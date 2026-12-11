"""Only chosen refits receive one outer evaluation, using native singletons."""
import os,sys,time
os.environ['CUBLAS_WORKSPACE_CONFIG']=':4096:8'
os.environ['OMP_NUM_THREADS']='2';os.environ['MKL_NUM_THREADS']='2'
from common import *
from data import mapping,modes_batch,gains_J,metrics,native_one
def main(name):
 import numpy as np,torch
 verify_registration();vendors();p=read(ROOT/'plan.json');tm=read(ROOT/'teacher_manifest.json');assert read(ROOT/'refit_complete.json')['passed']
 from cross_backbone.adapters import SkillFormerAdapter,WayformerAdapter
 from shared_ranker import ranker
 assert torch.cuda.is_available();torch.set_num_threads(2);torch.use_deterministic_algorithms(True);torch.backends.cuda.matmul.allow_tf32=False;torch.backends.cudnn.allow_tf32=False
 ad=(SkillFormerAdapter if name=='SF' else WayformerAdapter)(tm['specs'][name],'cuda:0',20261006);torch.set_num_threads(2);k=p['K'][name];choices=read(ROOT/'selected_steps.json');models={};started=time.time()
 for c in choices['choices']:
  if c['model']!=name:continue
  for seed in p['seeds']:
   folder=ROOT/'results/refit'/name/str(c['fold'])/str(c['size'])/'all'/str(seed);meta=read(folder/'complete.json');path=folder/str(c['step'])/'ranker.pt'
   assert sha(path)==meta['files'][str(path.relative_to(ROOT))] and not meta['outer_test_labels_accessed'];m=ranker();m.load_state_dict(torch.load(path,map_location='cpu',weights_only=True)['state_dict']);m.eval().requires_grad_(False);models[c['fold'],c['size'],seed]=m
 bygroup={g:f for f in range(5) for g in p['outer_splits'][str(f)]['test']};rows=[]
 for number,q in enumerate(p['queue']):
  sid=q['scene_id'];folder=ROOT/'evaluation'/name/sid;complete=folder/'complete.json'
  if complete.exists():rows.append(read(complete));continue
  data=ROOT/'data'/name/sid;info=read(data/'complete.json');assert sha(data/'native.npz')==info['files']['native.npz'];a=npz(data/'native.npz');n=info['N'];f=bygroup[q['group']];x=npz(data/f'features{f}.npz')['X'];gg=gain(name,sid,{sid});d=gg['D'];decisions=[]
  for size in p['sizes']:
   for seed in p['seeds']:
    with torch.inference_mode():score=models[f,size,seed](torch.from_numpy(x)).numpy()
    idx,_=utility(score,d);oracle=None
    if info['G1']>1e-5:
     from scipy.stats import rankdata
     oracle=float(100*(rankdata(-score)[d>=d.max()-1e-5].mean()-1)/max(1,len(score)-1))
    decisions.append(dict(size=size,seed=seed,action_index=idx,oracle_percentile=oracle))
  # Decisions are now fixed; read own outer labels to evaluate, never choose a checkpoint.
  base=tuple(range(min(k,n)));y0=modes_batch(ad,name,a,[base],sid);j0=float(gains_J(ad,name,y0,a['labels'])[0]);assert abs(j0-info['J0'])<=p['repeat_tolerance'];assert np.max(np.abs(native_one(ad,name,a,sid)-y0[0,0]))<=p['repeat_tolerance'];cache={None:(j0,metrics(y0[0],a['labels']))};files={}
  for idx in sorted({r['action_index'] for r in decisions if r['action_index'] is not None}):
   o,i=divmod(idx,n-k);ss=tuple(sorted(set(range(k))-{o}|{k+i}));assert len(ss)==len(set(ss))==k
   yy=modes_batch(ad,name,a,[ss],sid);yr=modes_batch(ad,name,a,[ss],sid);assert np.max(np.abs(yy-yr))<=p['repeat_tolerance'];j=float(gains_J(ad,name,yy,a['labels'])[0]);assert abs(j-gg['J1'][idx])<=p['batch_singleton_tolerance_m'];cache[idx]=(j,metrics(yy[0],a['labels']));fn=f'action{idx}.npz';save_npz(folder/fn,modes=yy[0]);files[fn]=sha(folder/fn)
   if name=='WF':
    scene=dict(entry=dict(q,scenario_token=sid.split('__')[0]),arrays=a,metadata=dict(agent_tokens=info['tokens'],native_order=info['tokens']))
    assert np.max(np.abs(ad.predict_subset(scene,tuple(info['tokens'][j] for j in ss))-yy[0,0]))<=p['repeat_tolerance'],'Top6 changes original Top1'
  for r in decisions:
   j,mt=cache[r['action_index']];r.update(U=j0-j,selected_J=j,metrics=mt,executed=r['action_index'] is not None,catastrophic=j0-j<-.5,relative_gain=(j0-j)/j0 if j0>0 else None,G1=info['G1'],regret=info['G1']-(j0-j))
  row=dict(scene_id=sid,group=q['group'],city=q['city'],model=name,fold=f,N=n,K=k,truncated=n>k,J0=j0,baseline=cache[None][1],policies=decisions,old_policies=info['old_policies'],native_singleton=True,outer_checkpoint_preselected=True,files=files)
  write(complete,row);rows.append(row);write(ROOT/(name+'_evaluation_progress.json'),dict(completed=number+1,total=994,seconds=time.time()-started));print('EVAL',name,number+1,sid,'actions',len(cache)-1,flush=True)
 write(ROOT/(name+'_evaluation_complete.json'),dict(passed=True,windows=len(rows),recordings=80,outer_only_after_selection=True,sealed_access=False,seconds=time.time()-started))
if __name__=='__main__':main(sys.argv[1])
