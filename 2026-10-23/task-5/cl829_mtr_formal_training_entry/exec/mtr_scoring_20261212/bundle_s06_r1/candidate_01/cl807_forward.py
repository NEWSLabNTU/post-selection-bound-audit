"""Wayformer binding of CL286's input and forward path for versions R and S."""

from dataclasses import dataclass, replace

import numpy as np

from cl807_frozen import AMPS, EXP, build_noise_rows, draw_vectors, n_angles, noise_moves, shift_row
from wfledger.adapter import validate_prediction
from wfledger.history import AGENT_FIELDS, K, SLOTS, action_key, build_action, input_sha
from wfledger.ledger import batch_slices
from wfledger.storage import array_sha


METHODS = ('N1', 'N1b', 'N2')
VERSIONS = ('R', 'S')
PREDICTION_FIELDS = ('trajectory', 'probability', 'top1')


@dataclass(frozen=True)
class Draws:
    window: object
    method: str
    amplitude_index: int
    ordinal: int
    zero: bool = False

    def __post_init__(self):
        if self.method not in METHODS or self.amplitude_index not in range(len(AMPS[self.method])):
            raise ValueError('unknown registered method or amplitude ordinal')

    @property
    def amplitude(self):
        return 0.0 if self.zero else AMPS[self.method][self.amplitude_index]


@dataclass(frozen=True)
class Batch:
    start: int
    stop: int
    group: dict
    identities: tuple
    keys: tuple


def window_ordinals(rows):
    ordered = sorted((row['window_id'] for row in rows), key=lambda wid: wid.encode('utf-8'))
    if len(set(ordered)) != len(ordered):
        raise ValueError('repeated window identity')
    return {wid: ordinal for ordinal, wid in enumerate(ordered)}


def native_rank(fields, active):
    """Native norm in source precision, with the registered independent tie rule."""
    distance = np.linalg.norm(fields['obj_trajs'][:, 1:active + 1, -1, :2], axis=-1)
    valid = fields['obj_trajs_mask'][:, 1:active + 1, -1]
    if (not np.isfinite(distance[valid]).all()) or (distance[valid] >= 1e10).any():
        raise ValueError('valid native distances must precede the invalid sentinel')
    distance[~valid] = 1e10
    return distance


def stable_slots(fields, active):
    """Each action in a batch has the same number of occupied slots only for search."""
    slots = np.arange(SLOTS)
    if isinstance(active, int):
        result = np.broadcast_to(slots, (len(fields['obj_trajs']), SLOTS)).copy()
        result[:, 1:active + 1] = np.argsort(native_rank(fields, active), axis=1, kind='stable') + 1
        return result
    result = np.broadcast_to(slots, (len(active), SLOTS)).copy()
    for count in np.unique(active):
        selected = active == count
        view = {key: fields[key][selected] for key in ('obj_trajs', 'obj_trajs_mask')}
        result[selected, 1:count + 1] = np.argsort(native_rank(view, int(count)), axis=1, kind='stable') + 1
    return result


def sort_batch(fields, identities):
    active = np.array([sum(x is not None for x in ids) - 1 for ids in identities])
    permutation = stable_slots(fields, active)
    row = np.arange(len(identities))[:, None]
    ordered = {key: values[row, permutation] for key, values in fields.items()}
    ids = tuple(tuple(before[i] for i in order) for before, order in zip(identities, permutation))
    return ordered, ids


def expanded_maps(maps, size):
    # The immutable broadcast has the same shapes, values and dtypes as CL788's
    # copies. WayformerAdapter makes its required contiguous arrays on entry.
    return {key: np.broadcast_to(value, (size,) + value.shape) for key, value in maps.items()}


