"""Cache and actions over native, history-only Wayformer row projections."""
from dataclasses import asdict, dataclass
from pathlib import Path
import re

import numpy as np

from .storage import array_sha, canonical, digest, file_sha, json_new, json_read, json_verified, npz_new, npz_read

K, SLOTS, PAST, ANCHOR, MODES, FUTURE = 31, 32, 21, 20, 6, 60
AGENT_FIELDS = ('obj_trajs', 'obj_trajs_mask', 'obj_trajs_pos', 'obj_trajs_last_pos')
MAP_FIELDS = ('map_polylines', 'map_polylines_mask', 'track_index_to_predict')
FUTURE_FIELDS = ('center_gt_trajs', 'center_gt_trajs_mask', 'center_gt_final_valid_idx',
                 'obj_trajs_future_state', 'obj_trajs_future_mask')
KEYS = ('recording_id', 'anchor_us', 'center_id')


@dataclass(frozen=True)
class Action:
    kind: str
    slot: int = -1
    candidate: int = -1


@dataclass(frozen=True)
class Window:
    key: dict
    vehicle_day: str
    coverage: str
    slot_ids: tuple
    candidate_ids: tuple
    s0: dict
    candidates: dict
    maps: dict

    @property
    def identity(self):
        return digest(canonical(self.key))

    @property
    def occupancy(self):
        return sum(x is not None for x in self.slot_ids) - 1

    @property
    def actions(self):
        return actions_for(self.slot_ids, self.candidate_ids)

    @property
    def history_sha256(self):
        return array_sha({**{'s0/' + k: v for k, v in self.s0.items()},
                          **{'candidate/' + k: v for k, v in self.candidates.items()},
                          **{'map/' + k: v for k, v in self.maps.items()}})


def validate_ids(slots, candidates):
    if len(slots) != SLOTS or not isinstance(slots[0], str) or not slots[0]:
        raise ValueError('Wayformer requires 32 slots with the target in slot 0')
    n = next((i for i, x in enumerate(slots) if x is None), SLOTS)
    active = slots[:n]
    if any(x is not None for x in slots[n:]) or any(not isinstance(x, str) or not x for x in active):
        raise ValueError('slot identities are not a compact occupied prefix')
    if len(set(active)) != n or any(not isinstance(x, str) or not x for x in candidates):
        raise ValueError('invalid or duplicate occupied identity')
    if tuple(sorted(set(candidates), key=lambda x: x.encode('utf-8'))) != tuple(candidates):
        raise ValueError('candidate identities must be unique and in UTF-8 byte order')
    if set(active) & set(candidates) or (candidates and n != SLOTS):
        raise ValueError('outside candidates require full native slots and disjoint identities')
    return n - 1


def actions_for(slots, candidates):
    occupied = validate_ids(slots, candidates)
    return (
        Action('S0'),
        *(Action('D', o) for o in range(1, occupied + 1)),
        *(Action('R', o, i) for o in range(1, occupied + 1) for i in range(len(candidates))),
    )


def action_key(window, action):
    key = asdict(action)
    key['object_id'] = window.slot_ids[action.slot] if action.slot >= 0 else None
    key['candidate_id'] = window.candidate_ids[action.candidate] if action.candidate >= 0 else None
    return key


def check_h5_identity(path, expected_sha256):
    if not re.fullmatch(r'[0-9a-f]{64}', expected_sha256):
        raise ValueError('H5 identity requires a pinned SHA-256')
    observed = file_sha(path)
    if observed != expected_sha256:
        raise ValueError(f'H5 identity differs: expected {expected_sha256}, observed {observed}')
    return observed


def read_history_group(group):
    """Explicit H5 whitelist. The caller supplies a previously bound read-only file/group."""
    return {key: np.asarray(group[key][()]) for key in AGENT_FIELDS + MAP_FIELDS}


