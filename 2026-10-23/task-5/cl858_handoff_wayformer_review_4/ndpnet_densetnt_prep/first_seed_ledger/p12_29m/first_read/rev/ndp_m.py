"""Already isolated in-memory T1 columns only. No read, fit, score or deployment API."""
from dataclasses import dataclass
import math
import worlds_i as w
import numpy as np
import intake_h as intake
from shared_target import _fixed
import p12_bridge as bridge
import r9_input as r9
import primitives as r

need = w.require
NAME, VIEW = 'NDPNet', 'F0-29'
# Positional aliases for the original 18 context fields, never a new feature order.
COLUMNS = tuple((name, VIEW) for name in (
    *(f'context[{i}]' for i in range(18)), 'N/100', 'L/100', 'speed',
    'x10', 'y10', 'x20', 'y20', 'x30', 'y30', 'sd_x30', 'sd_y30'))


@dataclass(frozen=True)
class Anchor:
    key: str
    index: int
    fold: int
    pin: str
    slots: tuple
    outside: tuple
    pose: tuple


@dataclass(frozen=True)
class Seed:
    seed: int
    checkpoint: str
    original: str   # same seed's first-read binding, checked independently upstream
    windows: tuple  # original manifest rows (id, first, rows, key_sha256, stream_sha256)


@dataclass(frozen=True)
class Scope:
    batch: str
    view: str
    anchors: tuple  # pre-bound final support in original order
    seeds: tuple


@dataclass(frozen=True)
class Packet:
    batch: str
    seed: int
    checkpoint: str
    original: str
    rows: object    # independent iterable yielding (id, immutable R9 block)


def _meta(a, h):
    bridge._fields(h,'id fold slot_ids cand_ids N L eligible_context context speed')
    need(type(a) is Anchor and type(a.key) is str and a.key and h['id']==a.key,'history-key')
    need(type(a.index) is int and a.index>=0,'index')
    need(type(h['fold']) is type(a.fold) is int and h['fold']==a.fold==r.fold(a.key),'fold')
    need(type(a.pin) is str and a.pin and type(a.pose) is tuple and len(a.pose)==3 and
         all(type(v) in (int,float) and math.isfinite(v) for v in a.pose),'anchor')
    slots,out=a.slots,a.outside
    bridge._roster(slots,out)
    need(all(type(x) is int for x in slots+out),'objects')
    need(type(h['slot_ids']) is tuple and type(h['cand_ids']) is tuple and
         all(type(x) is int for x in h['slot_ids']+h['cand_ids']) and
         (h['slot_ids'],h['cand_ids'])==(slots,out),'history-order')
    n,L=len(slots)-1,len(out)
    need(n<=31 and (not L or n==31),'occupancy')
    need(type(h['N']) is type(h['L']) is int and (h['N'],h['L'])==(n+L,L) and
         h['eligible_context'] is bool(L),'context-support')
    speed=h['speed']
    need(type(speed) in (float,int) and math.isfinite(speed) and speed>=0,'speed')
    ctx=bridge._coords(h['context'],(18,),'context')
    return dict(id=a.key,slots=list(slots),outside=list(out),origin=a.pose[:2],heading=a.pose[2],
                actions=1+2*n+n*L,context=_fixed(ctx),speed=speed)


def _local(m,xy):
    # T1 sqlite reader_r2.prepare_scene / score_prepared, in metres.
    c,t=math.cos(m['heading']),math.sin(m['heading'])
    return (np.asarray(xy,dtype=np.float64)-m['origin'])@np.array([[c,-t],[t,c]])


def _item(a,m,s,manifest,blob,*,capture=None,index=None):
    key,start,count,keys_sha,stream_sha=manifest
    need(key==a.key and type(start) is type(count) is int and start>=0 and count==m['actions'],'span')
    need(type(blob) is bytes,'bytes')
    need(r9.key_hash(m,s.seed,NAME,s.checkpoint,start)==keys_sha,'physical-order')
    need(r.sha(blob)==stream_sha,'stream-binding')
    block=r9.block(blob,m,start,NAME)
    actions=tuple(r.menu(m['slots'],m['outside'],r.MODELS[NAME]))
    need(len(actions)==count and actions==tuple(t[0] for t in r.physical(m)),'menu')
    pos=tuple(i for i,k in enumerate(actions) if k[0]=='R')
    pairs=tuple((a.slots[actions[i][1]],a.outside[actions[i][2]]) for i in pos)
    z=block[0]
    k0=int(z['top'])
    ix=np.asarray(pos,dtype=np.intp)
    menu=block['xy'][ix,block['top'][ix]]
    local=_local(m,z['xy'])
    if capture is None:
        # Preserve the simulation's global signal frame.
        top=z['xy'][k0]
    else:
        top=local[k0]
        menu=_local(m,menu)
    if capture is not None and pos:
        modes=local
        need(modes.shape==(6,30,2) and 0<=k0<6 and np.isfinite(modes).all()
             and index not in capture,'native-modes')
        modes.setflags(write=False)
        capture[index]=dict(M6=modes,k0=k0)
    x=r.finite(r.features(m,local,z['scores'],'geometry'),(29,))
    item=intake.Item(a.key,a.fold,pos,pairs,_fixed(top*1000.),_fixed((menu-top)*1000.),_fixed(x))
    need(np.isfinite(item.native).all() and np.isfinite(item.delta).all(),'mm')
    return item,top.copy(),menu


