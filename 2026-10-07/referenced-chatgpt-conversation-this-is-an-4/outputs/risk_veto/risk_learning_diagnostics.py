"""Separate all-action fitting from selected-Top1 risk generalization."""
from common import *
from scipy.special import expit
def weighted_auc(y,score,w):
    p=w[y].sum();n=w[~y].sum()
    if p==0 or n==0:return None
    order=np.argsort(score,kind='stable');y=y[order];score=score[order];w=w[order]
    starts=np.r_[0,np.flatnonzero(np.diff(score)!=0)+1];pos=np.add.reduceat(w*y,starts);neg=np.add.reduceat(w*(~y),starts)
    return float(np.sum(pos*(np.cumsum(neg)-neg+.5*neg))/(p*n))
def main():
    out=[];macro=[]
    for model in PLAN['models']:
        for part in ['train','OOF']:
            yy=[];vv=[];ww=[];scenes=set();positive_scenes=set();positives=0
            for f in range(5):
                ids=PANEL['splits'][str(f)]['outer_train' if part=='train' else 'outer_test']
                for seed in PLAN['seeds']:
                    root=RESULT/'outer/risk'/model/str(f)/str(seed);step=read(RESULT/'checkpoint_choices.json')['outer_risk_steps'][model][str(f)]
                    sy=[];sv=[];sw=[]
                    for sid in ids:
                        scores=npz(root/str(step)/('train' if part=='train' else 'val')/(sid+'.npz'))['scores'];d=gain(model,sid);assert len(scores)==len(d)
                        if not len(d):continue
                        y=d<-.5;v=expit(scores);w=np.full(len(y),1./len(y));sy.append(y);sv.append(v);sw.append(w);scenes.add(sid)
                        positives+=int(y.sum())
                        if y.any():positive_scenes.add(sid)
                    y=np.concatenate(sy);v=np.concatenate(sv);w=np.concatenate(sw)
                    yy.append(y);vv.append(v);ww.append(w)
                    macro.append(dict(model=model,part=part,fold=f,seed=seed,scene_equal_AUC=weighted_auc(y,v,w),cat_recall_0p5=float((w[y]*(v[y]>.5)).sum()/w[y].sum()) if y.any() else None))
            y=np.concatenate(yy);v=np.concatenate(vv);w=np.concatenate(ww)
            out.append(dict(model=model,part=part,action_model_observations=len(y),cat_action_model_observations=positives,unique_scenes=len(scenes),unique_cat_scenes=len(positive_scenes),pooled_scene_equal_AUC=weighted_auc(y,v,w),mean_fold_seed_AUC=float(np.mean([r['scene_equal_AUC'] for r in macro if r['model']==model and r['part']==part and r['scene_equal_AUC'] is not None])),cat_recall_0p5=float((w[y]*(v[y]>.5)).sum()/w[y].sum()) if y.any() else None,mean_predicted_cat_score=float(np.average(v[y],weights=w[y])) if y.any() else None))
    write(RESULT/'tables/risk_learning_diagnostics.json',dict(summary=out,per_fold_seed=macro,classification_0p5_is_diagnostic_not_deployment_threshold=True,scene_equal_weights=True))
    with (ROOT/'实验结果.md').open('a',encoding='utf-8') as h:
        h.write('\n## 全部合法action的risk train→OOF诊断\n\n')
        for r in out:h.write(f"- {r['model']} {r['part']}: scene-equal pooled AUC={r['pooled_scene_equal_AUC']}, fold/seed mean AUC={r['mean_fold_seed_AUC']}, 0.5分类阈值cat recall={r['cat_recall_0p5']}, 独立危险scenes={r['unique_cat_scenes']}。\n")
        h.write('\n0.5仅为分类诊断cutoff，不是部署risk阈值；sigmoid未作概率保证。Train的action–model观测重复跨fold/seed，不能当额外独立scene。全action可学与B Top1危险识别必须分别判断。\n')
    print('RISK_LEARNING_DIAGNOSTICS_COMPLETE',flush=True)
if __name__=='__main__':main()
