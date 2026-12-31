"""Frozen CG names and the optional paired-action metric."""
from core_n import np,need,j,ERROR,physical

CG='CG(F0)'
GS='CG_S'

def metric(d,meta,pred,y,formal):
    need(d.wid==meta['window_id'] and (d.row==0 or d.row in j.replacements(meta))
         and physical(meta,d.row)==d.key,'frozen action')
    t,p,q=pred
    top=int(q[d.row])
    moved=t[d.row].astype(np.float64)-d.shift
    if formal:
        if d.row:
            need(moved[top].tobytes()==d.value.tobytes(),'selected row')
        else:
            moved[top]=d.value
    loss,_=j.scoring.loss_row(moved,p[d.row],y,top,pred.kept[d.row])
    loss['top1_endpoint_3s_mm']=j.j2.endpoint(moved[top],y)
    return dict(key=d.key,acted=d.acted,**{k:loss[k] for k in ERROR})
