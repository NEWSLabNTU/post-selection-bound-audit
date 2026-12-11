"""Pure, label-independent within-scene action weighting."""
import numpy as np
import hashlib,json,math
def distribution(n,arm,score,model,fold,ids,sid,seed,fraction=.1,mix=.5):
    if n==0:return np.empty(0,np.float32),np.empty(0,np.int64)
    assert score.shape==(n,) and np.isfinite(score).all()
    if arm=='R0':return np.full(n,1/n,np.float32),np.arange(n)
    size=max(1,int(math.ceil(fraction*n)))
    if arm=='R1':selected=np.argsort(-score,kind='stable')[:size]
    else:
        assert arm=='R-sham'
        key=json.dumps([model,fold,sorted(ids),sid,seed,'sham-v1'],separators=(',',':')).encode()
        rng=np.random.default_rng(int.from_bytes(hashlib.sha256(key).digest()[:8],'little'))
        selected=np.sort(rng.choice(n,size,replace=False))
    q=np.full(n,(1-mix)/n,np.float64);q[selected]+=mix/size
    assert len(set(selected))==size and np.isclose(q.sum(),1.) and (q>0).all()
    return q.astype(np.float32),selected.astype(np.int64)
