"""Synthetic DenseTNT formal-B WOMD A04 adapter. No production loading or reduction."""
from math import isfinite
from typing import NamedTuple
import history_d1 as h


class Stop(ValueError):
    pass


class Record(NamedTuple):
    # One physical window, not a different row for each seed.
    key: str
    scene: str
    superset_index: int
    ego: str
    pose: str
    slots: tuple            # actual non-ego occupants only
    outside: tuple


class Authority(NamedTuple):
    fixture: str
    branches: tuple         # independent toy B membership receipts, all three
    batch: str
    view: str
    support: str
    original: tuple         # Record sequence in original order
    evaluated: tuple        # independently supplied (key,index,lexical) tuples
    history_origin: str


class Track(NamedTuple):
    identity: str           # None for padding only
    valid: tuple
    samples: tuple          # ego (x_m,y_m,yaw_rad or None), others (x_m,y_m)


class Past(NamedTuple):
    # Only projected, already isolated past fields. No raw tensor arguments.
    origin: str
    axes: str
    key: str
    scene: str
    ego: str
    pose: str
    seconds: tuple
    slots: tuple            # 32 physical rows including ego and padding
    outside: tuple
    speed_origin: object
    anchor_mps: object


class Swap(NamedTuple):
    kind: str
    outgoing: str
    incoming: str
    consumed: tuple         # including ego


class ActionSet(NamedTuple):
    key: str
    batch: str
    certified: object       # True = complete R projection, None = unknown
    actions: object


class Position(NamedTuple):
    key: str
    native: int
    evaluated: int
    superset_index: int
    lexical: int


class Ready(NamedTuple):
    c: h.Contract
    history: tuple
    menus: tuple
    positions: tuple
    missing: tuple

    def common(self):
        return self.c, self.history, self.menus


def need(ok, field):
    if not ok:
        raise Stop(field)


def token(x):
    return type(x) is str and x.startswith('toy:') and bool(x[4:])


def number(x):
    return type(x) in (float, int) and isfinite(x)


def order(a, supplied):
    need(type(a) is Authority and a.fixture == 'toy:A04:DenseTNT', 'fixture')
    need(a.branches == ('toy:B06:original', 'toy:B07:verified-join',
                        'toy:B08:two-volumes'), 'branches')
    need(a.batch == 'toy:formal-B:cohort', 'batch')
    need(a.view == 'toy:F0-29', 'view')
    need(a.support == 'toy:all-evaluated', 'support')
    need(a.history_origin == 'toy:independent-past:K31', 'history_origin')
    need(type(a.original) is tuple and a.original and type(supplied) is tuple
         and len(supplied) == len(a.original), 'original')
    keys, indices = set(), set()
    for ref, got in zip(a.original, supplied):
        need(type(ref) is Record and type(got) is Record and
             type(got.superset_index) is int and type(ref.superset_index) is int
             and got == ref, 'origin_identity')
        need(token(ref.key) and ref.key == ref.scene and token(ref.pose)
             and ref.key not in keys and ref.superset_index >= 0
             and ref.superset_index not in indices, 'unique')
        keys.add(ref.key)
        indices.add(ref.superset_index)
        need(type(ref.slots) is tuple and type(ref.outside) is tuple and
             len(ref.slots)<=31 and (not ref.outside or len(ref.slots)==31), 'capacity')
        pool=(ref.ego,)+ref.slots+ref.outside
        need(all(token(s) for s in pool) and len(pool)==len(set(pool)), 'pool')
    # UTF8 rank is a separate coordinate; never use it to permute evaluation.
    ranks = {k:i for i,k in enumerate(sorted(keys,key=lambda k:k.encode('utf8')))}
    perm = sorted(range(len(supplied)), key=lambda j:supplied[j].superset_index)
    need(type(a.evaluated) is tuple and len(a.evaluated)==len(perm), 'evaluation')
    positions=[]
    for rank,(j,want) in enumerate(zip(perm,a.evaluated)):
        rec=supplied[j]
        need(type(want) is tuple and len(want)==3 and type(want[1]) is int and
             type(want[2]) is int and want==(rec.key,rec.superset_index,ranks[rec.key]),
             'evaluation')
        positions.append(Position(rec.key,j,rank,rec.superset_index,ranks[rec.key]))
    return tuple(positions)


