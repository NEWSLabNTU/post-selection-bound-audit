"""P12 F0-29, PC-only in-memory consumer. No real reader or teacher entry point."""
from pathlib import Path
from hashlib import sha256
from types import SimpleNamespace as NS
import sys
import os

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
I = ROOT / 'cl1329_keyan11/primary_29a/p12_29h/link_h/29i'
J = I / '29j'
N = ROOT / 'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m'
R = ROOT / 'cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main'
S = I / 'next/supervisor'
PINS = {
 N/'ndp_m.py':'16480e6dcec13cbf5f716c399af717bc849b70c280cc03f18335716bf67ee6d3',
 R/'primitives.py':'dc1d4e3e00c6c16630af6f109266d9063ad707f03efe3262d1db48801ecf7bbb',
 R/'r9_input.py':'421a4f0aa5c289ec986d30042499175318fc477be4772bec3e84834495271fdb',
 J/'packet_j.py':'b4cfdab1e87efa9a0a2a5660a09a1fa90a948f59f5c613abe5d5fdab8222b118',
 J/'training_j.py':'3eaf56ed1680941c133bfb099ef8bfdd9d28024adf0e58e3cbc7420d513c8c2a',
 S/'supervise_p12_open.py':'ffb673753e165ff0bacdc94da8a86639b78a5d17d72c34658bff0145a196f15e',
 I/'next/measured_next.py':'7a45a3648521b730144c7e34d033c751d035d11c691cf693b4dee809a56dfb98',
}
def need(x,s):
    if not x: raise ValueError(s)

for path,h in PINS.items():
    need(sha256(path.read_bytes()).hexdigest()==h,'source-'+path.name)
sys.path[:0]=[str(d) for d in (S,N,R,J,I)]
import supervise_p12_open as control
import ndp_m as ndp
import packet_j as packet
import intake_h
import numpy as np
from shared_target import _fixed
for path in PINS:
    need(Path(sys.modules[path.stem].__file__).resolve()==path,'origin-'+path.name)
w=ndp.w
link=w.link
need(packet.link is link is control.meter.link,'common')
NAMES=('NDPNet','DenseTNT')

def prepare(proj,view,name):
    """Accept already isolated, pre-bound projections only. No model renaming."""
    cell=proj.cell
    need(name in NAMES and cell.name==name==view.cell,'cell')
    need(type(view) is link.View and proj.view==view and view.name=='F0-29'
         and view.columns==cell.columns==ndp.COLUMNS,'view')
    need(type(cell) is intake_h.Cell and view.axis==cell.keys and len(cell.keys)==len(set(cell.keys))
         and len(set(view.pins))==len(view.pins)==len(cell.keys)
         and all(type(x) is str and x for x in view.pins),'axis')
    need(len(cell.records)==3 and all(len(group)==len(cell.keys) for group in cell.records),'three')
    for group in cell.records:
        for i,r in enumerate(group):
            f=cell.records[0][i]
            need(type(r) is intake_h.Item and r.key==cell.keys[i] and r.fold==ndp.r.fold(r.key),'key')
            need((r.positions,r.actions)==(f.positions,f.actions) and len(r.positions)==len(r.actions)
                 and r.positions==tuple(range(32,32+len(r.actions))) and len(r.actions)%31==0,'menu')
            for v,shape in ((r.x,(29,)),(r.native,(30,2)),(r.delta,(len(r.actions),30,2))):
                need(v.shape==shape and v.dtype==np.float64 and not v.flags.writeable and np.isfinite(v).all(),'arrays')
            need(np.array_equal(f.x[:21],r.x[:21]),'history')
    need(cell.live and cell.live==tuple(i for i,r in enumerate(cell.records[0]) if r.positions),'support')
    need(len(proj.menus)==len(proj.s0)==len(cell.keys),'signal-axis')
    for r,b,m in zip(cell.records[0],proj.s0,proj.menus):
        need(np.array_equal(b*1000.,r.native) and np.array_equal((m-b)*1000.,r.delta),'signal-units')
    if name=='NDPNet':
        return ndp.basis(proj,view)
    # DenseTNT: the custodian must supply a verified projection. No stream conversion here.
    X=np.stack([r.x for r in cell.records[0]])
    cfg,ax,metres,size,push=w.CONFIG
    noise=np.stack([w.noise(cfg,k,metres,ax) for k in cell.keys])
    a,b,idx=w.signals(cfg,ax,size/1000,push,X,X[:,20],proj.s0,proj.menus)
    idx.setflags(write=False)
    return ndp.Basis(cell,view,proj.s0,_fixed(noise),_fixed(a),_fixed(b),idx)

def bank_for(src,code):
    bank=src.bank(code)
    need(tuple((k,p) for k,p,y in bank)==tuple(zip(src.view.axis,src.view.pins))
         and all(not y.flags.writeable for k,p,y in bank),'bank')
    return bank

