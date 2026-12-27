"""PC interface only. No reader, path, random stream, approval, export or dispatch.
Inputs are already bound by the caller in original action order, one seed and packing.
Pass registered wfledger.scoring.loss_row. Coordinates and corrections in metres.
"""
from math import fsum,isfinite
import numpy as np

ARMS=('C-med','N6','N6_ungated','S','M1','M2')

def ade(x,y):
    return 1000.0*fsum(np.linalg.norm(x-y,axis=-1).tolist())/30

def fde(x,y):
    return float(1000.0*np.linalg.norm(x[29]-y[29]))

def headrooms(top,offered,y):
    base=ade(top[0],y)
    return (max([0.]+[base-ade(x,y) for x in top[1:]]),
            max(0.,base-min(ade(x,y) for x in offered)))

def window(identity,actions,pred,y,correction,arms,scaled_fields,loss_row):
    """One eligible window. arms[name]=(source row, additional step, original arm xy).
    correction and step are subtracted successively. Caller binds gate and step,
    zero on abstention, S uses its selected R or S0. scaled_fields is None for
    no pool or the same 20 signed donor error fields for H and H_nat.
    Return in-memory scalars for the private caller only.
    """
    t,p,w=pred
    k=pred.kept
    n=len(actions)
    if t.shape!=(n,64,30,2) or p.shape!=(n,64) or k.shape!=(n,6) or not np.array_equal(w,p.argmax(axis=1)):
        raise ValueError('MTR packing')
    if set(arms)!=set(ARMS) or np.shape(y)!=(30,2) or np.shape(correction)!=(30,2):
        raise ValueError('window inputs')
    t,y,corr=(np.asarray(v,dtype=np.float64) for v in (t,y,correction))
    q0=int(w[0])
    raw=t[np.arange(n),w]
    r=[j for j,a in enumerate(actions) if a['kind']=='R']
    if 0 in r:raise ValueError('native row')
    rows=[]
    for j,a in enumerate(actions):
        loss,per=loss_row(t[j],p[j],y,w[j],k[j])
        if j in r:
            if w[j]!=q0:loss['native_winner_ade_mm']=per[q0]
            loss['cal_R_top1_mm']=ade(raw[j]-corr,y)
        rows.append(dict(row=j,action=a,losses=loss))
    arm_rows={}
    for arm in ARMS:
        j,step,out=arms[arm]
        if j!=0 and (arm!='S' or j not in r):raise ValueError('arm source')
        if np.shape(step)!=(30,2) or (arm in ('C-med','S') and np.any(step)):
            raise ValueError('arm step')
        moved=t[j]-corr-np.asarray(step,dtype=np.float64)
        if not np.array_equal(moved[w[j]],out):raise ValueError('arm identity')
        loss,_=loss_row(moved,p[j],y,w[j],k[j])
        arm_rows[arm]=dict(row=j,**loss,fde_3s_mm=fde(np.asarray(out,dtype=np.float64),y))
    candidates=raw[[0]+r]
    offered=t[0,k[0]]
    true=headrooms(candidates,offered,y)
    placebo=(None,None)
    if scaled_fields is not None:
        if np.shape(scaled_fields)!=(20,30,2):raise ValueError('donor draws')
        placebo=tuple(float(z) for z in np.mean([headrooms(candidates,offered,raw[0]-ep)
                                                for ep in scaled_fields],axis=0))
    donor=dict(H=(true[0],placebo[0]),H_nat=(true[1],placebo[1]))
    h_fde=max([0.]+[fde(raw[0],y)-fde(raw[j],y) for j in r])
    return dict(identity=identity,actions=rows,S0_top1_sse_m2=fsum(float(v)**2 for v in (raw[0]-y).flat),
                arms=arm_rows,donor_mm=donor,H_fde_mm=h_fde,q0_outside_six=q0 not in k[0])

def donor_totals(windows,metric):
    """Per recording within vehicle-day. No choice between competing denominators."""
    rows=[x['donor_mm'][metric] for x in windows]
    if any(not isfinite(b) or (d is not None and not isfinite(d)) for b,d in rows):
        raise ValueError('nonfinite contribution')
    paired=[(b,d) for b,d in rows if d is not None]
    return dict(all_n=len(rows),pool_n=len(paired),empty_n=len(rows)-len(paired),
                true_all_mm=fsum(b for b,d in rows),true_pool_mm=fsum(b for b,d in paired),
                placebo_pool_mm=fsum(d for b,d in paired))
