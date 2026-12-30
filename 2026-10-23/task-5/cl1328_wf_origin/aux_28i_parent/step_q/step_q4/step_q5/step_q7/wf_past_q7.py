"""Wayformer WOMD A04. A pure reader in the authenticated history-only loan.

No filesystem or credential handling. The original custodian binds the order,
batch, masks, member integrity, original clock and legal witnesses independently.
Values come from read-only P5X columns. No complete cache or ledger is an input.
Use the same module instances as bridge_q5.link() and wf_a04_28h.
"""
from math import hypot, isfinite
from hashlib import sha256
import json
from typing import NamedTuple

import numpy as np
import history_d1 as h
import route_h as route
import wf_a04_28h as wf

need = wf.require


class Locator(NamedTuple):
    key: wf.Key                       # recording_id, anchor_us, center_id, window_id
    vehicle_day: str
    coverage: str
    slot_ids: tuple
    candidate_ids: tuple
    shard_sha256: str
    history_sha256: str
    original_seconds: object = None   # independent, pre-float32, historical ticks only


class Index(NamedTuple):
    scope: object
    cache_sha256: str
    rows: tuple                       # signed order, no sort or subset


class Block(NamedTuple):
    mask: np.ndarray                  # read-only obj_trajs_mask, slot or candidate
    at: object                        # read-only obj_trajs.__getitem__((row, frame, column))


class Past(NamedTuple):
    scope: object
    cache_sha256: str
    ordinal: int
    window_id: str
    shard_sha256: str
    history_sha256: str
    track_index_to_predict: int
    s0: Block
    cand: Block


def _pin(v):
    return type(v) is str and len(v) == 64 and all(ch in '0123456789abcdef' for ch in v)


def _ordered(original, index):
    # Check the entire independent order and all pools before requesting a member.
    h.exact(original, h.Contract)
    need((original.domain, original.model) == ('WOMD', 'Wayformer') and
         original.history_only is True and original.tick_s == .1 and
         type(original.history_n) is int and original.history_n == 21, 'contract')
    need(type(index) is Index and _pin(index.cache_sha256) and
         type(index.rows) is type(original.ordered) is tuple and
         0 < len(index.rows) == len(original.ordered), 'coverage')
    previous = None
    for ref, loc in zip(original.ordered, index.rows):
        h.exact(ref, h.Ref)
        need(type(loc) is Locator and type(loc.key) is wf.Key, 'index-row')
        key = loc.key
        need(h.text(key.recording_id) and h.text(key.center_id) and
             type(key.anchor_us) is int and loc.coverage == 'original' and
             key.recording_id == loc.vehicle_day == ref.key and key.center_id == ref.ego and
             ref.recording is None and ref.vehicle_day is None, 'source-key')
        encoded = key.recording_id.encode('utf-8')
        need(previous is None or previous < encoded, 'scene-order')
        previous = encoded
        body = dict(recording_id=ref.key, anchor_us=key.anchor_us, center_id=ref.ego)
        b = json.dumps(body, sort_keys=True, ensure_ascii=False, allow_nan=False,
                       separators=(',', ':')).encode('utf-8')
        need(sha256(b).hexdigest() == key.window_id and _pin(loc.shard_sha256)
             and _pin(loc.history_sha256), 'cache-key')
        slots, outside = loc.slot_ids, loc.candidate_ids
        need(type(slots) is type(outside) is tuple and len(slots) == 32, 'slot-layout')
        live = tuple(v for v in slots if v is not None)
        need(live and live[0] == ref.ego and slots == live + (None,)*(32-len(live)) and
             (not outside or len(live) == 32) and h.unique(live+outside) and
             tuple(sorted(outside, key=str.encode)) == outside, 'pool-layout')
        need(h.unique(ref.roster) and set(ref.roster) == set(live[1:]+outside), 'precut-pool')


def _number(value):
    need((type(value) in (int, float) or isinstance(value, np.floating))
         and isfinite(value), 'finite-scalar')
    return float(value)


