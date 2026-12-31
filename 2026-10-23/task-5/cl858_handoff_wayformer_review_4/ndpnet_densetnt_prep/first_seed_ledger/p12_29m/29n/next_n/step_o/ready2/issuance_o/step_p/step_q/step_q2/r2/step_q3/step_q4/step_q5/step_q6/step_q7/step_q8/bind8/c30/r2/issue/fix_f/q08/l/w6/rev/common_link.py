"""PC-only P12 handoff. No site I/O and no official target, fit, or weight solver here."""
from pathlib import Path
from dataclasses import dataclass
import hashlib, sys, math

R4=Path(__file__).resolve().parent.parent/'r4'
def need(ok,why):
    if not ok:raise ValueError(why)
p=R4/'entry_h.py'
need(hashlib.sha256(p.read_bytes()).hexdigest()=='4c347e465f6b10c0ed83c5e3844ad85f1335c1368ad45b2f00b85b83dcff7fdc','entry-source')
sys.path.insert(0,str(R4))
import entry_h as entry
need(Path(entry.__file__).resolve()==p,'entry-origin')
import numpy as np
import blocks_29g as blocks
from shared_target import Window,_fixed
from intake_h import project, shared, TAGS
from meter_h import Meter
import paired_h

WORLDS=('blank','direct','move','both')
@dataclass(frozen=True)
class View:
    cell:str
    name:str
    columns:tuple
    axis:tuple
    pins:tuple

def bind_view(cell,view):
    need(cell.name==view.cell and view.name=='F0' and view.columns==cell.columns,'view')
    need(view.axis==cell.keys and type(view.pins) is tuple and len(view.pins)==len(cell.keys)
         and all(type(p) is str and p for p in view.pins),'axis-pins')

def target_bank(cell,view,world,generate):
    bind_view(cell,view)
    need(world in WORLDS,'world')
    def supplied(c,w):
        name,view_name,world_id,rows=generate(c,view,w)
        need((name,view_name,world_id)==(c.name,view.name,w),'generator-scope')
        return rows
    bank=shared(cell,world,supplied)
    need(tuple(x[1] for x in bank)==view.pins,'anchor')
    return bank

def field(v):
    need(type(v) is np.ndarray and v.dtype==np.float64 and v.shape==(30,2)
         and np.isfinite(v).all(),'plane')
    return _fixed(v)

def mask(m,fold,a,label):
    need(type(m) is dict and m and all(type(k) is str and k and type(b) is bool
                                      for k,b in m.items()),label)
    need(fold!=a or not any(m.values()),label+'-outer')
    return dict(m)

def check_arm(r,b):
    need(type(b) is dict and set(b)==set('rg rs cg10 s10 pg ps cg nh n6 score pick s_on s'.split()),'arm-fields')
    need(all(type(b[k]) is int for k in ('rg','rs','cg10','s10','pick')) and
         b['cg10'] in blocks.GRID and b['s10'] in blocks.GRID,'grid')
    need(all(type(b[k]) is bool for k in ('cg','nh','s_on')),'gates')
    c=dict(b)
    for k in ('pg','ps','n6','s'):c[k]=field(c[k])
    need(c['nh'] or not c['n6'].any(),'n6-closed')
    ps=c['ps']
    scores=np.hypot(*ps.T).mean()-np.hypot(*(ps-r.delta).transpose(2,0,1)).mean(1)
    k=int(scores.argmax())
    need(k==c['pick'] and float(scores[k])==c['score'],'pick-score')
    need(np.array_equal(c['s'],r.delta[k] if c['s_on'] else np.zeros_like(ps)),'executed')
    return c

@dataclass(frozen=True)
class Outer:
    seed:int
    a:int
    windows:tuple
    speed:tuple
    train:tuple
    utility:tuple
    arms:tuple
    live:tuple

    def training(self,name,f):
        need(type(f) is int and 0<=f<5,'recipient')
        return tuple(i for i,r in enumerate(self.windows) if self.train[i][name] and r.fold!=f)

    def selection(self,name):
        return tuple(i for i,m in enumerate(self.utility) if m[name])

    @property
    def held(self):
        return tuple(i for i in self.live if self.windows[i].fold==self.a)

    @property
    def weight_fit(self):
        return tuple(i for i in self.live if self.windows[i].fold!=self.a)

