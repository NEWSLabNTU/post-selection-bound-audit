"""AutoBot's independent, caller-admitted, label-free P12 input.

The source callback is the custodian's restricted one-read capability. This
module does not resolve a host path, import a reader, or start a computation.
"""

import csv
import hashlib
import io
import json
import re
import zipfile
from dataclasses import dataclass
from pathlib import PurePosixPath

import numpy as np


SEEDS = (20261006, 20261007, 20261008)
FORWARD = dict.fromkeys(SEEDS[:2], 'c293f2506615cf7721044a24b84f471290d1d5744ebaa98bbfb07644444e0d21')
FORWARD[SEEDS[2]] = '1ba435b13441ab0a93792f1731942d6863289211609dcecbd564e5f48dc53b07'
FEATURE_WRITER = '3e3383f56c7bec8f6c9d7f9d8b02c2e69d5b063ec130808bd0b1107dc1b5e481'
HEX = re.compile(r'[0-9a-f]{64}')
SHARD_COLUMNS = ('traj', 'probs', 'top1', 'a_type', 'o_slot', 'i_index',
                 'order_traj', 'order_probs', 'order_top1', 'full_s0')
CTX_FIELDS = ('last_x', 'last_y', 'vavg_x', 'vavg_y', 'dist_last', 'dist_min', 'dist_mean',
              'type_vehicle', 'type_pedestrian', 'type_cyclist', 'speed_last2', 'path_rate',
              'heading_sin', 'heading_cos', 'valid_frac', 'time_span')
CTX_UNITS = ('m', 'm', 'm/s', 'm/s', 'm', 'm', 'm', '1', '1', '1', 'm/s', 'm/s', '1', '1', '1', 's')
EGO = (('ego_speed_last2', 'm/s'), ('ego_path_len', 'm'))
CONTEXT = tuple((f'mean_h{i:02d}_{name}', unit)
                for i, (name, unit) in enumerate(zip(CTX_FIELDS, CTX_UNITS), 1)) + EGO
COUNTS = (('N_w_div_100', '1'), ('L_w_div_100', '1'), ('v0', 'm/s'))
S0_COLUMNS = (*((f's0_prob_{i}', '1') for i in range(6)), ('s0_prob_gap', '1'),
              *((f's0_top1_{axis}_{t}s', 'm') for t in (1, 2, 3) for axis in ('x', 'y')),
              ('s0_endpoint_sd_x', 'm'), ('s0_endpoint_sd_y', 'm'))
HISTORY = ('scenario_id', *(name for name, _ in EGO + COUNTS), 'N_w', 'L_w',
           *(f'ctx_{name}' for name, _ in CONTEXT))
VIEWS = {'all': EGO + COUNTS + S0_COLUMNS, 'replacement': CONTEXT + COUNTS + S0_COLUMNS}


class InputError(ValueError):
    """A bounded refusal code, without identifiers, paths or values."""


def need(condition, message):
    if not condition:
        raise InputError(message)


@dataclass(frozen=True)
class Permit:
    role: str
    sha256: str
    first_read_sha256: str
    producer_sha256: str
    whole_file_label_free: bool


class AdmittedBuffers:
    def __init__(self, permits, read_once):
        self._permits = dict(permits)
        self._read = read_once
        self._spent = set()

    def get(self, seed, name, role, producer, expected=None):
        shared = {'folds': 'FOLDS_WOMD.csv', 'history': 'FEATURES_WOMD_HISTORY.csv'}
        original = {'header': 'HEADER.json', 'index': 'INDEX.json', 'identities': 'ACTION_IDENTITIES.jsonl',
                    's0_features': f'FEATURES_WOMD_S0_s{seed}.csv'}
        if role == 'shard':
            need(seed in SEEDS and _shard_name(name) == name, 'member_scope')
        else:
            need((seed is None and shared.get(role) == name)
                 or (seed in SEEDS and original.get(role) == name), 'member_scope')
        key = (seed, name)
        permit = self._permits.get(key)
        need(isinstance(permit, Permit) and permit.role == role
             and permit.whole_file_label_free is True and permit.producer_sha256 == producer,
             'whole_member_admission')
        need(type(permit.sha256) is str and HEX.fullmatch(permit.sha256) and permit.sha256 == permit.first_read_sha256
             and (expected is None or permit.sha256 == expected), 'member_binding')
        need(key not in self._spent, 'member_already_read')
        self._spent.add(key)
        raw = self._read(*key)
        need(type(raw) is bytes and hashlib.sha256(raw).hexdigest() == permit.sha256, 'member_digest')
        return raw


def original_fold(key):
    return int.from_bytes(hashlib.sha256(('womd-fold-v1|' + key).encode('utf-8')).digest(), 'big') % 5


def _unique_fields(pairs):
    data = dict(pairs)
    need(len(data) == len(pairs), 'duplicate_json_field')
    return data


def _json(raw):
    return json.loads(raw, object_pairs_hook=_unique_fields)


