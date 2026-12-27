"""Draft for review of NDPNet K6 summaries only. Never grants a pass or starts a job."""
from math import isfinite
from itertools import product
def need(ok):
    if not ok:raise ValueError('unusable evidence')
def finite(x):
    need(type(x) in (int,float) and isfinite(x))
    return x
def recovery(u,w0,v,vref,B):
    # V here is the K6 target contrast, not the bitwise V of the noise protocol.
    u,w0,v,vref,B=map(finite,(u,w0,v,vref,B))
    return (u>B and u-w0>0 and v>max(0,vref)),u-w0

def cell(background,observed):
    """Keys are dose indices 1..4 and calibration draw 1..3. No imputation.
    Each observation has U,V,V_ref,L, actual support and passing set certificates.
    Compute the fixed upper-closed recovery frontier. M is never used as a gate.
    """
    need(set(background)==set(range(1,20)))
    B=max(abs(finite(x)) for x in background.values())
    def one(d,j):
        z=observed[d,j]
        need(z['support_verified'] is True and z['same_pairing'] is True)
        need(z['valid_all_folds'] is True and z['passes_usable'] is True)
        return recovery(z['U'],background[j],z['V'],z['V_ref'],B)
    first=[one(d,1)[0] for d in range(1,5)]
    if not any(first) or first!=sorted(first):return {'B':B,'status':'no stable frontier'}
    k=1+first.index(True)
    for d in range(max(1,k-1),5):
        for j in range(1,4):
            if one(d,j)[0]!=(d>=k):return {'B':B,'status':'mixed'}
    lengths=[finite(observed[k,j]['L']) for j in range(1,4)]
    need(min(lengths)>0 and len(set(lengths))==1)
    return {'B':B,'k':k,'L':lengths[0],'M_descriptive_only':min(one(k,j)[1] for j in range(1,4)),
            'status':'calibration pattern only'}

def anchors(null,planted,broken,k,reference):
    """Prospective, not adjudicated. Residual sample is a paired INCREMENT.
    Report effect of any ineffective shuffle. No formal inference or chosen threshold.
    """
    need(set(planted)==set(broken)=={'P1a','P1b','P2'})
    need(set(null)=={'W4','W2'})
    ans={}
    for key,idx,contrast in [('P1a',2,'W4'),('P1b',4,'W4'),('P2',4,'W2')]:
        a,b=planted[key],broken[key]
        baseline=finite(null[contrast])
        B=reference[contrast]
        ok,I=recovery(a['U'],baseline,a['V'],a['V_ref'],B)
        still,J=recovery(b['U'],baseline,b['V'],b['V_ref'],B)
        ans[key]=dict(level_ok=abs(baseline)<=B,expected_on_grid=idx>=k[contrast],
            detected=ok,I=I,break_residual=J,break_detected=still,
            moved=b['moved'],changed_vectors=b['changed_vectors'],
            actual_swap=a['actual_swap'] if key=='P2' else None)
    ans['increasing']=ans['P1b']['I']>ans['P1a']['I']
    return ans

def completeness(cells,faults):
    need(set(cells)==set(product(('W4','W2'),('F0-29','F0-36-weight6'),('06','07','08','pooled'))))
    need(set(faults)==set(range(1,11)))
    need(all(item['baseline_accepted'] and item['fault_detected'] and item['same_reader']
             and item['evidence_bound'] for item in faults.values()))
    return 'inventory only'
