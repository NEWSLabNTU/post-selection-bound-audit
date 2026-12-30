"""A04 only. Project previously authenticated, isolated historical memory.
No source loader, P12 call, prediction, menu inference, credential or export.
The owner supplies an independent A04 scope and ordered references. The
upstream owner must verify whole-member identity, the time axis, original
slot mapping, units, and the five-array projection in the same buffer.
"""
from dataclasses import dataclass
from math import isfinite

import numpy as np
import history_d1 as h
import route_h as r
import wf_a04_28h as w
from womd29 import WayBatch


@dataclass(frozen=True, repr=False)
class Reference:
    # Independently bound raw A04 identifiers. No P12 support projection.
    key: w.Key
    slots: tuple
    candidates: tuple
    roster: tuple
    seconds: tuple
    speed_present: bool


META = frozenset(('key','window_id','vehicle_day','slot_ids','candidate_ids'))
HIST = ('s0_obj_trajs','s0_obj_trajs_mask','cand_obj_trajs',
        'cand_obj_trajs_mask','track_index_to_predict')
need = r.require


def _symbols(a, index, seen, previous):
    # Require the source order before assigning local, order-preserving symbols.
    r.exact(a, Reference)
    key = a.key
    need(type(key) is w.Key and all(h.text(t) for t in
         (key.recording_id,key.center_id,key.window_id)) and
         type(key.anchor_us) is int,'reference-key')
    sid = key.recording_id.encode('utf8')
    need(sid > previous and key.window_id not in seen,'reference-order')
    seen.add(key.window_id)
    need(type(a.slots) is tuple and len(a.slots)==32 and
         a.slots[0]==key.center_id and type(a.candidates) is tuple,'slot-zero')
    live = tuple(x for x in a.slots if x is not None)
    physical = live+a.candidates
    need(a.slots==live+(None,)*(32-len(live)) and h.unique(physical)
         and (not a.candidates or len(live)==32),'slot-order')
    need(tuple(sorted(a.candidates,key=str.encode))==a.candidates,'candidate-order')
    need(h.unique(a.roster) and set(a.roster)==set(physical[1:]),'pre-pool')
    need(type(a.seconds) is tuple and len(a.seconds)==21 and a.seconds[-1]==0
         and all(h.finite(t) and t<=0 and abs(t-(i-20)*.1)<=1e-10
                 for i,t in enumerate(a.seconds)),'source-clock')
    need(type(a.speed_present) is bool,'speed-state')
    # No actual identifiers travel into the paper-symbol interface.
    symbol = {x:'paper-o%020d'%i for i,x in enumerate(physical)}
    k = w.Key('paper-s%020d'%index,key.anchor_us,symbol[live[0]],'paper-w%020d'%index)
    ref = w.RefRow(k,tuple(symbol[x] if x is not None else None for x in a.slots),
                   tuple(symbol[x] for x in a.candidates),tuple(symbol[x] for x in a.roster))
    return ref, sid


def _track(name, grid, flags, ego):
    valid = tuple(bool(x) for x in flags)
    need(any(valid) and (not ego or valid[-1]),'track-mask')
    xy = []
    for i, active in enumerate(valid):
        if not active:
            xy.append(None)
            continue
        x,y = map(float,grid[i,:2])
        need(isfinite(x) and isfinite(y),'history-xy')
        if ego:
            xy.append(h.from_cl162(x,y,float(grid[i,33]),float(grid[i,34])))
        else:
            xy.append((x,y))
    return w.Track(name,valid,tuple(xy))


def _frame(a, ref, pair):
    need(type(pair) is tuple and len(pair)==2,'pair')
    m, z = pair
    need(type(m) is dict and m.keys()==META and type(m['key']) is dict and
         m['key'].keys()=={'recording_id','center_id','anchor_us'} and
         type(m['key']['anchor_us']) is int and type(m['slot_ids']) is list and
         type(m['candidate_ids']) is list,'meta')
    key = w.Key(**m['key'],window_id=m['window_id'])
    need(key==a.key and m['vehicle_day']==key.recording_id and
         tuple(m['slot_ids'])==a.slots and tuple(m['candidate_ids'])==a.candidates,'binding')
    need(type(z) is dict and z.keys()==set(HIST) and
         all(type(x) is np.ndarray for x in z.values()),'projection-only')
    s, sm, c, cm, ego = (z[k] for k in HIST)
    outside = len(ref.candidates)
    need(s.shape==(32,21,39) and sm.shape==(32,21) and c.shape==(outside,21,39)
         and cm.shape==(outside,21) and s.dtype==c.dtype and s.dtype.kind=='f'
         and sm.dtype==cm.dtype==np.bool_,'history-shape')
    need(ego.shape==() and ego.dtype.kind in 'iu' and int(ego)==0,'ego-index')
    occupied = sum(x is not None for x in ref.slots)
    need(not sm[occupied:].any(),'padding')
    slots = tuple(None if name is None else _track(name,s[j],sm[j],j==0)
                  for j,name in enumerate(ref.slots))
    extra = tuple(_track(name,c[j],cm[j],False) for j,name in enumerate(ref.candidates))
    need(slots[0].samples[-1][:2]==(0.,0.),'origin')
    speed = None
    if a.speed_present:
        speed = float(np.hypot(*s[0,20,35:37].astype(np.float64)))
        need(isfinite(speed),'speed')
    return w.Frame(ref.key,0,a.seconds,slots,extra,speed)


def project(scope, proof, paper_batch, ordered, members):
    """A04-only independent Reference tuple + once-only (metadata, fields) pairs.
    Supply only the META and HIST keys. Keep the returned batch in the domain.
    The caller passes the same proof to womd29.run. No R projection is present.
    """
    r.validate(scope)
    need((scope.domain,scope.model)==('WOMD','Wayformer') and w.paper(paper_batch),'cell')
    for gap in r.absent(proof):
        if gap not in ('anchor_source','legal_basis'):
            raise w.MissingEvidence(gap)
    need(proof.legal_basis is False,'no-menu-source')
    need(type(ordered) is tuple and ordered,'ordered')
    refs, seen, previous = [], set(), b''
    for i,a in enumerate(ordered):
        ref, previous = _symbols(a,i,seen,previous)
        need(proof.anchor_source or not a.speed_present,'unproved-speed')
        refs.append(ref)
    stream = iter(members)
    end = object()
    frames, options = [], []
    for ref, a in zip(refs,ordered):
        row = next(stream,end)
        need(row is not end,'missing-member')
        frames.append(_frame(a,ref,row))
        options.append(w.Options(ref.key,None,None))
        del row
    need(next(stream,end) is end,'extra-member')
    cell = w.Cell(scope.domain,scope.model,paper_batch)
    # Full grid, complete ordered support and whole-pool conditions were
    # required above. Flags relay the supplied evidence, never grant access.
    evidence = w.Evidence(cell,tuple(refs),proof.ordered,proof.all_windows,
                          proof.history_only,proof.full_pool,True)
    return WayBatch(scope,paper_batch,evidence,w.Stream(cell,tuple(frames)),
                    w.Stream(cell,tuple(options)))
