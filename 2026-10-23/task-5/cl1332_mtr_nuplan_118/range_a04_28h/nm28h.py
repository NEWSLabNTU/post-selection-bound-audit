"""28H NM. In-memory projection for fictional nuPlan development fields only.

This module has no input reader. The caller supplies independent build, cache,
history and replacement projections. Symbols and attestations model evidence;
they neither verify signatures nor authorize a data source. No statistics here.
"""
from dataclasses import dataclass
import history_d1 as H


@dataclass(frozen=True)
class Key:
    window_id: str                # symbolic native canonical-key digest
    recording_id: str
    anchor_us: int
    center_id: str


@dataclass(frozen=True)
class Build:
    index: int
    key: Key
    input_token: str              # symbolic manifest and shard bindings
    history_token: str
    slot_ids: tuple               # physical S0 including ego and trailing padding
    cand_ids: tuple               # actual outside IDs in native order
    roster: tuple                 # independent full pre-cap order excluding ego
    n_slots: int                  # includes ego, excludes trailing padding
    n_candidates: int
    history_valid: int            # includes ego before truncation


@dataclass(frozen=True)
class Origin:
    batch: str
    domain: str
    model: str
    primary: bool
    ordered_all: bool             # independent full build order and key binding
    history_only: bool            # already isolated, never sliced from mixed data
    full_pool: bool
    ordered: tuple                # Build entries


@dataclass(frozen=True)
class CacheDay:
    batch: str
    key: Key
    vehicle_day: str              # supplied by the independent keyed cache index
    bound: bool


@dataclass(frozen=True)
class Track:
    object_id: object             # None only in unoccupied native slots
    obj_trajs: tuple              # ego: 0,1,33,34; other: 0,1 (projected columns)
    obj_trajs_mask: tuple         # separate Boolean slots, no gap filling


@dataclass(frozen=True)
class History:
    batch: str
    key: Key
    input_token: str
    history_token: str
    relative_ms: tuple            # nominal history grid, anchor included
    s0: tuple                     # Track per native slot
    cand: tuple                   # Track per outside candidate
    ego_speed_t0_mps: object      # native scalar if available, else None


@dataclass(frozen=True)
class Edit:
    o: int                        # physical occupied non-ego slot, zero-based
    i: int                        # zero-based candidate index
    post_ids: tuple               # independent post-edit witness


@dataclass(frozen=True)
class Replacements:
    batch: str
    key: Key
    domain: str
    model: str
    bound_pairs: object           # independent complete R identity pairs, or None
    edits: object                 # R-only projection in matching order, or None


_CELL = ('nuPlan_dev', 'MTR')
_MS = tuple(range(-2000, 1, 100))
_SECONDS = tuple(ms / 1000 for ms in _MS)
_SLOTS = 32


def _key(k):
    H.exact(k, Key)
    H.need(H.text(k.window_id) and H.text(k.recording_id) and
           type(k.anchor_us) is int and k.center_id == 'ego', 'build-key')
    return k.recording_id, k.anchor_us, k.center_id


def _support(b):
    slots, cand = b.slot_ids, b.cand_ids
    H.need(type(slots) is tuple and len(slots) == _SLOTS and
           type(b.n_slots) is int and 1 <= b.n_slots <= _SLOTS, 'slot-shape')
    active = slots[:b.n_slots]
    H.need(active[0] == b.key.center_id and H.unique(active) and
           all(x is None for x in slots[b.n_slots:]), 'native-prefix')
    H.need(H.unique(cand) and type(b.n_candidates) is int and
           b.n_candidates == len(cand), 'outside-shape')
    H.need(not cand or b.n_slots == _SLOTS, 'outside-before-full')
    H.need(tuple(sorted(cand, key=lambda s: s.encode('utf-8'))) == cand and
           set(active).isdisjoint(cand), 'outside-identity')
    participants = active[1:] + cand
    H.need(H.unique(b.roster) and set(b.roster) == set(participants),
           'pre-cap-roster')
    H.need(type(b.history_valid) is int and
           b.history_valid == len(b.roster) + 1 == b.n_slots + b.n_candidates,
           'pre-cap-size')
    return active[1:]


def _project(group, ids, tag):
    H.need(type(group) is tuple and len(group) == len(ids), tag + '-size')
    tracks = {}
    for identity, track in zip(ids, group):
        H.exact(track, Track)
        H.need(track.object_id == identity, tag + '-identity')
        mask, points = track.obj_trajs_mask, track.obj_trajs
        H.need(type(mask) is tuple and len(mask) == len(_MS) and
               all(type(v) is bool for v in mask), tag + '-mask')
        H.need(type(points) is tuple and len(points) == len(_MS), tag + '-grid')
        if identity is None:
            H.need(not any(mask), 'occupied-padding')
            continue
        H.need(any(mask), tag + '-empty')
        ego = identity == 'ego'
        path = []
        for valid, sample in zip(mask, points):
            if not valid:
                path.append(None)
                continue
            H.need(type(sample) is tuple and len(sample) == (4 if ego else 2),
                   tag + '-columns')
            path.append(H.from_cl162(*sample) if ego else H.xy(sample))
        tracks[identity] = tuple(path)
    return tracks


