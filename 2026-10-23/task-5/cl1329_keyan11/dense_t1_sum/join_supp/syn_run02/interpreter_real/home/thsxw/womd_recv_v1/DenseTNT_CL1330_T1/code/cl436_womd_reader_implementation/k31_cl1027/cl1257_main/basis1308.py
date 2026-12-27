"""CL1060 R3. In-memory addendum to joint(). Compute only on its aligned main scenes.
Do not merge sensitivity columns or export the private fields via disclosure().
"""
import numpy as np
import math
from dual1308 import second,same,need,vector

def compute(products,existing,M,view,draws):
    names=['C_eval','W4','N6','W2','W1','S']
    has=[p['W3_status']=='available' for p in products]
    need(len(products) in (1,2,3) and M.shape==(20000,len(products[0]['scenes'])))
    if all(has):names+=['W3','C_eval_minus_C_train']
    raw=[];direct=[]
    for p,ready in zip(products,has):
        rows=p['scenes'];n=len(rows)
        need(n==M.shape[1] and n>4)
        # Only the registered 29-column view is designated as primary in R3.
        a=[r[view] for r in rows]
        need(all((r['W3'] is not None)==ready for r in a))
        b,n6,s,w4,w2,w1=(vector([r[k] for r in a],n) for k in ('C_eval','N6','S','W4','W2','W1'))
        t=[b,w4,b+w4,w2,w1,b+w1]
        v=[b,n6-b,n6,s-n6,s-b,s]
        same(w1,w4+w2,1e-9)
        same(s,b+w4+w2,1e-9)
        if all(has):
            train=vector([r['W3'] for r in a],n)
            t.extend([train,b-train])
            v.extend([train,np.subtract(b,train)])
        xx=np.column_stack(t);yy=np.column_stack(v)
        same(xx,yy,1e-9)
        raw.append(xx);direct.append(yy)
    means=np.mean(raw,axis=0)
    # Recompute from directly stored arm gains with counts of sampled scenarios.
    ref=second(sum(direct)/len(products),M)
    current=existing[view]
    answer={}
    for i,k in enumerate(names):
        if k=='C_eval_minus_C_train':
            x=means[:,i]
            ci,bad=draws.strict_band(draws.mean_draws(draws.Draws(M),x,len(M))[0],'A95')
            result=dict(point=float(x.mean()),A95=ci,undefined=int(bad))
        else:
            result=current[k]
        if not result['undefined'] and result['A95'] is not None:
            same(vector([result['point'],*result['A95']],3),ref[i],1e-9)
        else:
            need(result['undefined'] and result['A95'] is None)
        answer[k]=result.copy()
    if not all(has):
        answer['W3']=answer['C_eval_minus_C_train']=None
    return answer

def combine(products,summary,M,view,draws):
    need(tuple(p['seed'] for p in products)==tuple(summary['passing']))
    per={p['seed']:compute([p],summary['per_seed'][str(p['seed'])]['views'],M,view,draws) for p in products}
    joint=compute(products,summary['views'],M,view,draws) if len(products)>=2 else None
    return dict(per=per,joint=joint)