def align(cell,bank,fit):
    """Inspect calibration-only packets independently. Nothing missing is filled."""
    stream=iter(fit(cell,bank))
    for j,tag in enumerate(TAGS):
        for a in range(5):
            part=next(stream,None)
            need(type(part) is tuple and len(part)==3 and type(part[1]) is int and
                 part[:2]==(tag,a),'packet-order')
            rows=part[2]
            need(type(rows) is tuple and len(rows)==len(cell.keys),'full-axis')
            windows=[]; speeds=[]; trains=[]; utilities=[]; arms=[]
            for r,src,(key,pin,y) in zip(rows,cell.records[j],bank):
                need(type(r) is dict and set(r)==set('key fold anchor target cal speed train utility arms'.split()),'fit-fields')
                need(type(r['fold']) is int and (r['key'],r['fold'],r['anchor'])==(key,src.fold,pin),'fit-order')
                need(r['target'] is y and not y.flags.writeable,'target-ref')
                cal=field(r['cal'])
                u=field(y-cal)
                windows.append(Window(key,src.fold,pin,y,cal,u,src.actions,src.delta))
                need(type(r['speed']) is int and 0<=r['speed']<10,'speed')
                speeds.append(r['speed'])
                trains.append(mask(r['train'],src.fold,a,'train'))
                utilities.append(mask(r['utility'],src.fold,a,'utility'))
                need(trains[0].keys()==trains[-1].keys() and utilities[0].keys()==utilities[-1].keys(),'mask-columns')
                b=r['arms']
                need(src.positions or b is None,'empty-winner')
                arms.append(None if b is None else check_arm(src,b))
            yield Outer(j,a,tuple(windows),tuple(speeds),tuple(trains),tuple(utilities),tuple(arms),cell.live)
    need(next(stream,object_sentinel) is object_sentinel,'extra-fold')

object_sentinel=object()

@dataclass(frozen=True)
class Weights:
    """Coefficients from the outer fit, by speed group. Gx,Gy,N6 and optional added arm."""
    B:tuple
    V:tuple
    W:tuple
    J:tuple

@dataclass(frozen=True)
class Extra:
    D:np.ndarray
    T:np.ndarray
    student:np.ndarray

def weighted(w,fields):
    need(type(w) is tuple and len(w)==len(fields) and
         all(isinstance(t,(int,float,np.floating)) and math.isfinite(t) and t>=0. for t in w),'weights')
    return sum(x*t for x,t in zip(fields,w))

def loss(x):
    return float(np.hypot(*x.T).mean())

def combine_one(b,i,weights,extra):
    w=b.windows[i]; h=b.arms[i]
    cg=h['pg'] if h['cg'] else np.zeros_like(w.u)
    common=(blocks.split(cg[None],0)[0],blocks.split(cg[None],1)[0],h['n6'])
    d,t,q=map(field,(extra.D,extra.T,extra.student))
    B=weighted(weights.B,common)
    V=weighted(weights.V,common+(h['s'],))
    W=weighted(weights.W,common+(d,))
    J=weighted(weights.J,common+(q,))
    direct=weighted(weights.V[:3],common)
    alpha=weights.V[3]
    F=direct+alpha*q
    row=blocks.Row(b.seed,w.key,w.fold,b.speed[i],h['cg'],h['nh'],h['rg'],h['rs'],
                   h['cg10'],h['s10'],h['pg'],h['ps'],float(h['score']),h['pick'],
                   h['s_on'],h['s'],h['n6'],B,direct,alpha,W,d,t,w.u)
    six=tuple(loss(w.u-p) for p in (B,V,J,F))+(float(np.mean(h['s']**2)),float(np.mean((h['s']-q)**2)))
    return row,w,six

def assemble(cell,bank,fit,combiner):
    """combiner(cell, outer) -> (mapping of low/high weights, held index -> Extra).
    Each outer model must supply fresh held-out estimates. No pooled/cached fold.
    """
    records=[{} for _ in TAGS]
    for b in align(cell,bank,fit):
        need(all(b.arms[i] is not None for i in b.live),'missing-arms')
        ws,ext=combiner(cell,b)
        need(set(ext)==set(b.held),'held-support')
        for i in b.held:
            group='low' if b.speed[i]<3 else 'high'
            need(group in ws,'missing-weights')
            records[b.seed][i]=combine_one(b,i,ws[group],ext[i])
    need(all(set(d)==set(cell.live) for d in records),'support')
    rows=tuple(d[i][0] for d in records for i in cell.live)
    links=tuple(tuple(d[i][1] for i in cell.live) for d in records)
    errors=np.array([[d[i][2] for i in cell.live] for d in records])
    entry.bind(cell,bank,rows,links)
    return rows,links,errors,entry.groups(rows,errors)

def original_draws(cell,rows):
    """Only the connection point. Not called by the PC handoff tests."""
    return paired_h.paired(cell,rows,paired_h.schedule(len(cell.keys)))

def four(read_cell,view,generate,fit,combiner,downstream,report):
    """One cell per invocation. Fresh report per job. Fail closed, no partial aggregate."""
    need(type(report) is dict and not report,'new-report')
    meter=Meter()
    result={}
    try:
        with meter.measure(report):
            with meter.stage('read'):
                cell=project(read_cell())
                bind_view(cell,view)
            for world in WORLDS:
                with meter.stage(world+'/generate'):
                    bank=target_bank(cell,view,world,generate)
                with meter.stage(world+'/fit'):
                    rows,links,errors,groups=assemble(cell,bank,fit,combiner)
                with meter.stage(world+'/downstream'):
                    output=downstream(cell,rows)
                result[world]=(groups,output)
        return result
    except Exception as e:
        report['failure_class']=type(e).__name__
        raise
