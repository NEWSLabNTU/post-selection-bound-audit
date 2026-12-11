"""Frozen original B policies and paired frozen motion80 donors on new dev only."""
from pathlib import Path
import os,sys,json,hashlib
ROOT=Path(__file__).absolute().parent;DATA=ROOT/'development';PREV=ROOT.parent/'selector_risk_veto_v1';BASE=ROOT.parent/'selector_listwise_v1'
os.environ['CUDA_VISIBLE_DEVICES']=''
sys.path.insert(0,str(PREV/'vendor'));sys.path.insert(0,str(BASE));sys.path.insert(0,str(ROOT/'dev_vendor'))
import numpy as np,torch
from shared_ranker import ranker
from skill_context_selector_v2.motion import load,predict
from cross_backbone.features import build184
from cross_backbone.legacy_core import future_features,cv_predictions
from cross_backbone.common import read,write,save_npz,load_npz,sha
def main():
    torch.set_num_threads(2);torch.use_deterministic_algorithms(True)
    panel=read(BASE/'inputs/panel.json');p=read(DATA/'plan.json');c=read(PREV/'assets/motion_protocol.json');c['model']['vae_weights']=str(PREV/'assets/vae_weights.pt');c['model']['z_stats']=str(PREV/'assets/z_stats.pt')
    assert sha(c['model']['vae_weights'])==c['vae_sha256'] and sha(c['model']['z_stats'])==c['z_stats_sha256'];proof=[];entries={e['scene_id']:e for e in read(DATA/'SF_extraction.json')['entries']};good=[x for x in read(DATA/'WF_extraction.json')['rows'] if x['status']=='passed']
    for f in range(5):
        donor=ROOT/'motion80'/(str(f)+'.pt');meta=read(donor.with_suffix('.json'));assert sha(donor)==meta['sha256'];assert set(meta['contract']['train_ids'])==set(panel['splits'][str(f)]['outer_train']);bundle=load(donor,c,'cpu')
        for r in good:
            sid=r['scene_id'];e=entries[sid];assert sid not in panel['scene_order'] and e['group'] in p['development_groups'] and e['group'] not in p['reserved_confirmation_groups'];sf0=load_npz(DATA/'SF'/e['group']/sid/'inputs.npz');wf0=load_npz(DATA/'WF'/(sid+'.npz'))
            names=['pool','ego','present','history_times','ego_present','skill_eligible'];sf={k:sf0[k] for k in names};wf={k:wf0[k] for k in names}
            assert 'labels' not in sf and 'labels' not in wf;desc=future_features(sf,predict(bundle,sf)).astype(np.float32);wdesc=future_features(wf,cv_predictions(wf));st=r['SF_tokens'];wt=r['native_tokens']
            for j,t in enumerate(wt):
                if t in st:wdesc[j]=desc[st.index(t)]
                else:assert not wf['skill_eligible'][j]
            for model,inputs,dd,k in [('SF',sf,desc,18),('WF',wf,wdesc,19)]:
                x=build184(inputs,dd,k);q=DATA/'features'/model/str(f)/(sid+'.npz');save_npz(q,X=x)
                proof.append(dict(scene_id=sid,group=e['group'],model=model,fold=f,feature_sha256=sha(q),donor_sha256=sha(donor),donor_train_ids=meta['contract']['train_ids'],future_GT_in_features=False))
                for seed in [20261006,20261007,20261008]:
                    source=BASE/'results/refit/B'/model/str(f)/'all'/str(seed);sm=read(source/'complete.json');step=sm['continuous_updates'];pt=source/str(step)/'ranker.pt';state=torch.load(pt,weights_only=True,map_location='cpu');m=ranker();m.load_state_dict(state['state_dict']);m.eval()
                    with torch.inference_mode():score=m(torch.from_numpy(x)).numpy()
                    q=DATA/'B_scores'/model/str(f)/str(seed)/(sid+'.npz');save_npz(q,scores=score)
                    write(q.with_suffix('.json'),dict(scene_id=sid,model=model,fold=f,seed=seed,step=step,checkpoint_sha256=sha(pt),score_sha256=sha(q),training_ids=panel['splits'][str(f)]['outer_train'],new_scene_seen_by_B=False,policy='original_frozen_B80',runtime=torch.__version__))
        print('DEV_FROZEN_FRONTEND_FOLD',f,flush=True)
    write(DATA/'feature_audit.json',dict(passed=True,proof=proof,new_features_added=False,new_scene_seen_by_motion=False,new_confirmation_used=False));print('DEV_B_SCORES_READY',len(good),flush=True)
if __name__=='__main__':main()