class Prepared:
    """One window/share. N2 vectors are consumed once before any action is built."""

    def __init__(self, draw, observe_vectors=None):
        self.draw = draw
        self.window = window = draw.window
        k, L = window.occupancy, len(window.candidate_ids)
        if L and k != K:
            raise ValueError('outside candidates require the full 31 non-target slots')
        self.k, self.L = k, L
        self.actions = window.actions if draw.method == 'N2' else ()
        self.count = len(self.actions) if self.actions else k * L
        count = n_angles(draw.method, k, L)
        self.vectors = None if draw.zero else draw_vectors(
            EXP[draw.method], draw.amplitude_index, draw.ordinal, count, draw.amplitude)
        self.observe_vectors = observe_vectors
        if draw.method == 'N2':
            native = {key: np.array(value, copy=True) for key, value in window.s0.items()}
            candidates = {key: np.array(value, copy=True) for key, value in window.candidates.items()}
            for part, arrays, ids, first, offset in (
                ('native', native, window.slot_ids[1:k + 1], 1, 0),
                ('candidate', candidates, window.candidate_ids, 0, k),
            ):
                for i, identity in enumerate(ids):
                    delta = None if self.vectors is None else self.vectors[offset + i]
                    if observe_vectors is not None:
                        observe_vectors((part, first + i, identity), delta)
                    shift_row(arrays, first + i, delta)
            self.shifted = replace(window, s0=native, candidates=candidates)

    def registered(self, start, stop):
        window = self.window
        if self.draw.method == 'N2':
            actions = self.actions[start:stop]
            group = [build_action(self.shifted, action) for action in actions]
            fields = {key: np.stack([arrays[key] for arrays, _ in group]) for key in AGENT_FIELDS}
            identities = tuple(ids for _, ids in group)
            keys = tuple(action_key(window, action) for action in actions)
        else:
            plan = []
            for q in range(start, stop):
                moves = noise_moves(self.draw.method, q, self.k, self.L, self.vectors)
                if self.observe_vectors is not None:
                    for slot, vector in moves:
                        self.observe_vectors((q, slot, window.slot_ids[slot]), vector)
                plan.append((q, moves))
            fields = build_noise_rows(window.s0, plan)
            identities = (window.slot_ids,) * (stop - start)
            keys = tuple(range(start, stop))
        return fields, identities, keys

    def batches(self, packing, version, mark=None):
        if version not in VERSIONS:
            raise ValueError('noise version must be R or S')
        if not self.count:
            return
        for start, stop in batch_slices(self.count, packing):
            fields, ids, keys = self.registered(start, stop)
            if mark is not None:
                mark(fields, ids, keys)
            if version == 'S':
                fields, ids = sort_batch(fields, ids)
            fields.update(expanded_maps(self.window.maps, stop - start))
            yield Batch(start, stop, fields, ids, keys)


def invoke(adapter, batch, *, validate=True):
    """The shared handoff, output order and validation for all search methods and versions."""
    result = adapter.forward(batch.group)
    if validate:
        validate_prediction(*result, batch.stop - batch.start)
    return result


def batch_input_hashes(window, batch, map_sha):
    return [input_sha(window, {name: batch.group[name][i] for name in AGENT_FIELDS}, ids, map_sha)
            for i, ids in enumerate(batch.identities)]


def predict_window(prepared, packing, version, adapter, *, marker=None, observe=None):
    window = prepared.window
    map_sha = array_sha(window.maps)
    starts, keys, digests, predictions = [], [], [], []
    for batch in prepared.batches(packing, version, mark=marker):
        prediction = invoke(adapter, batch)
        if observe is not None:
            observe(batch, prediction)
        starts.append([batch.start, batch.stop])
        keys.extend(batch.keys)
        digests.extend(batch_input_hashes(window, batch, map_sha))
        predictions.append(prediction)
    meta = dict(window_id=window.identity, keys=keys, input_sha256=digests, batches=starts,
                occupancy=prepared.k, L=prepared.L, n_angles=n_angles(prepared.draw.method, prepared.k, prepared.L))
    if not predictions:
        return meta, None
    result = {name: np.concatenate(values) for name, values in zip(PREDICTION_FIELDS, zip(*predictions))}
    return meta, prediction_storage(result, prepared.draw.method)


def prediction_storage(predictions, method):
    if method == 'N2':
        return predictions
    return {**predictions, 'trajectory': predictions['trajectory'][:, :, :30, :2].copy(order='C')}