def _csv(raw, columns):
    table = csv.reader(io.StringIO(raw.decode('utf-8'), newline=''), strict=True)
    need(tuple(next(table, ())) == columns, 'csv_columns')
    for row in table:
        need(len(row) == len(columns), 'csv_row_width')
        yield dict(zip(columns, row))


def _axis(sequence):
    need(type(sequence) is tuple and sequence and all(type(x) is str and x for x in sequence)
         and len(set(sequence)) == len(sequence), 'axis_shape')
    return sequence


def _ordered(rows, axis):
    need(tuple(row['scenario_id'] for row in rows) == axis, 'scenario_order')


def _feature_numbers(row, columns):
    values = [row[name] for name in columns]
    need(all(v != '' for v in values), 'feature_missing')
    try:
        numbers = np.array(values, dtype=np.float64)
    except ValueError:
        raise InputError('feature_numeric') from None
    need(np.isfinite(numbers).all(), 'feature_nonfinite')
    return numbers


def load_folds(source, axis):
    axis = _axis(axis)
    raw = source.get(None, 'FOLDS_WOMD.csv', 'folds', FEATURE_WRITER)
    rows = list(_csv(raw, ('scenario_id', 'superset_index', 'fold')))
    _ordered(rows, axis)
    indices = tuple(int(r['superset_index']) for r in rows)
    folds = tuple(int(r['fold']) for r in rows)
    need(all(0 <= x for x in indices) and all(a < b for a, b in zip(indices, indices[1:])), 'superset_order')
    need(all(f == original_fold(key) for key, f in zip(axis, folds)), 'original_fold')
    return indices, folds


def _object_key(value):
    need(type(value) in (int, str) and value != '', 'object_id')
    try:
        return str(int(value))
    except ValueError:
        return value


def _menu(row):
    fields = {'scenario_id', 'superset_index', 'slot_ids', 'candidate_ids', 'action_ids', 'order_slots'}
    need(set(row) == fields, 'identity_fields')
    need(type(row['slot_ids']) is list and type(row['candidate_ids']) is list
         and type(row['action_ids']) is list, 'identity_types')
    slots = tuple(row['slot_ids'])
    outside = tuple(row['candidate_ids'])
    active = tuple(x for x in slots if x is not None)
    need(len(slots) == 15 and active and slots == active + (None,) * (15 - len(active)), 'slot_padding')
    need(not outside or len(active) == 15, 'replaceable_support')
    objects = tuple(map(_object_key, active + outside))
    need(len(set(objects)) == len(objects), 'duplicate_object')
    occupied = tuple(range(1, len(active)))
    need(tuple(row['order_slots']) == occupied, 'order_controls')
    wanted = ((0, -1, -1), *((1, o, -1) for o in occupied),
              *((2, o, j) for o in occupied for j in range(len(outside))))
    need(all(type(a) is list and len(a) == 3 and all(type(x) is int for x in a)
             for a in row['action_ids']), 'action_id_type')
    acts = tuple(map(tuple, row['action_ids']))
    need(acts == wanted, 'action_order')
    names = ('S0', 'D', 'R')
    physical = tuple((names[k], slots[o] if o >= 0 else None, outside[j] if j >= 0 else None)
                     for k, o, j in acts)
    return slots, outside, acts, physical, len(occupied)


def _shard_name(name):
    path = PurePosixPath(name)
    need(len(path.parts) == 2 and path.parts[0] == 'w' and path.as_posix() == name
         and re.fullmatch(r'[A-Za-z0-9_.-]+\.npz', path.name) and '..' not in path.name
         and not re.search(r'(?i)^(store_|reduced|truth|labels?|scores?)', path.name), 'shard_name')
    return name


def _top_m(raw, acts, controls):
    with zipfile.ZipFile(io.BytesIO(raw)) as pack:
        names = pack.namelist()
        need(sorted(names) == sorted(f'{x}.npy' for x in SHARD_COLUMNS), 'shard_columns')
    with np.load(io.BytesIO(raw), allow_pickle=False) as pack:
        trajectories, probs, top = (pack[x] for x in ('traj', 'probs', 'top1'))
        a = len(acts)
        need(trajectories.shape == (a, 6, 30, 2) and probs.shape == (a, 6)
             and top.shape == (a,) and top.dtype.kind in 'iu', 'shard_shape')
        need(trajectories.dtype.kind == probs.dtype.kind == 'f' and np.isfinite(trajectories).all()
             and np.isfinite(probs).all(), 'prediction_finite')
        need(np.array_equal(top, np.argmax(probs, axis=1)), 'top1_first_max')
        fields = tuple(pack[x] for x in ('a_type', 'o_slot', 'i_index'))
        need(all(x.shape == (a,) and x.dtype.kind in 'iu' for x in fields), 'shard_action_shape')
        need(np.array_equal(np.column_stack(fields), np.asarray(acts)), 'shard_action_order')
        full = pack['full_s0']
        need(full.shape == (6, 60, 5) and full.dtype == trajectories.dtype and
             full[:, :30, :2].tobytes() == trajectories[0].tobytes(), 'native_full_s0')
        order_traj, order_probs, order_top1 = (pack[x] for x in ('order_traj', 'order_probs', 'order_top1'))
        need(order_traj.shape == (controls, 6, 30, 2) and order_probs.shape == (controls, 6)
             and order_top1.shape == (controls,) and order_top1.dtype.kind in 'iu', 'order_control_shape')
        need(order_traj.dtype.kind == order_probs.dtype.kind == 'f'
             and np.isfinite(order_traj).all() and np.isfinite(order_probs).all()
             and np.array_equal(order_top1, np.argmax(order_probs, axis=1)), 'order_control_top1')
        return trajectories[np.arange(a), top.astype(np.intp)].astype(np.float64)


