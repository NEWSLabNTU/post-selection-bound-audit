"""Old-cache-only regression: same184D/scores and no GT feature input."""
import os,sys,json,hashlib
from pathlib import Path
os.environ['CUDA_VISIBLE_DEVICES']='';os.environ['OMP_NUM_THREADS']='1'
R=Path(__file__).resolve().parent;P=R.parent
for p in [P/'selector_risk_veto_v1/vendor',P/'selector_listwise_v1',P/'selector_selection_conditioned_v1/dev_vendor']:sys.path.insert(0,str(p))
import numpy as np,torch
torch.set_num_threads(1)
from skill_context_selector_v2.motion import load,predict
from cross_backbone.features import build184,select
from cross_backbone.legacy_core import future_features
from shared_ranker import ranker
def read(p):return json.loads(Path(p).read_text())
def arrays(p):
 with np.load(p,allow_pickle=False) as z:return {k:z[k] for k in z.files}
tm=read(P/'selector_generalization_v4/teacher_manifest.json');sid=tm['cohort'][0]['scene_id'];config=read(P/'selector_risk_veto_v1/assets/motion_protocol.json')
config['model']['vae_weights']=str(P/'selector_risk_veto_v1/assets/vae_weights.pt');config['model']['z_stats']=str(P/'selector_risk_veto_v1/assets/z_stats.pt')
donor=load(next(d['path'] for d in tm['donors'] if d['fold']==0),config,'cpu');rows=[]
for name,k in [('SF',18),('WF',19)]:
 a=arrays(P/'wf_risk_cd_gpu_v3/native'/name/sid/'inputs.npz');obs={n:a[n] for n in ['pool','ego','present','history_times','ego_present','skill_eligible']};assert 'labels' not in obs
 x=build184(obs,future_features(obs,predict(donor,obs)).astype(np.float32),k);old=arrays(P/'selector_generalization_v4/features'/name/sid/'fold0.npz')['X'];xe=float(np.max(np.abs(x-old)));assert xe<=1e-5
 for p in tm['policies']:
  if p['model']==name and p['objective']=='A' and p['fold']==0:
   m=ranker();m.load_state_dict(torch.load(p['checkpoint'],map_location='cpu',weights_only=True)['state_dict']);m.eval()
   with torch.inference_mode():s=m(torch.from_numpy(x)).numpy()
   old=arrays(P/'selector_generalization_v4/features'/name/sid/(p['policy_id']+'.npz'))['scores'];err=float(np.max(np.abs(s-old)));assert err<=2e-6 and select(s,len(obs['pool']),k)[0]==select(old,len(obs['pool']),k)[0]
   rows.append(dict(model=name,policy_id=p['policy_id'],max_feature_error=xe,max_score_error=err,action_identical=True))
(R/'OLD_REPLAY.json').write_text(json.dumps(dict(passed=True,old_scene_id=sid,rows=rows,no_new_data=True,GT_excluded_from_features=True),indent=2),encoding='utf-8')
print('OLD184_SCORE_REPLAY_PASS',rows,flush=True)
