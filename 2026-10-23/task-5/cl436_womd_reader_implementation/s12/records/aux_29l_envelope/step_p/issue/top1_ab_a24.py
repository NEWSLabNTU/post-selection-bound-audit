"""Join approved, in-memory original AutoBot bytes to the 29P A24 adapter."""
from hashlib import sha256
import io
import json
from pathlib import PurePosixPath
import re

import numpy as np

from autobot_a24_29p import Block, SeedInput, common

need = common.need


def _digest(buf):
    return sha256(buf).hexdigest()


def _match(buf, pin, label):
    need(type(buf) is bytes and _digest(buf) == pin, label)


def _unique(items):
    out = {}
    for k, v in items:
        need(k not in out, 'index-duplicate-field')
        out[k] = v
    return out


def _member(name):
    need(type(name) is str, 'index-member')
    p = PurePosixPath(name)
    need(len(p.parts) == 2 and p.parts[0] == 'w' and name == p.as_posix()
         and re.fullmatch(r'[A-Za-z0-9_.-]+\.npz', p.name)
         and '..' not in p.name
         and not re.match(r'(?i)^(store_|reduced|truth|labels?|scores?)', p.name), 'index-member')
    return name


def _index(raw, pin):
    _match(raw, pin, 'index-sha')
    entries = json.loads(raw, object_pairs_hook=_unique)
    need(type(entries) is list, 'index-shape')
    result, names, superset = {}, set(), set()
    for row in entries:
        need(type(row) is dict and set(row) == {'scenario_id', 'superset_index', 'file', 'sha256', 'actions'},
             'index-fields')
        key, j, pin, actions = (row[k] for k in ('scenario_id', 'superset_index', 'sha256', 'actions'))
        name = _member(row['file'])
        need(type(key) is str and key and key not in result and name not in names
             and type(j) is int and j >= 0 and j not in superset
             and type(pin) is str and re.fullmatch('[0-9a-f]{64}', pin)
             and type(actions) is int and actions > 0, 'index-row')
        result[key] = row
        names.add(name)
        superset.add(j)
    return result


def _stored_errors(raw, pin, ordered_sha, windows):
    _match(raw, pin, 'error-store-sha')
    with np.load(io.BytesIO(raw), allow_pickle=False) as pack:
        encoded, offsets, values = (pack[k] for k in ('window_ids_json', 'offsets', 'top1_ade'))
    need(encoded.ndim == 1 and encoded.dtype == np.uint8, 'error-keys-encoding')
    keys = json.loads(encoded.tobytes())
    need(type(keys) is list and all(type(k) is str and k for k in keys)
         and len(set(keys)) == len(keys) and set(keys) == set(windows), 'error-coverage')
    # This encoding is the formal INPUT_STATUS digest, distinct from the administrative common-axis hash.
    encoded_keys = json.dumps(keys, ensure_ascii=False, separators=(',', ':')).encode('utf-8')
    need(_digest(encoded_keys) == ordered_sha, 'error-original-ordered-ids')
    need(values.ndim == 1 and values.dtype.kind in 'iuf' and offsets.dtype.kind in 'iu'
         and offsets.shape == (len(keys) + 1,) and int(offsets[0]) == 0
         and int(offsets[-1]) == len(values), 'error-offset-shape')
    starts = {}
    for i, key in enumerate(keys):
        left, right = int(offsets[i]), int(offsets[i + 1])
        need(right - left == windows[key].action_count, 'error-full-menu-size')
        starts[key] = left
    return starts, values


def _top1(raw, record, window, physical):
    _match(raw, record['sha256'], 'forward-shard-sha')
    n, l, total = window.occupied, window.outside, window.action_count
    layout = [(0, -1, -1)]
    layout.extend((1, o, -1) for o in range(1, n + 1))
    layout.extend((2, o, i) for o in range(1, n + 1) for i in range(l))
    with np.load(io.BytesIO(raw), allow_pickle=False) as pack:
        action = tuple(pack[k] for k in ('a_type', 'o_slot', 'i_index'))
        need(all(col.dtype.kind in 'iu' and col.shape == (total,) for col in action)
             and np.array_equal(np.column_stack(action), np.asarray(layout)), 'forward-physical-layout')
        traj, probs, stored_top = (pack[k] for k in ('traj', 'probs', 'top1'))
    need(traj.shape == (total, 6, 30, 2) and traj.dtype.kind == 'f'
         and probs.shape == (total, 6) and probs.dtype.kind == 'f'
         and stored_top.shape == (total,) and stored_top.dtype.kind in 'iu', 'forward-shapes')
    pos = np.asarray(physical, dtype=np.intp)
    admitted = probs[pos]
    need(np.isfinite(admitted).all(), 'forward-probability')
    first = np.argmax(admitted, axis=1)
    need(np.array_equal(first, stored_top[pos]), 'forward-top1-first-max')
    xy = np.asarray(traj[pos, first], dtype=np.float64)
    need(np.isfinite(xy).all(), 'forward-chosen-trajectory')
    return xy


def prepare_seed(source, scope, seed, *, index_raw, index_sha, error_raw, error_sha,
                 error_ordered_sha, superset_by_key, take_admitted_shard):
    """Return one seed input. The callback grants one approved INDEX member at a time.

    The caller binds source, scope, index and store authorization before intake.
    INDEX metadata and independent superset projection are compared here. No file
    opener, grant substitution, or source discovery is implemented in this module.
    """
    need(scope.route == 'top1' and seed in source.seeds and callable(take_admitted_shard), 'source-route')
    windows = {w.key: w for w in scope.windows}
    need(tuple(windows) == source.keys and len(windows) == len(scope.windows)
         and set(superset_by_key) == set(windows), 'source-scope')
    index = _index(index_raw, index_sha)
    for key, w in windows.items():
        common.physical('AutoBot', w)
        need(key in index and type(superset_by_key[key]) is int
             and index[key]['superset_index'] == superset_by_key[key]
             and index[key]['actions'] == w.action_count + w.occupied, 'index-window-binding')
    starts, errors = _stored_errors(error_raw, error_sha, error_ordered_sha, windows)

    def blocks(prediction):
        for key, w in windows.items():
            if not w.eligible:
                continue
            physical = common.physical('AutoBot', w)
            stamp = (source.batch, source.model, source.version, seed, key, w.fold, w.menu_ref)
            if prediction:
                rec = index[key]
                raw = take_admitted_shard(seed, key, rec['file'], rec['sha256'])
                values = _top1(raw, rec, w, physical)
            else:
                values = errors[starts[key] + np.asarray(physical, dtype=np.intp)]
            yield Block(stamp, physical, values)

    return SeedInput(seed, source.passed[source.seeds.index(seed)], blocks(False), blocks(True))