def validate_window(window):
    ids = window.slot_ids
    n = validate_ids(ids, window.candidate_ids)
    if (set(window.key) != set(KEYS) or window.key['center_id'] != ids[0]
            or not isinstance(window.key['anchor_us'], int) or not window.key['recording_id']
            or not window.vehicle_day or window.coverage not in ('original', 'filled')):
        raise ValueError('invalid native window metadata')
    if set(window.s0) != set(AGENT_FIELDS) or set(window.candidates) != set(AGENT_FIELDS):
        raise ValueError('agent history schema differs')
    if set(window.maps) != set(MAP_FIELDS):
        raise ValueError('map history schema differs')
    for field in AGENT_FIELDS:
        a, b = window.s0[field], window.candidates[field]
        if a.shape[0] != SLOTS or b.shape != (len(window.candidate_ids),) + a.shape[1:] or a.dtype != b.dtype:
            raise ValueError(f'history shape or dtype differs for {field}')
    if (window.s0['obj_trajs'].shape != (SLOTS, PAST, 39)
            or window.s0['obj_trajs_mask'].shape != (SLOTS, PAST)
            or window.s0['obj_trajs_pos'].shape != (SLOTS, PAST, 3)
            or window.s0['obj_trajs_last_pos'].shape != (SLOTS, 3)
            or window.s0['obj_trajs_mask'].dtype != np.bool_):
        raise ValueError('native Wayformer agent shapes differ')
    mask = window.s0['obj_trajs_mask']
    if (not mask[:n + 1].any(axis=1).all() or mask[n + 1:].any()
            or not window.candidates['obj_trajs_mask'].any(axis=1).all()):
        raise ValueError('history validity differs from slot or candidate identities')
    road, road_mask = (window.maps[k] for k in MAP_FIELDS[:2])
    target = window.maps['track_index_to_predict']
    if (road.ndim != 3 or road.shape[-1] != 29 or road.shape[0] != 384
            or road.shape[1] != 30 or road_mask.shape != road.shape[:-1]
            or road_mask.dtype != np.bool_ or target.shape != () or int(target) != 0
            or not np.issubdtype(target.dtype, np.integer)):
        raise ValueError('native Wayformer map shapes or target index differ')


def build_window(key, native_key, vehicle_day, coverage, slot_ids, native, historical_pool):
    """Bind native S0 to independent historically legal rows projected with the same anchor."""
    if key != native_key:
        raise ValueError('cached and independent anchors differ')
    s0 = {name: np.asarray(native[name]).copy() for name in AGENT_FIELDS}
    maps = {name: np.asarray(native[name]).copy() for name in MAP_FIELDS}
    maps['track_index_to_predict'] = maps['track_index_to_predict'].reshape(())
    for name, row in historical_pool.items():
        if not isinstance(name, str) or not name or set(row) != set(AGENT_FIELDS):
            raise ValueError('history pool row schema differs')
        for field in AGENT_FIELDS:
            if row[field].shape != s0[field].shape[1:] or row[field].dtype != s0[field].dtype:
                raise ValueError(f'independent history row differs in shape or dtype: {field}')
        if not row['obj_trajs_mask'].any():
            raise ValueError('history pool includes an all-invalid row')
    active = {x for x in slot_ids if x is not None}
    if not active.issubset(historical_pool):
        raise ValueError('native slots not found in the independent pool')
    candidates = tuple(sorted(set(historical_pool) - active, key=lambda x: x.encode('utf-8')))
    for i, name in enumerate(slot_ids):
        if name is None:
            continue
        for field in AGENT_FIELDS:
            if s0[field][i].tobytes() != historical_pool[name][field].tobytes():
                raise ValueError(f'independent S0 differs at {field} slot {i}')
    candidate_rows = {}
    for field in AGENT_FIELDS:
        if candidates:
            candidate_rows[field] = np.stack([historical_pool[name][field] for name in candidates])
        else:
            candidate_rows[field] = s0[field][:0].copy()
    window = Window(dict(key), vehicle_day, coverage, tuple(slot_ids), candidates, s0, candidate_rows, maps)
    validate_window(window)
    return window