def _window(b, w):
    H.need(H.text(b.input_token) and H.text(b.history_token)
           and (w.input_token, w.history_token) == (b.input_token, b.history_token),
           'input-binding')
    H.need(type(w.relative_ms) is tuple and all(type(t) is int for t in w.relative_ms)
           and w.relative_ms == _MS, 'history-grid')
    tracks = _project(w.s0, b.slot_ids, 's0')
    tracks.update(_project(w.cand, b.cand_ids, 'cand'))
    pose = tracks.pop(b.key.center_id)
    H.need(pose[-1] is not None and pose[-1][:2] == (0, 0), 'ego-anchor')
    speed = w.ego_speed_t0_mps
    H.need(speed is None or (H.finite(speed) and speed >= 0), 'native-speed')
    # Names restore the independently receipted pool order, never a sorted window list.
    others = tuple((name, tracks[name]) for name in b.roster)
    return H.Window(b.key.window_id, b.key.center_id, _SECONDS, pose, speed, others)


def _legal(b, m):
    H.need((m.domain, m.model) == _CELL, 'menu-cell')
    if m.bound_pairs is None:
        H.need(m.edits is None, 'unbound-edits')
        return None
    H.need(type(m.bound_pairs) is tuple and type(m.edits) is tuple and
           len(m.bound_pairs) == len(m.edits), 'menu-coverage')
    result = []
    for pair, edit in zip(m.bound_pairs, m.edits):
        H.exact(edit, Edit)
        o, i = edit.o, edit.i
        H.need(type(o) is int and type(i) is int and
               1 <= o < b.n_slots and 0 <= i < b.n_candidates, 'R-index')
        incoming = b.cand_ids[i]
        H.need(type(pair) is tuple and pair == (b.slot_ids[o], incoming), 'R-identity')
        after = b.slot_ids[:o] + b.slot_ids[o+1:] + (incoming,)
        H.need(type(edit.post_ids) is tuple and edit.post_ids == after, 'R-post')
        result.append(pair)
    H.need(len(set(result)) == len(result), 'R-duplicate')
    return tuple(result)


def adapt_nm(origin, days, histories, replacements):
    """Return (Contract, tuple[Window], tuple[Menu]) in independent build order.

    All sequences have one position per original window. An unverified menu
    occupies its own position with both proof and edits absent. No sorting,
    subsetting, aggregation or I/O; any structural disagreement aborts the batch.
    """
    H.exact(origin, Origin)
    H.need((origin.domain, origin.model) == _CELL and H.text(origin.batch), 'NM-cell')
    H.need(origin.primary is True and origin.ordered_all is True, 'full-order')
    H.need(origin.history_only is True, 'pure-history')
    H.need(origin.full_pool is True, 'full-pool')
    ordered = origin.ordered
    H.need(type(ordered) is tuple and len(ordered) > 0 and
           all(type(rows) is tuple and len(rows) == len(ordered)
               for rows in (days, histories, replacements)), 'window-support')
    seen, ids = set(), set()
    refs, windows, menus = [], [], []
    for index, (b, d, w, m) in enumerate(zip(ordered, days, histories, replacements)):
        H.exact(b, Build)
        H.need(type(b.index) is int and index == b.index, 'build-index')
        k = b.key
        token = _key(k)
        H.need(token not in seen and k.window_id not in ids, 'duplicate-key')
        seen.add(token)
        ids.add(k.window_id)
        for row, record, name in ((d, CacheDay, 'day'), (w, History, 'history'),
                                  (m, Replacements, 'menu')):
            H.exact(row, record)
            H.need(row.batch == origin.batch, name + '-batch')
            _key(row.key)
            H.need(row.key == k, name + '-key')
        H.need(d.bound is True and H.text(d.vehicle_day), 'day-proof')
        selected = _support(b)
        refs.append(H.Ref(k.window_id, k.center_id, b.roster, k.recording_id, d.vehicle_day))
        windows.append(_window(b, w))
        menus.append(H.Menu(k.window_id, *_CELL, len(b.roster), selected,
                            b.cand_ids, _legal(b, m)))
    return H.Contract(*_CELL, 0.1, len(_MS), tuple(refs), True), tuple(windows), tuple(menus)
