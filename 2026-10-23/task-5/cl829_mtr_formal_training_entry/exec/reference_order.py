"""Replay a bound reference cache's root and record order without opening HDF5."""

import hashlib
import json
import pickle
from pathlib import Path


def file_sha256(path):
    digest = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda: stream.read(2**20), b''):
            digest.update(block)
    return digest.hexdigest()


def canonical_line(row):
    return (json.dumps(row, ensure_ascii=False, sort_keys=True, separators=(',', ':')) + '\n').encode()


def read_root_manifest(path, expected_sha=None):
    path = Path(path)
    if path.resolve(strict=True) != path:
        raise ValueError(f'Noncanonical reference list: {path}')
    raw = path.read_bytes()
    actual = hashlib.sha256(raw).hexdigest()
    if expected_sha is not None and actual != expected_sha:
        raise ValueError(f'{path}: expected file-list SHA {expected_sha}, observed {actual}')
    listing = pickle.loads(raw)
    if not isinstance(listing, dict) or any(not isinstance(key, str) for key in listing):
        raise ValueError(f'Invalid reference list: {path}')
    return list(listing), actual


def replay(roots, order_seed, np):
    """Match BaseDataset.get_data_list: one legacy NumPy shuffle per root."""
    random = np.random.RandomState(order_seed)
    seen = set()
    for root in roots:
        records = list(root['keys'])
        if len(records) != root['h_count']:
            raise ValueError(f'{root["root_id"]}: expected {root["h_count"]} rows, observed {len(records)}')
        random.shuffle(records)
        for key in records[:root['max_data_num']]:
            if key in seen:
                raise ValueError(f'Duplicate reference record key: {key}')
            seen.add(key)
            yield {'root_id': root['root_id'], 'artifact_sha256': root['artifact_sha256'],
                   'h5_name': '0.h5', 'record_key': key}