def check(cell,bank,p,j,a):
    need(cell.name in NAMES and (p.cell,p.view)==(cell.name,'F0-29'),'cell')
    need((p.tag,p.outer,p.axis,p.live)==(packet.TAGS[j],a,cell.keys,cell.live),'sequence')
    rows=cell.records[j]
    fold=np.array([r.fold for r in rows])
    live=np.zeros(len(rows),bool)
    live[list(cell.live)]=True
    need(np.array_equal(p.fold,fold) and np.array_equal(p.test,fold==a)
         and np.array_equal(p.keep,fold!=a),'fold')
    need(np.array_equal(p.train_idx,np.flatnonzero(live & p.keep))
         and np.array_equal(p.test_idx,np.flatnonzero(live & p.test)),'split')
    need(p.x.shape==(len(cell.live),29) and np.array_equal(p.x,np.stack([rows[i].x for i in cell.live])),'F0-29')
    need(p.speed.shape==fold.shape and p.speed.dtype.kind in 'iu' and ((0<=p.speed)&(p.speed<10)).all(),'speed')
    need(np.array_equal(p.target_mm,np.stack([z for k,pin,z in bank])),'target')
    need(p.cal_mm.shape==p.target_mm.shape and np.isfinite(p.cal_mm).all() and
         np.array_equal(p.u_mm,p.target_mm-p.cal_mm),'cal')
    for arm,key in ((p.arms['S'],'S'),(p.arms['Sdonor'],'Sdonor'),(p.T,'S'),(p.R,'Sdonor'),
                    (p.arms['CG'],'CG'),(p.arms['N6'],'N6')):
        gate=arm.original_score if cell.name=='DenseTNT' and arm is p.arms['S'] else arm.score
        need(arm.act.dtype==np.bool_ and arm.act.shape==fold.shape and not arm.act[~live].any()
             and np.array_equal(arm.act,np.isfinite(gate)&(gate>p.choices[key]['tau'])),
             'dt-g05' if cell.name=='DenseTNT' and arm is p.arms['S'] else 'gate')
    for key in ('CG','N6','C','S','Sdonor'):
        arm=p.arms[key]
        need(arm.act.dtype==np.bool_ and not arm.act[~live].any() and np.isfinite(arm.move_mm).all()
             and np.array_equal(arm.move_mm,np.where(arm.act[:,None,None],arm.raw_mm,0.)),'move')
    packet.c.physical(rows,p.arms['S'],True)
    packet.c.physical(rows,p.arms['Sdonor'],False)
    packet.c.physical(rows,p.T,False)
    need(np.array_equal(p.T.source,p.arms['Sdonor'].source),'donor')
    # R (own menu, donor rule) can be unavailable where the donor was missing.
    need(np.array_equal(p.R.source,np.where(p.T.source>=0,np.arange(len(rows)),-1)),'reverse')
    for i,r in enumerate(rows):
        k=int(p.R.j[i])
        if p.R.source[i]<0:
            need(k==p.R.position[i]==p.R.executed_position[i]==-1 and p.R.actions[i] is None
                 and not p.R.act[i] and not p.R.move_mm[i].any(),'reverse-none')
        else:
            need(0<=k<len(r.actions) and p.R.actions[i]==r.actions[k] and p.R.position[i]==r.positions[k]
                 and p.R.executed_position[i]==(r.positions[k] if p.R.act[i] else -1)
                 and np.array_equal(p.R.raw_mm[i],r.delta[k]),'reverse-row')
    need(np.array_equal(p.R.move_mm,np.where(p.R.act[:,None,None],p.R.raw_mm,0.)),'reverse-move')
    for key in ('CG','S'):
        z=p.choices[key]
        need(z['alpha'] in packet.ALPHAS and z['lam'] in tuple(v/10 for v in link.blocks.GRID),'params')

def stream(cell,bank,packets):
    it=iter(packets)
    for j in range(3):
        for a in range(5):
            p=next(it,None)
            need(p is not None,'short')
            check(cell,bank,p,j,a)
            yield j,a,p
    sentinel=object()
    need(next(it,sentinel) is sentinel,'extra')

def draw29():
    return packet.stu.bank(29+60+1)

def consume(src,bank,teacher):
    """No default teacher. Owner supplies the T1 packet iterator in memory."""
    need(callable(teacher),'T1-teacher')
    cell=src.cell
    records=[{} for _ in range(3)]
    traces={}
    draw=draw29()
    for j,a,p in stream(cell,bank,teacher(src,bank)):
        group,traces[j,a]=packet.fold_records(cell,bank,p,j,a,draw,check)
        need(not records[j].keys() & group.keys(),'overlap')
        records[j].update(group)
    need(all(set(g)==set(cell.live) for g in records),'coverage')
    held=tuple(tuple(g[i] for i in cell.live) for g in records)
    rows=tuple(v.row for group in held for v in group)
    link.entry.bind(cell,bank,rows,tuple(tuple(v.window for v in g) for g in held))
    errors=np.array([[v.errors for v in g] for g in held])
    unresolved=tuple((j,a,k,arm) for (j,a),t in traces.items() for k,arm in t.unresolved)
    return NS(rows=rows,held=held,traces=traces,groups=link.entry.groups(rows,errors),unresolved=unresolved)

