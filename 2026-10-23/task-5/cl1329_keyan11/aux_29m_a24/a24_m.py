"""A24 in-memory bridge. No path, loader, sampler, fit, persistence or output.
The custodian binds the original inputs before projection. Equality of tokens
does not establish provenance or authorize access. Indices refer to one window.
"""
from dataclasses import dataclass
from hashlib import sha256
from math import comb
import numpy as np

import aux_i as old
from aux_i_key import _same_id as same
import cell_k
import entry29l
import axis_nd
import null_core

need = old.need


@dataclass(frozen=True)
class Window:
    key: str
    fold: int
    eligible: bool
    occupied: int             # non-ego slots, excluding padding
    outside: int
    action_count: int         # full original block, before projecting S0 and R
    menu_ref: str             # externally bound full ordered physical menu, no IDs here


@dataclass(frozen=True)
class Scope:
    windows: tuple            # original registered order
    denominator: int
    route: str                # 'columns' or 'top1'; chosen before consuming any packet


@dataclass(frozen=True)
class Field:
    stamp: tuple              # batch, model, version, seed, key, fold, menu_ref
    rows: tuple               # local physical row positions, S0 then every legal R
    kind: str                 # 'error_mm', 'selection' or 'top1_m'
    value: object


@dataclass(frozen=True)
class Selection:
    first: int                # original maxdisp, compressed S0+R index
    reps: tuple               # original greedy order including S0 (index 0)
    first_row: int            # first R mapped to full physical row


@dataclass(frozen=True)
class Row:
    window: Window
    errors: Field = None
    choice: Field = None      # mutually exclusive sources: selection OR pure Top-1


def physical(model, w):
    n, l, total = w.occupied, w.outside, w.action_count
    need(all(type(x) is int and x >= 0 for x in (n,l,total)), 'layout')
    need(type(w.key) is str and type(w.fold) is int and cell_k.fold_of(w.key)==w.fold, 'fold')
    need(type(w.menu_ref) is str and bool(w.menu_ref.strip()), 'order-proof')
    if model == 'AutoBot':
        need(n <= 14 and (not l or n==14), 'ab-layout')
    elif model == 'Wayformer':
        need(n <= 31 and (not l or n==31), 'wf-layout')
    else:
        need(model=='NDPNet' and (not l or n>0), 'nd-layout')
    need(type(w.eligible) is bool and w.eligible == bool(l), 'support-flag')
    need(total == 1+n+n*l+(n if model=='NDPNet' else 0), 'block-size')
    return (0,)+tuple(range(1+n,1+n+n*l))


def _field(field, stamp, pos, kind):
    need(type(field) is Field and field.kind==kind, 'field-kind')
    need(same(field.stamp,stamp), 'field-source')
    need(same(field.rows,pos), 'physical-rows')
    return field.value


def _score(h, seed, row, pos, route):
    w = row.window
    if not w.eligible:
        need(row.errors is None and row.choice is None, 'inactive-data')
        return (0.,0.,0.)
    stamp = (h.batch,h.model,h.version,seed,w.key,w.fold,w.menu_ref)
    e = _field(row.errors,stamp,pos,'error_mm')
    k = len(pos)-1
    e = old.checked(e,(k+1,),'iuf','stored-errors').astype(np.float64,copy=False)
    need((e>=0).all(), 'error-domain')
    if route=='columns':
        sel = _field(row.choice,stamp,pos,'selection')
        need(type(sel) is Selection, 'selection')
        rep = sel.reps
        need(type(rep) is tuple and len(rep)==min(k+1,8)
             and all(type(i) is int and 0<=i<=k for i in rep)
             and len(set(rep))==len(rep) and rep[0]==0, 'rep-order')
        need(type(sel.first) is int and sel.first==rep[1] and
             type(sel.first_row) is int and pos[sel.first]==sel.first_row, 'locked-row')
    else:
        t = _field(row.choice,stamp,pos,'top1_m')
        need(type(t) is np.ndarray and t.dtype==np.float64, 'top1-precision')
        old.checked(t,(k+1,30,2),'f','top1-frames')
        rep = tuple(map(int,null_core.greedy(t,null_core.NREP)))
        need(rep[1]==1+int(np.argmax(null_core.dist_to(t,0)[1:])), 'first-distance')
    # Same ordering, native floor, and operation order as aux_i._locked.
    # No fabricated trajectories to feed the legacy trajectory-only API.
    g = e[0]-e[1:]
    if route=='top1':
        # The physical ordinals have already been checked against the external
        # order binding. They are used here as row labels only.
        return old._locked(old.Menu(pos[1:],t,g,pos[rep[1]]))
    pick = [j-1 for j in rep[1:]]
    greedy = max(0.,float(max(g[pick])))
    full = max(0.,float(max(g)))
    if k<=7:
        return greedy,full,full
    first = pick[0]
    rest = np.sort(g[np.arange(k)!=first])[::-1]
    n = k-1
    base = max(0.,float(g[first]))
    den = comb(n,6)
    random = sum((comb(n-j-1,5)/den)*max(base,float(rest[j])) for j in range(n-5))
    return greedy,random,full


