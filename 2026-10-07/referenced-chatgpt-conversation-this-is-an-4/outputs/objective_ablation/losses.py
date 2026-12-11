"""Four predeclared objectives; only gain-based loss weights change."""
import numpy as np
import torch
import torch.nn.functional as F

def action_weights(gain,kind,scale=.1):
    if kind=='magnitude_BCE':return 1+gain.abs()/scale
    if kind=='tail_combined':return 1+torch.relu(-gain/scale).square()
    return torch.ones_like(gain)

def pair_weights(ga,gb,kind,scale=.1):
    if kind=='magnitude_RankNet':return 1+(ga-gb).abs()/scale
    if kind=='tail_combined':return 1+torch.relu(-ga/scale).square()+torch.relu(-gb/scale).square()
    return torch.ones_like(ga)

def objective(model,x,gain,rng,kind,pairs=512,eps=1e-5,scale=.1):
    assert kind in ('baseline','magnitude_BCE','magnitude_RankNet','tail_combined')
    score=model(x);valid=gain.abs()>eps
    if valid.any():
        if kind in ('magnitude_BCE','tail_combined'):
            raw=F.binary_cross_entropy_with_logits(score[valid],(gain[valid]>0).float(),reduction='none')
            w=action_weights(gain[valid],kind,scale);bce=(raw*w).sum()/w.sum()
        else:
            # Preserve original mean-reduction backward arithmetic. Calling
            # reduction='none' then mean() changes float32 gradient order.
            bce=F.binary_cross_entropy_with_logits(score[valid],(gain[valid]>0).float())
    else:bce=score.sum()*0
    n=len(gain)
    if n:
        ia=torch.from_numpy(rng.integers(0,n,size=pairs)).long().to(gain.device)
        ib=torch.from_numpy(rng.integers(0,n,size=pairs)).long().to(gain.device)
        delta=gain[ia]-gain[ib];keep=delta.abs()>eps
        if keep.any():
            raw=F.softplus(-torch.sign(delta[keep])*(score[ia[keep]]-score[ib[keep]]))
            if kind in ('magnitude_RankNet','tail_combined'):
                w=pair_weights(gain[ia[keep]],gain[ib[keep]],kind,scale);rank=(raw*w).sum()/w.sum()
            else:rank=raw.mean()
        else:rank=score.sum()*0
    else:rank=score.sum()*0
    return 2*bce+rank

def tail_recall(score,gain,threshold):
    mask=np.asarray(gain)<-threshold
    return dict(count=int(mask.sum()),suppressed=int((np.asarray(score)[mask]<=0).sum()),
                recall=float((np.asarray(score)[mask]<=0).mean()) if mask.any() else None)
