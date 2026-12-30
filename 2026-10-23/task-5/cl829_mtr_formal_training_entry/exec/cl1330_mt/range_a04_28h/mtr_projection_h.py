"""MTR WOMD 28H. Pure in-memory projection into the shared 28D-01 types.

Call with an independently signed, original evaluation order and an isolated
history projection in that order. No loader or aggregate. Keep all identities
and the returned batch in the originating process. Receipt flags are inputs,
not authentication. Missing fields cannot certify a smaller population.
"""
from dataclasses import dataclass
from math import hypot
from typing import NamedTuple
from history_d1 import (Contract, Ref, Window, Menu, need, exact, text,
                        unique, finite, from_cl162)

TICKS_MS = tuple(range(-2000, 1, 100))


class Missing(ValueError):
    """A required field/proof is unavailable. Do not hand off partial inputs."""


def require(cond, code):
    if not cond:
        raise Missing(code)


@dataclass(frozen=True)
class Original:
    key: str
    scene: str
    source_pos: int
    lex: int
    ego: str
    roster: tuple         # original rank, without ego, before truncation
    slots: tuple          # ego at 0, 31 non-ego places, trailing None padding
    candidates: tuple     # original MTR order, not a set
    signed_pairs: object  # independently established physical pairs, None if unknown


@dataclass(frozen=True)
class Receipt:
    domain: str
    model: str
    batch: str            # opaque identity of the authorized version and batch
    independent: bool
    primary: bool
    full: bool
    history_only: bool
    ordered: tuple        # tuple[Original,...]


@dataclass(frozen=True)
class Track:
    member: str
    valid: object         # historical boolean mask
    xy: object            # x, y (m) in one common ego-anchor frame


@dataclass(frozen=True)
class Fields:
    batch: str
    key: str
    scene: str
    source_pos: int
    lex: int
    ranking: tuple
    slots: tuple          # same shape as Original.slots, Track or padding
    outside: tuple        # Track per candidate; masked future never accepted
    millis: tuple
    heading: tuple        # ego (sin,cos) or None, columns 33 and 34
    anchor_v: object      # ego velocity at index 20, columns 35 and 36, or None
    actions: object       # normalized (type, slot, candidate), unused index = None


class Inputs(NamedTuple):
    contract: Contract
    history: tuple
    menus: tuple

    @property
    def missing(self):
        return tuple(name for name, absent in (
            ('menu', any(m.legal is None for m in self.menus)),
            ('anchor-speed', any(w.anchor_mps is None for w in self.history))) if absent)


def _reference(r):
    exact(r, Original)
    need(text(r.key) and text(r.scene) and text(r.ego) and
         type(r.source_pos) is int and r.source_pos >= 0 and
         type(r.lex) is int and r.lex >= 0, 'source-id')
    need(type(r.slots) is tuple and len(r.slots)==32, 'slots')
    need(r.slots[0]==r.ego, 'ego')
    selected = tuple(v for v in r.slots[1:] if v is not None)
    need(r.slots[1:]==selected+(None,)*(31-len(selected)) and
         (not r.candidates or len(selected)==31), 'slots')
    need(unique(r.candidates) and unique((r.ego,)+selected+r.candidates)
         and unique(r.roster) and set(selected+r.candidates)==set(r.roster), 'full-pool')
    return selected


def _legal(r, selected, actions):
    # Check the independent projection, then the actual normalized action keys.
    # Never synthesize a menu to fill a missing receipt or a missing action list.
    signed = r.signed_pairs
    if signed is not None:
        need(type(signed) is tuple and
             signed == tuple((out,inc) for out in selected for inc in r.candidates),
             'signed-menu')
    if actions is None:
        return None
    need(type(actions) is tuple, 'action-key')
    physical = []
    m, n = len(selected), len(r.candidates)
    for k, item in enumerate(actions):
        need(type(item) is tuple and len(item)==3, 'action-key')
        t, slot, candidate = item
        need(type(t) is int, 'action-key')
        if k==0:
            need(item==(0,None,None), 'action-key')
        elif k<=m:
            need(t==1 and type(slot) is int and slot==k and candidate is None, 'action-key')
        else:
            need(t==2 and type(slot) is int and 1<=slot<=m and
                 type(candidate) is int and 0<=candidate<n and
                 (slot-1)*n+candidate==len(physical), 'action-key')
            physical.append((r.slots[slot], r.candidates[candidate]))
    need(len(actions)==1+m+m*n, 'action-cover')
    if signed is None:
        return None
    need(tuple(physical)==signed, 'signed-menu')
    return tuple(physical)