@dataclass(frozen=True)
class Projection:
    cell: object
    view: object
    s0: object
    menus: tuple
    bank: object=None


def project(scope,history,packets,*,acts=None,world=None):
    """Caller verifies source isolation, per-artifact bindings and final support before use."""
    need(type(scope) is Scope and scope.view==VIEW and type(scope.batch) is str and scope.batch,'scope')
    anchors=scope.anchors
    need(type(anchors) is tuple and len(anchors)>0 and len(history)==len(anchors),'coverage')
    meta=tuple(_meta(a,h) for a,h in zip(anchors,history))
    axis=tuple(a.key for a in anchors)
    pins=tuple(a.pin for a in anchors)
    need(len(set(axis))==len(axis) and len(set(pins))==len(pins),'axis-pins')
    need(all(a.index<b.index for a,b in zip(anchors,anchors[1:])),'index-order')
    need(tuple(s.seed for s in scope.seeds)==tuple(r9.SEEDS) and len(packets)==3,'seeds')
    need(acts is None or (type(acts) is dict and not acts),'fresh-modes')
    need((acts is None)==(world is None),'T1-frame')
    bank=None
    if world is not None:
        need(tuple((k,p) for k,p,y in world)==tuple(zip(axis,pins)),'T1-target-order')
        bank=tuple((k,p,_fixed(_local(m,y)*1000.)) for m,(k,p,y) in zip(meta,world))
    groups,s0,menus=[],[],[]
    for j,(s,p) in enumerate(zip(scope.seeds,packets)):
        need(type(p) is Packet and type(p.seed) is type(s.seed) is int and
             (p.batch,p.seed,p.checkpoint,p.original)==(scope.batch,s.seed,s.checkpoint,s.original)
             and all(type(x) is str and x for x in (s.original,s.checkpoint)),'seed-binding')
        need(len(s.windows)==len(axis),'window-count')
        capture=None
        if acts is not None:
            tag=str(s.seed)[-2:]
            need(tag==('06','07','08')[j] and tag not in acts,'mode-seed')
            capture=acts[tag]={}
        stream=iter(p.rows)
        items=[]
        for a,m,manifest in zip(anchors,meta,s.windows):
            row=next(stream,None)
            need(type(row) is tuple and len(row)==2 and row[0]==a.key,'key-order')
            item,top,menu=_item(a,m,s,manifest,row[1],capture=capture,index=len(items))
            items.append(item)
            if j==0:
                s0.append(top)
                menus.append(_fixed(menu))
        end=object()
        need(next(stream,end) is end,'extra')
        groups.append(tuple(items))
    live=tuple(i for i,x in enumerate(groups[0]) if x.positions)
    need(live,'no-replacement')
    cell=intake.Cell(NAME,COLUMNS,axis,live,tuple(groups))
    view=w.link.View(NAME,VIEW,COLUMNS,axis,pins)
    return Projection(cell,view,_fixed(np.stack(s0)),tuple(menus),bank)


@dataclass(frozen=True)
class Basis(w.Basis):
    def bank(self,items):
        """Single target per anchor, shared by position, no seed-specific regeneration."""
        world=dict(w.ORDER)[items]
        y=w.rounded(self.s0+self.e+('A' in items)*self.A+('B' in items)*self.B)*1000.
        def supply(cell,which):
            return tuple(zip(cell.keys,self.view.pins,y))
        return intake.shared(self.cell,world,supply)


def basis(projection,expected):
    """Bind to an independently supplied F0-29 View. Use the original synthetic generator."""
    c,v=projection.cell,projection.view
    need(type(expected) is w.link.View and expected==v and v.name==VIEW and
         v.cell==c.name==NAME and v.columns==c.columns==COLUMNS and v.axis==c.keys,'view-binding')
    x=np.stack([row.x for row in c.records[0]])
    name,axis,metres,size,push=w.CONFIG
    e=np.stack([w.noise(name,k,metres,axis) for k in c.keys])
    a,b,place=w.signals(name,axis,size/1000,push,x,x[:,20],projection.s0,projection.menus)
    place.setflags(write=False)
    return Basis(c,v,projection.s0,_fixed(e),_fixed(a),_fixed(b),place)


def triplets(src,items):
    bank=src.bank(items)
    return tuple(tuple((row,entry) for row,entry in zip(group,bank)) for group in src.cell.records)
