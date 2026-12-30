"""Synthetic pre-join actions in metres. No development fit or authority resolver."""
from dataclasses import dataclass
from math import fsum,hypot,isfinite
from core_n import np,need,j,ERROR,physical

CG='CG(F0)'
GS='CG_S'

def path(x):
    need(isinstance(x,np.ndarray) and x.shape==(30,2) and x.dtype==np.float64
         and np.isfinite(x).all(),'path')
    return np.frombuffer(x.tobytes(order='C'),dtype=np.float64).reshape(30,2)

def length(v):
    return fsum(hypot(x,y) for x,y in path(v))/30.

@dataclass(frozen=True)
class Model:
    # Binding to a mock fitted model. Legacy order and utility supplied by a test adapter.
    ridge:str
    scale:float
    threshold:float
    kappa:int
    legacy_rank:int
    def __post_init__(self):
        need(self.ridge.startswith('SYNTH-') and self.kappa in (0,1) and self.legacy_rank>=0
             and all(isfinite(x) for x in (self.scale,self.threshold)),'model')

def pick(cells,tolerance,*,zero_only=False):
    need(isfinite(tolerance) and tolerance>=0,'tolerance')
    line=[(m,float(x)) for m,x in cells if not zero_only or m.kappa==0]
    need(line and len({(m.legacy_rank,m.kappa) for m,_ in line})==len(line)
         and all(isfinite(x) for _,x in line),'candidates')
    best=max(x for _,x in line)
    return min((m for m,x in line if best-x<=tolerance),key=lambda m:(m.kappa,m.legacy_rank))

def prior(model,residual):
    return path(-model.scale*path(residual))

@dataclass(frozen=True,eq=False)
class Decision:
    tag:str
    model:Model
    wid:str
    acted:bool
    row:int
    key:object
    score:float
    value:np.ndarray
    shift:np.ndarray

def decision(tag,model,wid,P,C,score,allowed,delta,row=0,key=None):
    act=bool(allowed and score>model.threshold)
    out=path(path(C)+path(delta)) if act else path(C)
    return Decision(tag,model,wid,act,row if act else 0,key if act else None,float(score),
                    out,path(path(P)-(C if act and row else out)))

def cg(tag,model,wid,P,C,residual,allowed):
    need(tag in (CG,GS) and model.kappa==0,'cg')
    p=prior(model,residual)
    return decision(tag,model,wid,P,C,length(p),allowed,p)

def same_output(x,y):
    return (x.wid,x.acted,x.row,x.key,x.score.hex(),x.value.tobytes(),x.shift.tobytes())==(
        y.wid,y.acted,y.row,y.key,y.score.hex(),y.value.tobytes(),y.shift.tobytes())

def verify_shared(x,model,P,C,e,allowed,s_acted):
    need(x.model==model and x.tag==GS and same_output(x,cg(GS,model,x.wid,P,C,e,allowed)),
         'S binding')
    need(not s_acted or x.acted,'S implication')

def freeze(wid,P,C,e_by_ridge,allowed,s_model,s_acted,cells,tolerance,*,omit=False):
    need(wid and type(omit) is bool,'policy')
    if cells is None and not omit:raise ValueError('owner pending')
    e=e_by_ridge[s_model.ridge]
    result={GS:cg(GS,s_model,wid,P,C,e,allowed)}
    verify_shared(result[GS],s_model,P,C,e,allowed,s_acted)
    if cells is not None:
        fitted=pick(cells,tolerance,zero_only=True)
        result[CG]=cg(CG,fitted,wid,P,C,e_by_ridge[fitted.ridge],allowed)
    return result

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