def _points(track, member, side):
    require(track is not None, side+'-history')
    exact(track, Track)
    need(track.member==member, side+'-id')
    require(track.valid is not None, side+'-mask')
    require(track.xy is not None, side+'-xy')
    need(type(track.valid) is tuple and type(track.xy) is tuple and
         len(track.valid)==len(track.xy)==21 and
         all(type(v) is bool for v in track.valid), side+'-grid')
    require(any(track.valid), side+'-history')
    out = []
    for ok, pair in zip(track.valid, track.xy):
        if ok:
            require(pair is not None, side+'-xy')
            need(type(pair) is tuple and len(pair)==2 and all(map(finite,pair)), side+'-xy')
        out.append(pair if ok else None)
    return tuple(out)


def _window(r, f, selected):
    need(type(f.millis) is tuple and f.millis==TICKS_MS and
         all(type(v) is int for v in f.millis), 'clock')
    need(f.ranking==r.roster, 'rank')
    need(type(f.slots) is tuple and len(f.slots)==32 and
         all(t is None for t in f.slots[len(selected)+1:]), 'slots')
    if f.outside is None or (type(f.outside) is tuple and len(f.outside)<len(r.candidates)):
        require(not r.candidates, 'outside-history')
    outside = () if f.outside is None else f.outside
    need(type(outside) is tuple and len(outside)==len(r.candidates), 'outside-id')
    ego = _points(f.slots[0], r.ego, 'ego')
    need(ego[-1]==(0,0), 'origin')
    need(type(f.heading) is tuple and len(f.heading)==21, 'heading')
    pose = []
    for p, angle in zip(ego, f.heading):
        if p is None:
            pose.append(None)
            continue
        if angle is None:
            angle = (None,None)
        need(type(angle) is tuple and len(angle)==2, 'heading')
        pose.append(from_cl162(*p,*angle))
    v = f.anchor_v
    need(v is None or (type(v) is tuple and len(v)==2 and all(map(finite,v))), 'anchor-speed')
    speed = None if v is None else hypot(*v)
    need(speed is None or finite(speed), 'anchor-speed')
    tracks = {k:_points(t,k,'slot') for k,t in zip(selected, f.slots[1:])}
    tracks.update((k,_points(t,k,'outside')) for k,t in zip(r.candidates,outside))
    return Window(r.key,r.ego,tuple(t/1000 for t in f.millis),tuple(pose),speed,
                  tuple((k,tracks[k]) for k in r.roster))


def adapt(receipt, fields):
    """Return Inputs(c, history, menus) ready for local use by the common interface."""
    exact(receipt, Receipt)
    need((receipt.domain,receipt.model)==('WOMD','MTR') and text(receipt.batch), 'cell')
    require(receipt.independent is True, 'original-order')
    require(receipt.full is True, 'all-windows')
    require(receipt.primary is True, 'primary-view')
    require(receipt.history_only is True, 'isolated-history')
    rows = receipt.ordered
    require(type(rows) is tuple and len(rows)>0, 'original-order')
    require(type(fields) is tuple and len(fields)==len(rows), 'all-windows')
    selections = tuple(_reference(r) for r in rows)
    keys = tuple(r.key for r in rows)
    need(unique(keys), 'duplicate-key')
    rank = {k:i for i,k in enumerate(sorted(keys,key=lambda s:s.encode('utf-8')))}
    need(all(r.lex==rank[r.key] for r in rows) and
         all(b.source_pos>a.source_pos for a,b in zip(rows,rows[1:])), 'source-id')
    refs, histories, menus = [], [], []
    for r, data, selected in zip(rows,fields,selections):
        exact(data, Fields)
        need(data.batch==receipt.batch, 'batch')
        need(data.key==r.key, 'order')
        need(type(data.source_pos) is int and type(data.lex) is int and
             (data.scene,data.source_pos,data.lex)==(r.scene,r.source_pos,r.lex), 'source-id')
        histories.append(_window(r,data,selected))
        legal = _legal(r,selected,data.actions)
        menus.append(Menu(r.key,'WOMD','MTR',len(r.roster),selected,r.candidates,legal))
        refs.append(Ref(r.key,r.ego,r.roster))
    return Inputs(Contract('WOMD','MTR',0.1,21,tuple(refs),True), tuple(histories), tuple(menus))