def _binding(h):
    m=h.draws
    need(m.dtype==np.dtype('<i8') and m.flags.c_contiguous and not m.flags.writeable,'draw-format')
    need(same(h.draw_ids,tuple(range(len(m)))) and
         sha256(memoryview(m).cast('B')).hexdigest()==h.draw_ref,'draw-commitment')
    need(axis_nd.ordered_sha(h.keys)==h.order_ref,'order-commitment')


def _apply(model, expected, source, scope, packets):
    need(type(scope) is Scope and type(scope.windows) is tuple and scope.route in ('columns','top1'),'scope')
    n=len(scope.windows)
    need(n>0 and expected.keys is not None, 'axis-needed')
    entry29l.check_headers(expected,source,model,n)
    _binding(source)
    need(len(source.draws)==20000,'original-draw-count')
    need(all(type(w) is Window for w in scope.windows)
         and same(tuple(w.key for w in scope.windows),source.keys), 'support-axis')
    bykey = {}
    for i,w in enumerate(scope.windows):
        physical(model,w)
        bykey[w.key]=i
    mask=np.array([w.eligible for w in scope.windows],bool)
    need(type(scope.denominator) is int and scope.denominator==int(mask.sum()), 'denominator')
    packet_iter=iter(packets)
    points=[]
    for j,(seed,gate) in enumerate(zip(source.seeds,source.passed)):
        packet=next(packet_iter,None)
        need(type(packet) is tuple and len(packet)==3 and same(packet[:2],(seed,gate)), 'seed-gate')
        seen=set()
        values=np.empty((n,3))
        for row in packet[2]:
            w=row.window
            need(type(row) is Row and type(w) is Window and type(w.key) is str and w.key in bykey and w.key not in seen, 'row-key')
            idx=bykey[w.key]
            need(model!='NDPNet' or j!=0 or idx==len(seen),'primary-order')
            seen.add(w.key)
            pos=physical(model,w)
            need(w==scope.windows[idx], 'menu-binding')
            values[idx]=_score(source,seed,row,pos,scope.route)
        need(len(seen)==n, 'coverage')
        if gate:
            points.append(values)
    sentinel=object()
    need(next(packet_iter,sentinel) is sentinel, 'extra-seed')
    _binding(source)
    # Identical reduction to aux_i.a24, including undefined draws and H=0.
    data=np.mean(points,axis=0)
    agg=old._means(np.column_stack((data,data[:,0]-data[:,1])),mask,source.draws)
    out=old._summary(('greedy','locked_random','H','greedy_minus_random'),agg)
    for i,name in enumerate(('greedy_over_H','random_over_H')):
        out[name]=float(agg[0,i]/agg[0,2]) if agg[0,2]>0 else None
    return dict(n=int(mask.sum()),**out)


def ndpnet(expected,source,scope,packets):
    return _apply('NDPNet',expected,source,scope,packets)


def autobot(expected,source,scope,packets):
    return _apply('AutoBot',expected,source,scope,packets)


def wayformer(expected,source,scope,packets):
    return _apply('Wayformer',expected,source,scope,packets)
