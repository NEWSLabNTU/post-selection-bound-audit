"""Descriptive, scene-level learnability metrics; no model fitting."""
import numpy as np
from scipy.stats import rankdata, spearmanr

EPS=1e-5

def auc(score, target):
    score=np.asarray(score); target=np.asarray(target,bool)
    p=int(target.sum()); n=len(target)-p
    if not p or not n:return None
    return float((rankdata(score)[target].sum()-p*(p+1)/2)/(p*n))

def ndcg(score, gain):
    """Linear positive-gain relevance; expected DCG for tied scores, cutoff ceil10%."""
    score=np.asarray(score);rel=np.maximum(gain,0);n=len(score);k=max(1,int(np.ceil(n*.1)))
    order=np.argsort(-score,kind='stable');expected=rel[order].copy()
    values=score[order]
    boundaries=np.r_[0,np.flatnonzero(values[1:]!=values[:-1])+1,n]
    for lo,hi in zip(boundaries[:-1],boundaries[1:]):expected[lo:hi]=expected[lo:hi].mean()
    discount=1/np.log2(np.arange(k)+2);ideal=np.sort(rel)[::-1][:k]@discount
    return float(expected[:k]@discount/ideal) if ideal>0 else None

def scene_metrics(score,gain):
    score=np.asarray(score,dtype=np.float64);gain=np.asarray(gain,dtype=np.float64)
    assert score.shape==gain.shape and np.isfinite(score).all()
    if not len(score):
        return dict(actions=0,beneficial_rate=None,AUC=None,accuracy=None,active_AUC=None,
            active_accuracy=None,majority_accuracy=None,TPR=None,TNR=None,predicted_positive_rate=None,
            pairwise_accuracy=None,valid_pairs=0,NDCG10pct=None,spearman=None,oracle_rank=None,
            oracle_percentile_rank_lower_is_better=None,selected_U=0.,selected_harmful=False,
            selected_beneficial=False,selected_large_negative=False,selected_index=None,max_score=None)
    y=gain>EPS;pred=score>0
    ia,ib=np.triu_indices(len(score),k=1);delta=gain[ia]-gain[ib];valid=np.abs(delta)>EPS
    direction=np.sign(score[ia[valid]]-score[ib[valid]])*np.sign(delta[valid])
    pair=float(np.mean((direction>0)+.5*(direction==0))) if len(direction) else None
    sp=float(spearmanr(score,gain).statistic) if np.ptp(score)>0 and np.ptp(gain)>0 else None
    if gain.max()>EPS:
        oracle=gain>=gain.max()-EPS
        rank=rankdata(-score,method='average')[oracle].mean()
        percentile=float(100*(rank-1)/(len(score)-1)) if len(score)>1 else 0.
    else:rank=None;percentile=None
    active=np.abs(gain)>EPS
    selected=int(score.argmax()) if score.max()>0 else None
    return dict(actions=len(score),beneficial_rate=float(y.mean()),
        AUC=auc(score,y),accuracy=float((pred==y).mean()),
        active_AUC=auc(score[active],y[active]) if active.any() else None,
        active_accuracy=float((pred[active]==y[active]).mean()) if active.any() else None,
        majority_accuracy=float(max(y.mean(),1-y.mean())),
        TPR=float(pred[y].mean()) if y.any() else None,
        TNR=float((~pred[~y]).mean()) if (~y).any() else None,
        predicted_positive_rate=float(pred.mean()),pairwise_accuracy=pair,valid_pairs=int(valid.sum()),
        NDCG10pct=ndcg(score,gain),spearman=sp,oracle_rank=rank,
        oracle_percentile_rank_lower_is_better=percentile,
        selected_U=0. if selected is None else float(gain[selected]),
        selected_harmful=False if selected is None else bool(gain[selected]<-EPS),
        selected_beneficial=False if selected is None else bool(gain[selected]>EPS),
        selected_large_negative=False if selected is None else bool(gain[selected]<-.1),
        selected_index=selected,max_score=float(score.max()))

def summarize(rows):
    out=dict(observations=len(rows),unique_scenes=len({r['scene_id'] for r in rows}))
    keys=['AUC','accuracy','active_AUC','active_accuracy','majority_accuracy','TPR','TNR',
          'predicted_positive_rate','pairwise_accuracy','NDCG10pct','spearman',
          'oracle_percentile_rank_lower_is_better','selected_U','selected_harmful',
          'selected_beneficial','selected_large_negative','beneficial_rate']
    for k in keys:
        values=[r[k] for r in rows if r[k] is not None]
        out[k]=float(np.mean(values)) if values else None
        out[k+'_defined']=len(values)
    return out
