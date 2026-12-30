"""Wayformer nuPlan development. In-memory projections only, no file or scoring interface."""
from dataclasses import dataclass
from history_d1 import Contract, Ref, Menu, Window, exact, finite, text, unique, need


@dataclass(frozen=True)
class Eval:
    """One row before any mapping by window_id. Empty physical slots are None."""
    window_id: str
    recording_id: str
    vehicle_day: str
    slot_ids: tuple                 # first slot is ego
    candidate_ids: tuple
    ego_speed_t0_mps: object        # separate native scalar; None means missing


@dataclass(frozen=True)
class Batch:
    contract: Contract
    history: tuple
    menus: tuple
    eligible_keys: tuple
    unknown_keys: tuple

    def inputs(self):
        """Full support only. The caller retains the original objects."""
        return self.contract, self.history, self.menus


def _keys(keys, name):
    need(unique(keys), name + '-unique')
    raw = tuple(k.encode('utf-8') for k in keys)
    need(all(a < b for a, b in zip(raw, raw[1:])), name + '-order')


def _track(track, width):
    # Already masked in the common representation. Never interpolate or fill gaps.
    need(type(track) is tuple and len(track) == 21, 'track-length')
    valid = False
    for p in track:
        if p is None:
            continue
        need(type(p) is tuple and len(p) == width and finite(p[0]) and finite(p[1])
             and (width == 2 or p[2] is None or finite(p[2])), 'pose')
        valid = True
    need(valid, 'empty-track')


def _pairing(r, e, w, m):
    need(text(r.ego) and text(r.recording) and text(r.vehicle_day)
         and (e.recording_id, e.vehicle_day) == (r.recording, r.vehicle_day), 'coverage')
    need(type(e.slot_ids) is tuple and 1 <= len(e.slot_ids) <= 32
         and e.slot_ids[0] == r.ego == w.ego, 'ego-slot')
    selected = tuple(x for x in e.slot_ids[1:] if x is not None)
    outside = e.candidate_ids
    need(unique(outside) and unique(selected + outside) and r.ego not in selected + outside,
         'slot-candidate')
    need(unique(r.roster) and set(selected + outside) == set(r.roster), 'pool')
    need(type(w.others) is tuple and all(type(t) is tuple and len(t) == 2 for t in w.others)
         and tuple(t[0] for t in w.others) == r.roster, 'history-pool-order')
    need(type(w.seconds) is tuple and len(w.seconds) == 21 and w.seconds[-1] == 0
         and all(finite(t) and t <= 0 and abs(t - (i-20)*.1) <= 1e-10
                 for i, t in enumerate(w.seconds)), 'history-axis')
    _track(w.pose, 3)
    need(w.pose[-1] is not None and w.pose[-1][:2] == (0, 0), 'ego-anchor')
    for _, track in w.others:
        _track(track, 2)
    for v in (e.ego_speed_t0_mps, w.anchor_mps):
        need(v is None or (finite(v) and v >= 0), 'speed-value')
    need(w.anchor_mps == e.ego_speed_t0_mps, 'speed-mismatch')
    need((m.domain, m.model) == ('nuPlan_dev', 'Wayformer')
         and type(m.pre_count) is int and m.pre_count == len(r.roster)
         and (m.selected, m.outside) == (selected, outside), 'menu-identity')
    # Per-window independently validated physical menu or unknown. No inference
    # from the index, object count, number of outside candidates or a score.
    if m.legal is None:
        return None
    need(type(m.legal) is tuple, 'menu-format')
    full = len(selected) == 31 and bool(outside)
    if not full:
        need(m.legal == (), 'ineligible-action')
        return False
    need(len(m.legal) == 31 * len(outside), 'menu-coverage')
    inside_ids, outside_ids = set(selected), set(outside)
    seen = set()
    for pair in m.legal:
        need(type(pair) is tuple and len(pair) == 2 and all(map(text, pair))
             and pair[0] in inside_ids and pair[1] in outside_ids, 'menu-endpoints')
        need(pair not in seen, 'menu-duplicate')
        seen.add(pair)
    return True


def adapt(c, eval_windows, windows_index, history, menus, *,
          original_order, same_batch, full_pool, speed_source):
    """Use only independently attested, already isolated projections.

    c.ordered is the full reference in original order, independent of eval_windows.
    windows_index is its separately supplied replaceable key projection.
    menu.legal is None unless the original complete menu is independently known.
    The evidence flags model preconditions only. This function authenticates no source.
    """
    exact(c, Contract)
    need((c.domain, c.model) == ('nuPlan_dev', 'Wayformer'), 'cell')
    need(c.history_only is True and type(c.history_n) is int and c.history_n == 21
         and c.tick_s == .1, 'history-contract')
    need(original_order is True and same_batch is True and full_pool is True, 'support-proof')
    need(type(speed_source) is str and speed_source == 'ego_speed_t0_mps', 'speed-source')
    need(all(type(seq) is tuple for seq in (c.ordered, eval_windows, history, menus))
         and len(c.ordered) == len(eval_windows) == len(history) == len(menus) > 0, 'full-support')
    for seq, cls in ((c.ordered, Ref), (eval_windows, Eval), (history, Window), (menus, Menu)):
        for item in seq:
            exact(item, cls)
    keys = tuple(r.key for r in c.ordered)
    observed = tuple(e.window_id for e in eval_windows)
    _keys(keys, 'reference')
    _keys(observed, 'eval')
    _keys(windows_index, 'index')
    need(observed == keys and tuple(w.key for w in history) == keys
         and tuple(m.key for m in menus) == keys, 'key-alignment')
    need(set(windows_index) <= set(keys), 'index-support')
    by_recording, yes, unknown = {}, [], []
    for r, e, w, m in zip(c.ordered, eval_windows, history, menus):
        state = _pairing(r, e, w, m)
        need(by_recording.setdefault(r.recording, r.vehicle_day) == r.vehicle_day, 'recording-day')
        if state is None:
            unknown.append(r.key)
        elif state:
            yes.append(r.key)
    unresolved = set(unknown)
    need(tuple(k for k in windows_index if k not in unresolved) == tuple(yes), 'index-members')
    return Batch(c, history, menus, tuple(yes), tuple(unknown))