def project_track(t, id_, ego=False):
    need(type(t) is Track and t.identity==id_, 'track_id')
    need(type(t.valid) is tuple and type(t.samples) is tuple and
         len(t.valid)==len(t.samples)==21 and all(type(b) is bool for b in t.valid), 'mask')
    need(any(t.valid)==(id_ is not None), 'occupied')
    for valid,p in zip(t.valid,t.samples):
        if not valid:
            need(p is None, 'mask_value')
            continue
        need(type(p) is tuple and len(p)==(3 if ego else 2)
             and all(number(v) for v in p[:2]), 'position')
        if ego:
            need(p[2] is None or number(p[2]), 'heading')
    if ego:
        need(t.valid[20] and t.samples[20][:2]==(0,0), 'ego_anchor')
    return t.samples


def past_window(a, rec, block):
    need(type(block) is Past and block.origin==a.history_origin and
         block.axes=='toy:past-only:0-20:m:rad:seconds:anchor-origin', 'history_only')
    need((block.key,block.scene,block.ego,block.pose)==
         (rec.key,rec.scene,rec.ego,rec.pose), 'history_identity')
    need(type(block.seconds) is tuple and len(block.seconds)==21 and
         all(number(t) and t<=0 and abs(t-(i-20)*.1)<=1e-10
             for i,t in enumerate(block.seconds)) and block.seconds[-1]==0, 'time')
    need(type(block.slots) is tuple and len(block.slots)==32 and
         type(block.outside) is tuple and len(block.outside)==len(rec.outside), 'history_pool')
    pose=project_track(block.slots[0],rec.ego,True)
    objects=[]
    for j,t in enumerate(block.slots[1:]):
        occupant=rec.slots[j] if j<len(rec.slots) else None
        samples=project_track(t,occupant)
        if occupant is not None:
            objects.append((occupant,samples))
    for id_,t in zip(rec.outside,block.outside):
        objects.append((id_,project_track(t,id_)))
    # No inference from a chord, K14 or scalar proxy.
    speed=block.anchor_mps
    need(block.speed_origin in (None,'toy:confirmed-K31-anchor-mps') and
         (speed is None or (block.speed_origin is not None and number(speed) and speed>=0)),
         'speed')
    return h.Window(rec.key,rec.ego,block.seconds,pose,speed,tuple(objects))


def physical(a, rec, proof):
    need(type(proof) is ActionSet and proof.key==rec.key and proof.batch==a.batch,
         'menu_identity')
    pairs=None
    if proof.certified is None:
        need(proof.actions is None, 'unknown_menu')
    else:
        need(proof.certified is True and type(proof.actions) is tuple, 'menu_status')
        # Only compare complete witnesses. Output the actual supplied pairs.
        expected={(s,o) for s in rec.slots for o in rec.outside}
        seen=set()
        verified=[]
        for action in proof.actions:
            need(type(action) is Swap and action.kind=='R' and
                 token(action.outgoing) and token(action.incoming), 'kind')
            key=(action.outgoing,action.incoming)
            need(key in expected and key not in seen, 'pair')
            after=(rec.ego,)+tuple(s for s in rec.slots if s!=action.outgoing)+(action.incoming,)
            need(type(action.consumed) is tuple and action.consumed==after, 'consumed')
            seen.add(key)
            verified.append(key)
        need(seen==expected, 'coverage')
        pairs=tuple(verified)
    return h.Menu(rec.key,'WOMD','DenseTNT',len(rec.slots)+len(rec.outside),
                  rec.slots,rec.outside,pairs)


def adapt(authority, native, histories, proofs):
    """Consume toy native-order blocks once, emit the common history_d1 input."""
    positions=order(authority,native)
    need(type(histories) is tuple and type(proofs) is tuple and
         len(histories)==len(proofs)==len(native),'span')
    refs=[]; windows=[]; menus=[]; missing=[]
    for pos in positions:
        j=pos.native
        rec=native[j]
        w=past_window(authority,rec,histories[j])
        menu=physical(authority,rec,proofs[j])
        refs.append(h.Ref(rec.key,rec.ego,rec.slots+rec.outside))
        windows.append(w)
        menus.append(menu)
        if w.anchor_mps is None:
            missing.append((rec.key,'anchor_mps'))
        if menu.legal is None:
            missing.append((rec.key,'qualification'))
    c=h.Contract('WOMD','DenseTNT',.1,21,tuple(refs),True)
    return Ready(c,tuple(windows),tuple(menus),positions,tuple(missing))
