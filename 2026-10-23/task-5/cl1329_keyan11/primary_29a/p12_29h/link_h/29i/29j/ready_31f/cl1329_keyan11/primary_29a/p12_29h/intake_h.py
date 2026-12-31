"""P12 29H. Pure in-memory boundary for one no-label ledger at a time."""
from dataclasses import dataclass
import numpy as np
import p12_bridge as bridge
from shared_target import _fixed
from plane_29d import require as need

TAGS=('06','07','08')
@dataclass(frozen=True)
class Item:
    key:str
    fold:int
    positions:tuple
    actions:tuple
    native:np.ndarray
    delta:np.ndarray
    x:np.ndarray

@dataclass(frozen=True)
class Cell:
    name:str
    columns:tuple
    keys:tuple
    live:tuple
    records:tuple


def project(data):
    bridge._fields(data,'cell axis columns seeds')
    name=data['cell']
    axis=data['axis']
    cols=data['columns']
    need(name in ('AutoBot','Wayformer'),'name')
    need(type(axis) is tuple and axis and all(type(k) is str and k for k in axis)
         and len(set(axis))==len(axis),'axis')
    need(type(cols) is tuple and cols and all(type(c) is tuple and len(c)==2 and
         all(type(t) is str and t for t in c) for c in cols)
         and len(set(c[0] for c in cols))==len(cols),'columns-F0')
    seeds=data['seeds']
    need(type(seeds) is tuple and all(type(s) is tuple and len(s)==2 for s in seeds)
         and tuple(s[0] for s in seeds)==TAGS,'seed-order')
    records=[]
    for tag,rows in seeds:
        need(type(rows) is tuple and len(rows)==len(axis),'rows')
        group=[]
        for key,r in zip(axis,rows):
            bridge._fields(r,'key fold slots outside actions top_m x')
            need(key==r['key'],'order')
            f=r['fold']
            need(type(f) is int and 0<=f<5,'fold')
            out=r['outside']
            ids=bridge._roster(r['slots'],out)
            ds=tuple(('D',k,None) for k in ids[1:])
            rs=tuple(('R',k,z) for k in ids[1:] for z in out)
            expected=(('S0',None,None),)+ds+rs
            a=r['actions']
            need(type(a) is tuple and len(a)==len(expected) and a[0]==expected[0] and
                 all(type(t) is tuple and len(t)==3 and all(v is None or type(v) in (str,int)
                 for v in t) for t in a) and set(a)==set(expected),'actions')
            if name=='Wayformer':
                need((not out or len(ids)==32) and a==expected,'wf-order')
            pos=tuple(i for i,t in enumerate(a) if t[0]=='R')
            physical=tuple(t[1:] for t in a if t[0]=='R')
            top=bridge._coords(r['top_m'],(len(a),30,2),'top-m')
            x=bridge._coords(r['x'],(len(cols),),'features')
            native=_fixed(top[0]*1000.)
            d=_fixed((top[list(pos)]-top[0])*1000.)
            need(np.isfinite(native).all() and np.isfinite(d).all(),'mm')
            group.append(Item(key,f,pos,physical,native,d,_fixed(x)))
        if records:
            for p,q in zip(records[0],group):
                need(p.fold==q.fold,'fold-pair')
                need(p.positions==q.positions and p.actions==q.actions,'physical-pair')
        records.append(tuple(group))
    live=tuple(i for i,r in enumerate(records[0]) if r.positions)
    need(live,'no-replacement')
    return Cell(name,cols,axis,live,tuple(records))


def shared(cell,world,generate):
    """Internal generator is called once per cell/world, before any fitting."""
    need(world in ('blank','direct','move','both'),'world')
    bank=generate(cell,world)
    need(type(bank) is tuple and len(bank)==len(cell.keys),'anchors')
    result=[]
    for key,(k,pin,y) in zip(cell.keys,bank):
        need(k==key and type(pin) is str and pin,'anchor-order')
        result.append((k,pin,_fixed(bridge._coords(y,(30,2),'sim-mm'))))
    return tuple(result)
