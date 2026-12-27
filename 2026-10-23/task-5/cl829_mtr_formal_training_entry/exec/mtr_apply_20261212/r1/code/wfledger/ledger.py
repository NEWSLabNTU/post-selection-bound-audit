"""MTR ledger reader with the interface of the Wayformer ledger class (wfledger/ledger.py), so the accepted scoring code keeps its calls.

A ledger produced by ledger_4090 (HEADER.json, LEDGER.jsonl, w/*.npz) gets an index folder beside it (tools index_mtr_ledger.py):
  index/HEADER.json   schema 'cl829-mtr-index-v1', packing, batch size, scientific model identity, cache digest, source digests
  index/INDEX.json    one row per window in the shape of the Wayformer index, plus the shard path
The ledger identity used everywhere is the SHA-256 of INDEX.json.  Design r10_r7 section 10.3: 64 query trajectories and probabilities,
the six NMS-kept queries in their returned order, Top-1 = highest probability, lowest query index at an exact tie."""
from pathlib import Path
import re

import numpy as np

from .history import K, SLOTS, actions_for
from .storage import canonical, digest, json_verified, npz_read

PACKINGS = {'formal': 128, 'certificate': 1}
QUERIES, KEPT, FRAMES = 64, 6, 30
PROBABILITY_TOLERANCE = 1e-6
SCHEMA = 'cl829-mtr-index-v1'
KINDS = {0: 'S0', 1: 'D', 2: 'R'}


class Prediction(tuple):
    """(trajectory, probability, top1) like the Wayformer reader; .kept holds the six kept query indices per action."""
    kept = None


def batch_slices(count, packing):
    size = PACKINGS[packing]
    if count < 1:
        raise ValueError('a window must have its native action')
    return [(start, min(start + size, count)) for start in range(0, count, size)]


def action_rows(slots, candidates):
    return [dict(kind=a.kind, slot=a.slot, candidate=a.candidate, object_id=slots[a.slot] if a.slot >= 0 else None,
                 candidate_id=candidates[a.candidate] if a.candidate >= 0 else None) for a in actions_for(slots, candidates)]


def validate_prediction(data, count):
    t, p, top, kept, kept_t = (data[k] for k in ('traj', 'probs', 'top1', 'kept_ids', 'kept_traj'))
    if (t.shape != (count, QUERIES, FRAMES, 2) or p.shape != (count, QUERIES) or top.shape != (count,) or kept.shape != (count, KEPT)
            or kept_t.shape != (count, KEPT, FRAMES, 2) or t.dtype != np.float32 or p.dtype != np.float32 or kept_t.dtype != np.float32
            or not np.issubdtype(top.dtype, np.integer) or not np.issubdtype(kept.dtype, np.integer)):
        raise ValueError('expected float32 64-query MTR predictions with six kept queries')
    if not np.isfinite(t).all() or not np.isfinite(p).all():
        raise ValueError('nonfinite prediction')
    if np.any(p < 0) or np.any(p > 1) or np.any(np.abs(p.sum(axis=1, dtype=np.float64) - 1) > PROBABILITY_TOLERANCE):
        raise ValueError('invalid 64-query probabilities')
    if not np.array_equal(np.argmax(p, axis=1), top):
        raise ValueError('Top-1 differs from the lowest index of the highest probability')
    row = np.arange(count)
    if (kept < 0).any() or (kept >= QUERIES).any() or (np.diff(np.sort(kept, axis=1), axis=1) == 0).any():
        raise ValueError('kept query identities are out of range or repeated')
    if kept_t.tobytes() != t[row[:, None], kept].tobytes():
        raise ValueError('kept trajectories differ from the stored queries')
    # 10.3 item 2: the model's highest-scored returned trajectory is a maximising query (the Top-1 itself when the maximum is unique).
    winner = kept[row, np.argmax(p[row[:, None], kept], axis=1)]
    if not np.array_equal(p[row, winner], p[row, top]):
        raise ValueError('the highest-scored kept query is not a maximising query')
    unique = (p == p[row, top][:, None]).sum(axis=1) == 1
    if not np.array_equal(winner[unique], top[unique]):
        raise ValueError('the highest-scored kept query differs from a unique Top-1')


class Ledger:
    def __init__(self, directory, expected_sha256):
        self.directory = Path(directory)
        self.sha256 = expected_sha256
        self.index = json_verified(self.directory / 'INDEX.json', expected_sha256)
        self.header = header = json_verified(self.directory / 'HEADER.json', self.index['header_sha256'])
        if (header['schema'] != SCHEMA or header['K'] != K or header['slots'] != SLOTS or header['queries'] != QUERIES
                or header['store'] != 'full' or header['batch_size'] != PACKINGS.get(header['packing'])):
            raise ValueError('ledger header packing, slots, queries, or storage disagrees')
        self.windows = self.index['windows']
        seen = set()
        for row in self.windows:
            wid = row['window_id']
            if wid != digest(canonical(row['key'])) or wid in seen:
                raise ValueError('ledger window key differs or repeats')
            seen.add(wid)
            expected = action_rows(row['slot_ids'], row['candidate_ids'])
            if row['actions'] != expected or (len(row['input_sha256']) != len(expected)
                    or any(not re.fullmatch(r'[0-9a-f]{64}', x) for x in row['input_sha256'])):
                raise ValueError('ledger action identities, count, order, or input hashes differ')
            if row['batches'] != [list(pair) for pair in batch_slices(len(expected), header['packing'])]:
                raise ValueError('recorded batches do not match the prescribed packing')
            if not re.fullmatch(r'w/[0-9a-f]{24}\.npz', row['file']):
                raise ValueError('unbound ledger shard name')
        if not seen:
            raise ValueError('empty ledger')

    def read_predictions(self, row):
        data = npz_read(self.directory.parent / row['file'], row['shard_sha256'])
        validate_prediction(data, len(row['actions']))
        kinds = [KINDS[int(k)] for k in data['a_type']]
        if ([(k, int(o), int(i)) for k, o, i in zip(kinds, data['o_slot'], data['i_index'])]
                != [(a['kind'], a['slot'], a['candidate']) for a in row['actions']]):
            raise ValueError('shard action rows differ from the index')
        out = Prediction((data['traj'], data['probs'], data['top1']))
        out.kept = data['kept_ids']
        return out