def _block(block, ids, times, speed_allowed, native):
    need(type(block) is Block and callable(block.at) and type(block.mask) is np.ndarray
         and block.mask.shape == (len(ids), 21) and block.mask.dtype == np.bool_
         and not block.mask.flags.writeable, 'mask')
    out, speed = [], None
    for j, identity in enumerate(ids):
        valid = tuple(map(bool, block.mask[j]))
        need(any(valid) == (identity is not None), 'mask-occupancy')
        if identity is None:
            out.append(None)
            continue
        ego = native and j == 0
        need(not ego or valid[20], 'ego-anchor')
        samples = []
        for t, present in enumerate(valid):
            if not present:
                samples.append(None)
                continue
            clock = _number(block.at((j,t,32)))
            need(clock == float(np.float32(clock)), 'clock-storage')
            if times[t] is None:
                times[t] = clock
            need(clock == times[t], 'clock-disagreement')
            x, y = _number(block.at((j,t,0))), _number(block.at((j,t,1)))
            if not ego:
                samples.append((x, y))
                continue
            sn, cs = block.at((j,t,33)), block.at((j,t,34))
            samples.append(h.from_cl162(x, y, None if sn is None else _number(sn),
                                        None if cs is None else _number(cs)))
            if t == 20 and speed_allowed:
                vx, vy = block.at((j,t,35)), block.at((j,t,36))
                if vx is not None and vy is not None:
                    speed = hypot(_number(vx), _number(vy))
        out.append(wf.Track(identity, valid, tuple(samples)))
    return tuple(out), speed


def _frame(loc, past, allow_speed):
    need(type(past.track_index_to_predict) is int and past.track_index_to_predict == 0, 'centre')
    seen = [None]*21
    s0, speed = _block(past.s0, loc.slot_ids, seen, allow_speed, True)
    outside, _ = _block(past.cand, loc.candidate_ids, seen, False, False)
    origin = loc.original_seconds
    if origin is None:
        need(None not in seen, 'unobserved-time')
        origin = tuple(seen)
    else:
        need(type(origin) is tuple and len(origin) == 21, 'time-witness')
        origin = tuple(map(_number, origin))
        need(all(b is None or b == float(np.float32(a)) for a,b in zip(origin, seen)),
             'time-witness')
    need(round(origin[-1] * 1e6) == loc.key.anchor_us, 'anchor-us')
    seconds = tuple(v - origin[-1] for v in origin)
    # The unchanged history() clock test rejects a rounded/off-grid series.
    return wf.Frame(loc.key, 0, seconds, s0, outside, speed)


def _project(target, source, proof, original, index, borrow, actions):
    route.validate(target)
    route.validate(source)
    need(type(index) is Index and type(index.scope) is route.Scope and
         target == source == index.scope and (target.domain, target.model) ==
         ('WOMD', 'Wayformer'), 'bound-cell')
    need(not set(route.absent(proof)).intersection(
         ('ordered','main_view','all_windows','full_pool','history_only')), 'history-evidence')
    need(callable(borrow) and (callable(actions) if proof.legal_basis else actions is None),
         'access-scope')
    _ordered(original, index)
    windows, menus = [], []
    for i,(ref, loc) in enumerate(zip(original.ordered, index.rows)):
        key = loc.key
        past = borrow(i, key.window_id)
        need(type(past) is Past and type(past.ordinal) is int and
             type(past.scope) is route.Scope and (past.scope, past.cache_sha256, past.ordinal,
             past.window_id, past.shard_sha256, past.history_sha256) ==
             (source, index.cache_sha256, i, key.window_id, loc.shard_sha256,
              loc.history_sha256), 'member-binding')
        r = wf.RefRow(key, loc.slot_ids, loc.candidate_ids, ref.roster)
        selected = tuple(v for v in loc.slot_ids[1:] if v is not None)
        frame = _frame(loc, past, proof.anchor_source)
        windows.append(wf.history(r, frame, selected, r.candidates))
        past = None  # release the view before requesting any further row
        opt = actions(i, key.window_id) if proof.legal_basis else wf.Options(key, None, None)
        need(type(opt) is wf.Options and type(opt.key) is wf.Key and
             type(opt.key.anchor_us) is int and opt.key == key, 'menu-window')
        menus.append(wf.menu(r, opt, selected, r.candidates, target))
    return original, tuple(windows), tuple(menus)


def read_inputs(target, source, proof, original, index, borrow, actions):
    """Loan callback for the full original WOMD cell, before the common A04 consumer."""
    need(type(index) is Index and type(index.rows) is tuple and len(index.rows) == 5858,
         'full-evaluation')
    return _project(target, source, proof, original, index, borrow, actions)
