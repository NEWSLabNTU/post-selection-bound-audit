"""Write and reopen independent full-output Wayformer ledgers."""
from pathlib import Path
import re

import numpy as np

from .adapter import validate_prediction
from .history import AGENT_FIELDS, K, SLOTS, action_key, actions_for, build_action, input_sha, load_cache_index, load_window
from .storage import array_sha, canonical, digest, file_sha, json_new, json_verified, npz_new, npz_read

PACKINGS = {'formal': 128, 'certificate': 1}


def batch_slices(count, packing):
    size = PACKINGS[packing]
    if count < 1:
        raise ValueError('a window must have its native action')
    return [(start, min(start + size, count)) for start in range(0, count, size)]


def code_sha256():
    base = Path(__file__).resolve().parent
    sources = [(path.name, file_sha(path)) for path in sorted(base.glob('*.py'))]
    return digest(canonical(sources))


def write_ledger(cache, destination, adapter, packing, *, expected_cache_sha256):
    cache, destination = Path(cache), Path(destination)
    index = load_cache_index(cache, expected_cache_sha256)
    identity = adapter.identity
    if (identity.get('model') != 'Wayformer' or identity.get('epoch') != 150
            or identity.get('precision') != 'float32/highest' or identity.get('deterministic') is not True
            or any(not re.fullmatch(r'[0-9a-f]{64}', identity.get(x, ''))
                   for x in ('checkpoint_sha256', 'config_sha256', 'source_sha256'))):
        raise ValueError('ledger requires the bound deterministic Wayformer evaluation identity')
    header = dict(schema='cl787-ledger-v1', packing=packing, batch_size=PACKINGS[packing],
                  model=identity, cache_sha256=expected_cache_sha256, code_sha256=code_sha256(),
                  K=K, slots=SLOTS, store='full')
    destination.mkdir()
    json_new(destination / 'HEADER.json', header)
    records = []
    for cached in index['windows']:
        window = load_window(cache, cached)
        actions = window.actions
        outputs, probabilities, top1s = [], [], []
        input_digests = []
        slices = batch_slices(len(actions), packing)
        map_digest = array_sha(window.maps)
        for start, stop in slices:
            group = [build_action(window, action) for action in actions[start:stop]]
            batch = {key: np.stack([arrays[key] for arrays, _ in group]) for key in AGENT_FIELDS}
            for key, a in window.maps.items():
                batch[key] = np.broadcast_to(a, (len(group),) + a.shape).copy()
            t, p, top = adapter.forward(batch)
            validate_prediction(t, p, top, len(group))
            outputs.append(t)
            probabilities.append(p)
            top1s.append(top)
            input_digests.extend(input_sha(window, arrays, ids, map_digest) for arrays, ids in group)
        file = destination / (window.identity + '.npz')
        npz_new(file, dict(trajectory=np.concatenate(outputs), probability=np.concatenate(probabilities),
                           top1=np.concatenate(top1s)))
        records.append(dict(window_id=window.identity, key=window.key, vehicle_day=window.vehicle_day,
                            slot_ids=window.slot_ids, candidate_ids=window.candidate_ids,
                            actions=[action_key(window, action) for action in actions],
                            input_sha256=input_digests, batches=[list(chunk) for chunk in slices],
                            shard_sha256=file_sha(file)))
    manifest = dict(header_sha256=file_sha(destination / 'HEADER.json'), windows=records)
    json_new(destination / 'INDEX.json', manifest)
    return file_sha(destination / 'INDEX.json')


class Ledger:
    def __init__(self, directory, expected_sha256):
        self.directory = Path(directory)
        index = self.directory / 'INDEX.json'
        self.sha256 = expected_sha256
        self.index = json_verified(index, expected_sha256)
        path = self.directory / 'HEADER.json'
        self.header = json_verified(path, self.index['header_sha256'])
        header = self.header
        if (header['schema'] != 'cl787-ledger-v1' or header['K'] != K or header['slots'] != SLOTS
                or header['store'] != 'full' or header['batch_size'] != PACKINGS.get(header['packing'])):
            raise ValueError('ledger header packing, slots, or storage disagrees')
        self.windows = self.index['windows']
        seen = set()
        for row in self.windows:
            wid = row['window_id']
            if wid != digest(canonical(row['key'])) or wid in seen:
                raise ValueError('ledger window key differs or repeats')
            seen.add(wid)
            slots, candidates = row['slot_ids'], row['candidate_ids']
            actions = actions_for(slots, candidates)
            expected = [
                dict(kind=a.kind, slot=a.slot, candidate=a.candidate,
                     object_id=slots[a.slot] if a.slot >= 0 else None,
                     candidate_id=candidates[a.candidate] if a.candidate >= 0 else None)
                for a in actions
            ]
            if row['actions'] != expected or (len(row['input_sha256']) != len(expected)
                    or any(not re.fullmatch(r'[0-9a-f]{64}', x) for x in row['input_sha256'])):
                raise ValueError('ledger action identities, count, order, or input hashes differ')
            if row['batches'] != [list(pair) for pair in batch_slices(len(actions), header['packing'])]:
                raise ValueError('recorded batches do not match the prescribed packing')
        if not seen:
            raise ValueError('empty ledger')

    def read_predictions(self, row):
        if not re.fullmatch(r'[0-9a-f]{64}', row['window_id']):
            raise ValueError('unbound ledger shard name')
        data = npz_read(self.directory / (row['window_id'] + '.npz'), row['shard_sha256'])
        values = data['trajectory'], data['probability'], data['top1']
        validate_prediction(*values, len(row['actions']))
        return values