def load_prediction_rows(source, axis, cache_sha256, tools_sha256):
    """Read the admitted closed original ledger, preserving original fold and axis."""
    axis = _axis(axis)
    need(HEX.fullmatch(cache_sha256) and set(tools_sha256) == set(SEEDS)
         and all(HEX.fullmatch(x) for x in tools_sha256.values()), 'upstream_binding')
    indices, folds = load_folds(source, axis)
    batches = []
    for seed in SEEDS:
        producer = FORWARD[seed]
        header = _json(source.get(seed, 'HEADER.json', 'header', producer))
        need(header['seed'] == seed and header['store'] == 'xy30' and
             header['cache_index_sha256'] == cache_sha256 and
             header['tools_sha256'] == tools_sha256[seed], 'header_binding')
        index = _json(source.get(seed, 'INDEX.json', 'index', producer))
        identities = [_json(line) for line in source.get(seed, 'ACTION_IDENTITIES.jsonl', 'identities',
                                                         producer).splitlines()]
        _ordered(index, axis)
        _ordered(identities, axis)
        rows = []
        for at, (record, ident) in enumerate(zip(index, identities)):
            need(set(record) == {'scenario_id', 'superset_index', 'file', 'sha256', 'actions'}
                 and record['superset_index'] == ident['superset_index'] == indices[at], 'shard_index_binding')
            slots, outside, acts, physical, controls = _menu(ident)
            if batches:
                reference = batches[0][1][at]
                need((slots, outside, physical) == (reference['slots'], reference['outside'],
                      reference['actions']), 'cross_seed_menu')
            need(record['actions'] == len(acts) + controls, 'shard_action_support')
            name = _shard_name(record['file'])
            raw = source.get(seed, name, 'shard', producer, record['sha256'])
            rows.append(dict(key=axis[at], fold=folds[at], slots=slots, outside=outside,
                             actions=physical, top_m=_top_m(raw, acts, controls)))
        batches.append((str(seed)[-2:], tuple(rows)))
    return tuple(batches)


def load_features(source, axis, batches, *, feature_view):
    """Attach a declared original CL279 view. Blank context is never imputed."""
    axis = _axis(axis)
    need(feature_view in VIEWS, 'feature_view')
    need(tuple(label for label, _ in batches) == ('06', '07', '08'), 'seed_order')
    history = list(_csv(source.get(None, 'FEATURES_WOMD_HISTORY.csv', 'history', FEATURE_WRITER), HISTORY))
    _ordered(history, axis)
    columns = VIEWS[feature_view]
    output = []
    for seed, (tag, rows) in zip(SEEDS, batches):
        need(tuple(row['key'] for row in rows) == axis, 'feature_axis')
        spec = ('scenario_id', *(name for name, _ in S0_COLUMNS))
        summary = list(_csv(source.get(seed, f'FEATURES_WOMD_S0_s{seed}.csv', 's0_features',
                                       FEATURE_WRITER), spec))
        _ordered(summary, axis)
        block = []
        for row, hist, s0 in zip(rows, history, summary):
            outside = len(row['outside'])
            pool = sum(x is not None for x in row['slots'][1:]) + outside
            need(int(hist['L_w']) == outside and int(hist['N_w']) == pool
                 and float(hist['L_w_div_100']) == outside / 100
                 and float(hist['N_w_div_100']) == pool / 100, 'feature_pool')
            if feature_view == 'replacement':
                keys = (*(f'ctx_{name}' for name, _ in CONTEXT), *(name for name, _ in COUNTS))
            else:
                keys = tuple(name for name, _ in EGO + COUNTS)
            x = np.concatenate((_feature_numbers(hist, keys), _feature_numbers(s0, spec[1:])))
            block.append(dict(row, x=x))
        output.append((tag, tuple(block)))
    return dict(cell='AutoBot', axis=axis, columns=columns, seeds=tuple(output))


def load_autobot(source, axis, cache_sha256, tools_sha256, *, feature_view):
    """Return the common P12 memory contract for one explicitly chosen F0 view."""
    rows = load_prediction_rows(source, axis, cache_sha256, tools_sha256)
    return load_features(source, axis, rows, feature_view=feature_view)
