"""Replay cached original features/scores to check the GPU-runtime CPU frontend."""
import os,sys,json
from pathlib import Path
os.environ['CUDA_VISIBLE_DEVICES']='';os.environ['OMP_NUM_THREADS']='1';os.environ['MKL_NUM_THREADS']='1'
r=Path('/root/autodl-tmp');sc=r/'selector_selection_conditioned_v1';prev=r/'selector_risk_veto_v1';base=r/'selector_listwise_v1';sys.path.insert(0,str(prev/'vendor'));sys.path.insert(0,str(sc/'dev_vendor'));sys.path.insert(0,str(base));sys.path.insert(0,str(r/'wf_risk_cd_gpu_v3'))
from common import read,sha,write
from native import load
import numpy as np,torch
from shared_ranker import ranker
from skill_context_selector_v2.motion import load as load_motion,predict
from cross_backbone.features import build184
from cross_backbone.legacy_core import future_features,cv_predictions
torch.set_num_threads(1);torch.use_deterministic_algorithms(True);c=read(prev/'assets/motion_protocol.json');c['model']['vae_weights']=str(prev/'assets/vae_weights.pt');c['model']['z_stats']=str(prev/'assets/z_stats.pt');bundle=load_motion(sc/'motion80/0.pt',c,'cpu');tm=read(r/'wf_risk_cd_gpu_v3/teacher_manifest.json');pol=next(p for p in tm['policies'] if p['fold']==0 and p['seed']==20261006);m=ranker();m.load_state_dict(torch.load(pol['checkpoint'],weights_only=True,map_location='cpu')['state_dict']);m.eval();rows=[]
entries={e['scene_id']:e for e in read(sc/'development/SF_extraction.json')['entries']}
for wr in read(sc/'development/WF_extraction.json')['rows']:
 if wr['status']!='passed':continue
 sid=wr['scene_id'];e=entries[sid];sf0=load(sc/'development/SF'/e['group']/sid/'inputs.npz');wf0=load(sc/'development/WF'/(sid+'.npz'));names=['pool','ego','present','history_times','ego_present','skill_eligible'];sf={k:sf0[k] for k in names};wf={k:wf0[k] for k in names};desc=future_features(sf,predict(bundle,sf)).astype(np.float32);wd=future_features(wf,cv_predictions(wf))
 for j,t in enumerate(wr['native_tokens']):
  if t in wr['SF_tokens']:wd[j]=desc[wr['SF_tokens'].index(t)]
  else:assert not wf['skill_eligible'][j]
 x=build184(wf,wd,19);old=load(sc/'development/features/WF/0'/(sid+'.npz'))['X']
 with torch.inference_mode():scores=m(torch.from_numpy(x)).numpy()
 original=load(sc/'development/B_scores/WF/0/20261006'/(sid+'.npz'))['scores'];dx=float(np.max(np.abs(x-old)));ds=float(np.max(np.abs(scores-original)));assert dx<=2e-5 and ds<=2e-5;assert int(scores.argmax())==int(original.argmax()) and bool(scores.max()>0)==bool(original.max()>0);rows.append(dict(scene_id=sid,max_feature_difference=dx,max_score_difference=ds,selected_action_identical=True))
write(r/'wf_risk_cd_gpu_v3/FEATURE_REPLAY_GATE.json',dict(passed=True,rows=rows,original_cached_cases_only=True,no_new_GT_or_gain_queries=True,feature_or_architecture_change=False,runtime=torch.__version__));print('CACHED_FRONTEND_REPLAY_PASSED',len(rows),rows,flush=True)
