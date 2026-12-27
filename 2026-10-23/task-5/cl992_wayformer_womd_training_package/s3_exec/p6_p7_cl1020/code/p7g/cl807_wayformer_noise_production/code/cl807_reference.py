"""Independent, ID-keyed reference for the controls. No production-input imports."""

import numpy as np


FIELDS = ('obj_trajs', 'obj_trajs_mask', 'obj_trajs_pos', 'obj_trajs_last_pos')
EXPERIMENTS = {'N1': 1, 'N1b': 3, 'N2': 2}


def bitwise(actual, expected):
    return (actual.shape == expected.shape and actual.dtype == expected.dtype
            and actual.tobytes(order='C') == expected.tobytes(order='C'))


def verified_fields(actual, expected, context):
    for field, wanted in expected.items():
        value = actual[field]
        if not bitwise(value, wanted):
            raise ValueError(f'{context}: bytes differ for {field}')


def reference_keys(window, method):
    count = sum(agent is not None for agent in window.slot_ids[1:])
    L = len(window.candidate_ids)
    if method != 'N2':
        return list(range(count * L))
    keys = [{'kind': 'S0', 'slot': -1, 'candidate': -1, 'object_id': None, 'candidate_id': None}]
    for o in range(1, count + 1):
        keys.append({'kind': 'D', 'slot': o, 'candidate': -1, 'object_id': window.slot_ids[o], 'candidate_id': None})
    for o in range(1, count + 1):
        for i, name in enumerate(window.candidate_ids):
            keys.append({'kind': 'R', 'slot': o, 'candidate': i, 'object_id': window.slot_ids[o], 'candidate_id': name})
    return keys


def reference_offsets(method, amplitude_index, ordinal, k, L, radius):
    count = {'N1': k * L, 'N1b': k * k * L, 'N2': k + L}[method]
    rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence(
        (20261117, EXPERIMENTS[method], amplitude_index, ordinal))))
    # Independent allocation and angle arithmetic. Each u consumes one RNG draw.
    angle = rng.random(count) * (2 * np.pi)
    return np.column_stack((np.cos(angle) * np.float64(radius), np.sin(angle) * np.float64(radius)))


def sort_reference(fields, ids):
    """Stable scalar comparison from native xy arithmetic, independent of production argsort."""
    valid = fields['obj_trajs_mask'][:, -1]
    xy = fields['obj_trajs'][:, -1, :2]
    rho = np.sqrt(xy[:, 0] * xy[:, 0] + xy[:, 1] * xy[:, 1])
    positions = list(range(1, len(ids)))
    positions.sort(key=lambda i: (2, 0.) if ids[i] is None else
                   ((0, float(rho[i])) if bool(valid[i]) else (1, 0.)))
    return [0, *positions]


def translated(row, delta):
    result = {field: buffer.copy() for field, buffer in row.items()}
    if delta is not None:
        valid = result['obj_trajs_mask'].astype(np.bool_)
        for field in ('obj_trajs', 'obj_trajs_pos'):
            buffer = result[field]
            original = row[field][valid, :2]
            buffer[valid, :2] = np.asarray(original, dtype=np.float64) + delta
        result['obj_trajs_last_pos'][:2] = np.asarray(row['obj_trajs_last_pos'][:2], dtype=np.float64) + delta
    return result


class IndependentWindow:
    def __init__(self, window, method, a, ordinal, amplitude):
        self.window, self.method = window, method
        self.keys = reference_keys(window, method)
        self.slot_ids, self.outside_ids = window.slot_ids, window.candidate_ids
        self.k = sum(agent is not None for agent in self.slot_ids[1:])
        self.L = len(self.outside_ids)
        self.deltas = reference_offsets(method, a, ordinal, self.k, self.L, amplitude) if amplitude else None
        self.native = {name: {f: window.s0[f][i] for f in FIELDS}
                       for i, name in enumerate(self.slot_ids) if name is not None}
        self.outside = {name: {f: window.candidates[f][i] for f in FIELDS} for i, name in enumerate(self.outside_ids)}
        if method == 'N2':
            self.settled = dict(self.native)
            for i, name in enumerate(self.slot_ids[1:self.k + 1], 1):
                self.settled[name] = translated(self.native[name], self.delta(i - 1))
            for i, name in enumerate(self.outside_ids):
                self.settled[name] = translated(self.outside[name], self.delta(self.k + i))

    def delta(self, index):
        return None if self.deltas is None else self.deltas[index]

    def moves(self, start=0, stop=None):
        if self.method == 'N2':
            for i, name in enumerate(self.slot_ids[1:self.k + 1], 1):
                yield ('native', i, name), self.delta(i - 1)
            for i, name in enumerate(self.outside_ids):
                yield ('candidate', i, name), self.delta(self.k + i)
            return
        for q in range(start, len(self.keys) if stop is None else stop):
            if self.method == 'N1':
                slot = 1 + q // self.L
                yield (q, slot, self.slot_ids[slot]), self.delta(q)
            else:
                for slot in range(1, self.k + 1):
                    yield (q, slot, self.slot_ids[slot]), self.delta(q * self.k + slot - 1)

    def row(self, index):
        ids = list(self.slot_ids)
        if self.method == 'N2':
            key = self.keys[index]
            positions = list(range(len(ids)))
            if key['kind'] != 'S0':
                del ids[key['slot']]
                del positions[key['slot']]
                positions.append(None)
                if key['kind'] == 'D':
                    ids.append(None)
                else:
                    ids.append(key['candidate_id'])
            arrays = {f: np.zeros_like(self.window.s0[f]) for f in FIELDS}
            for i, (name, position) in enumerate(zip(ids, positions)):
                if name is not None:
                    for field in FIELDS:
                        arrays[field][i] = self.settled[name][field]
                elif position is not None:
                    for field in FIELDS:
                        arrays[field][i] = self.window.s0[field][position]
            return arrays, tuple(ids)
        arrays = {field: self.window.s0[field].copy() for field in FIELDS}
        for (_, slot, name), delta in self.moves(index, index + 1):
            shifted = translated(self.native[name], delta)
            for field in FIELDS:
                arrays[field][slot] = shifted[field]
        return arrays, tuple(ids)

    def batch(self, start, stop):
        rows = [self.row(i) for i in range(start, stop)]
        r_fields = {field: np.stack([x[field] for x, _ in rows]) for field in FIELDS}
        r_ids = tuple(ids for _, ids in rows)
        orders = [sort_reference(x, ids) for x, ids in rows]
        s_fields = {field: np.stack([x[field][order] for (x, _), order in zip(rows, orders)]) for field in FIELDS}
        s_ids = tuple(tuple(ids[i] for i in order) for (_, ids), order in zip(rows, orders))
        return (r_fields, r_ids), (s_fields, s_ids), sum(tuple(p) != tuple(range(len(p))) for p in orders)
