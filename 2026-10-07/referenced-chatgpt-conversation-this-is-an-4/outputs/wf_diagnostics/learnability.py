"""Reload unchanged formal checkpoints: train vs OOF, zero retraining/calibration."""
import argparse
import sys
from pathlib import Path
import numpy as np
import torch

sys.path.insert(0,'/root/autodl-tmp/cross_backbone_validation_v2')
from cross_backbone.common import config,read,write,write_csv,save_npz,sha,verify_commit
from cross_backbone.panel import panel
from cross_backbone.frontend import feature
from cross_backbone.gains import verified_gain
from cross_backbone.train import ranker
from metrics import scene_metrics,summarize,EPS

def main():
    a=argparse.ArgumentParser();a.add_argument('--out',required=True);args=a.parse_args()
    root=Path(args.out);root.mkdir(parents=True,exist_ok=True)
    c=config('/root/autodl-tmp/cross_backbone_validation_v2/config.server.json');p=panel(c)
    torch.set_num_threads(4);torch.use_deterministic_algorithms(True)
    all_rows=[];fold_rows=[];bins=[];inventory=[]
    for name in ('WF','SF'):
        gains={sid:verified_gain(c,name,sid)['D'].ravel() for sid in p['scene_order']}
        for seed in c['training']['seeds']:
            for fold in range(5):
                folder=Path(c['run_root'])/'training'/name/str(seed)/str(fold)
                commit=read(folder/'complete.json');verify_commit(folder/'complete.json',commit['contract'])
                m=ranker();m.load_state_dict(torch.load(folder/'ranker.pt',map_location='cpu',weights_only=True)['state_dict']);m.eval()
                assert next(m.parameters()).device.type=='cpu'
                scores={};fold_metrics=[]
                for part,key in [('train','outer_train'),('test','outer_test')]:
                    for sid in p['splits'][str(fold)][key]:
                        x=feature(c,name,fold,part,sid)
                        with torch.inference_mode():s=m(torch.from_numpy(x)).numpy()
                        if part=='test':
                            with np.load(folder/'scores'/(sid+'.npz')) as original:assert np.array_equal(s,original['scores'])
                        path=root/'scores'/name/str(seed)/str(fold)/part/(sid+'.npz')
                        save_npz(path,scores=s)
                        r=dict(model=name,seed=seed,fold=fold,part=part,scene_id=sid,**scene_metrics(s,gains[sid]))
                        all_rows.append(r);fold_metrics.append(r);scores[(part,sid)]=s
                    fold_rows.append(dict(model=name,seed=seed,fold=fold,part=part,**summarize([r for r in fold_metrics if r['part']==part])))
                # Quantile cuts ONLY from this checkpoint's training actions. Test labels never set cuts.
                train_scores=np.concatenate([scores[('train',sid)] for sid in p['splits'][str(fold)]['outer_train']])
                cuts=np.quantile(train_scores,np.arange(1,10)/10)
                write(root/'bins'/name/str(seed)/(str(fold)+'.json'),dict(cuts=cuts,source='training_scores_only',ranker_sha256=sha(folder/'ranker.pt')))
                for part,key in [('train','outer_train'),('test','outer_test')]:
                    all_s=[];all_d=[];all_b=[]
                    for sid in p['splits'][str(fold)][key]:
                        s=scores[(part,sid)];d=gains[sid];b=np.searchsorted(cuts,s,side='right')
                        all_s.append(s);all_d.append(d);all_b.append(b)
                    ss=np.concatenate(all_s);dd=np.concatenate(all_d);bb=np.concatenate(all_b)
                    for bin_id in range(10):
                        mask=bb==bin_id
                        bins.append(dict(model=name,seed=seed,fold=fold,part=part,bin=bin_id,count=int(mask.sum()),
                            score_mean=float(ss[mask].mean()) if mask.any() else None,
                            gain_mean=float(dd[mask].mean()) if mask.any() else None,
                            beneficial_rate=float((dd[mask]>EPS).mean()) if mask.any() else None,
                            harmful_rate=float((dd[mask]<-EPS).mean()) if mask.any() else None,
                            large_negative_rate=float((dd[mask]<-.1).mean()) if mask.any() else None))
                inventory.append(dict(model=name,seed=seed,fold=fold,ranker_sha256=sha(folder/'ranker.pt'),OOF_scores_exact=True,train_scenes=80,test_scenes=20))
                write_csv(root/'learnability_per_scene.csv',all_rows)
                print(name,seed,fold,'train/test complete',flush=True)
    write_csv(root/'learnability_per_fold_seed.csv',fold_rows);write_csv(root/'score_deciles_per_fold_seed.csv',bins)
    summary={name:{part:summarize([r for r in all_rows if r['model']==name and r['part']==part]) for part in ('train','test')} for name in ('WF','SF')}
    write(root/'learnability_summary.json',dict(models=summary,formal_contract=p['contract'],inventory=inventory,
        model_changed=False,training_updates=0,scorer_device='cpu',quantile_cuts='each_checkpoint_train_only',
        labels='beneficial iff D>1e-5; active supplement excludes abs(D)<=1e-5',
        rank_metric='all unordered action pairs with abs(delta_D)>1e-5, score ties half credit',
        ndcg='ceil(10% actions), linear max(D,0), expected DCG under score ties',
        oracle_rank='mean score midrank across epsilon-tied positive oracle actions; percentile0=best,100=worst',
        interpretation='Train uses original inner-crossfit features; OOF uses original outer-test features; descriptive repeated checkpoints, no independent 1500-scene claim'))
    print('LEARNABILITY_COMPLETE',flush=True)

if __name__=='__main__':main()