def build_action(window, action):
    """Construct one native, compact deletion, or compact replacement action."""
    n = window.occupancy
    if action.kind == 'S0' and action.slot == action.candidate == -1:
        return dict(window.s0), window.slot_ids
    if not 1 <= action.slot <= n:
        raise ValueError('action slot is not an occupied non-target slot')
    if action.kind == 'D' and action.candidate == -1:
        swapped = False
    elif action.kind == 'R' and 0 <= action.candidate < len(window.candidate_ids) and n == K:
        swapped = True
    else:
        raise ValueError('illegal action')
    slot = action.slot
    ids = list(window.slot_ids)
    del ids[slot]
    ids.append(window.candidate_ids[action.candidate] if swapped else None)
    result = {}
    for name in AGENT_FIELDS:
        src = window.s0[name]
        dst = np.empty_like(src)
        dst[:slot] = src[:slot]
        dst[slot:-1] = src[slot + 1:]
        dst[-1] = window.candidates[name][action.candidate] if swapped else 0
        result[name] = dst
    return result, tuple(ids)


def input_sha(window, arrays, ids, map_sha=None):
    return digest(canonical((ids, array_sha(arrays), map_sha or array_sha(window.maps))))


def save_cache(directory, windows, bindings):
    directory = Path(directory)
    directory.mkdir()
    required = {'h5_sha256', 'window_manifest_sha256', 'projection_sha256', 'source_sha256'}
    if set(bindings) != required or any(not re.fullmatch(r'[0-9a-f]{64}', x) for x in bindings.values()):
        raise ValueError('cache provenance must bind H5, ordered windows, projection, and source bytes')
    rows, seen = [], set()
    for window in windows:
        validate_window(window)
        wid = window.identity
        if wid in seen:
            raise ValueError('duplicate window key')
        seen.add(wid)
        path = directory / (wid + '.npz')
        npz_new(path, {**{'s0_' + k: v for k, v in window.s0.items()},
                       **{'cand_' + k: v for k, v in window.candidates.items()},
                       **window.maps})
        rows.append(dict(window_id=wid, key=window.key, vehicle_day=window.vehicle_day,
                         coverage=window.coverage, slot_ids=window.slot_ids, candidate_ids=window.candidate_ids,
                         shard_sha256=file_sha(path), history_sha256=window.history_sha256))
    if not rows:
        raise ValueError('empty cache')
    json_new(directory / 'INDEX.json', dict(schema='cl787-history-v1', K=K, slots=SLOTS,
                                           bindings=bindings, windows=rows))
    return file_sha(directory / 'INDEX.json')


def load_cache_index(directory, expected=None):
    path = Path(directory) / 'INDEX.json'
    index = json_verified(path, expected) if expected is not None else json_read(path)
    if index['K'] != K or index['slots'] != SLOTS or index['schema'] != 'cl787-history-v1':
        raise ValueError('wrong cache slot count or schema')
    seen = set()
    for row in index['windows']:
        wid = row['window_id']
        if wid != digest(canonical(row['key'])) or wid in seen:
            raise ValueError('duplicate or mismatched cache window key')
        seen.add(wid)
    if not seen:
        raise ValueError('empty cache index')
    return index


def load_window(directory, row):
    wid = row['window_id']
    if not re.fullmatch(r'[0-9a-f]{64}', wid) or wid != digest(canonical(row['key'])):
        raise ValueError('unbound window key')
    values = npz_read(Path(directory) / (wid + '.npz'), row['shard_sha256'])
    window = Window(row['key'], row['vehicle_day'], row['coverage'],
                    tuple(row['slot_ids']), tuple(row['candidate_ids']),
                    {name: values['s0_' + name] for name in AGENT_FIELDS},
                    {name: values['cand_' + name] for name in AGENT_FIELDS},
                    {name: values[name] for name in MAP_FIELDS})
    validate_window(window)
    if window.history_sha256 != row['history_sha256']:
        raise ValueError('cached history identity differs')
    return window
