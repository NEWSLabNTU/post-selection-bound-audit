"""Portable persistence and provenance helpers (NumPy only)."""
import csv
import hashlib
import json
from pathlib import Path

import numpy as np

SCHEMA = 1
SOURCE_REVISION = 'f963a8d0d3bbb6aedde789d05acf1799cce59702'


def clean(value):
    if isinstance(value, dict):
        return {str(k): clean(v) for k, v in value.items()}
    if isinstance(value, (list, tuple, np.ndarray)):
        return [clean(v) for v in value]
    if isinstance(value, np.generic):
        return clean(value.item())
    if isinstance(value, float) and not np.isfinite(value):
        return None
    return value


def write_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + '.tmp')
    temporary.write_text(json.dumps(clean(value), ensure_ascii=False, indent=2,
                                    allow_nan=False), encoding='utf-8')
    temporary.replace(path)


def read_json(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def write_csv(path, rows):
    rows = [clean(row) for row in rows]
    keys = list(dict.fromkeys(k for row in rows for k in row))
    with Path(path).open('w', newline='', encoding='utf-8') as handle:
        writer = csv.DictWriter(handle, fieldnames=keys)
        writer.writeheader()
        writer.writerows(rows)


def sha256(path):
    digest = hashlib.sha256()
    with Path(path).open('rb') as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b''):
            digest.update(block)
    return digest.hexdigest()


def scene_seed(seed, scene_id):
    return (seed + int(hashlib.sha256(scene_id.encode()).hexdigest()[:8], 16)) % 2**32


def load_pool(path):
    path = Path(path)
    metadata = read_json(path.with_suffix('.json'))
    if metadata['schema'] != SCHEMA or sha256(path) != metadata['npz_sha256']:
        raise ValueError(f'Pool schema/hash mismatch: {path}')
    with np.load(path, allow_pickle=False) as source:
        arrays = {key: source[key] for key in source.files}
    n = len(arrays['pool'])
    if metadata['N'] != n or metadata['K'] <= 0:
        raise ValueError('Invalid pool cardinality or budget metadata')
    if arrays['pool'].ndim != 3 or arrays['pool'].shape[2] != 9:
        raise ValueError('Expected original [N,T,9] agent representation')
    if len(metadata['agent_tokens']) != n or len(set(metadata['agent_tokens'])) != n:
        raise ValueError('Missing or duplicate eligible track identities')
    for key in ('pool', 'ego', 'matrix', 'labels', 'baseline_agents', 'dist2'):
        if not np.isfinite(arrays[key]).all():
            raise ValueError(f'Nonfinite {key}; scene must be audited, not silently filtered')
    expected = np.concatenate([arrays['ego'][None], arrays['pool'][:metadata['K']]])
    if not np.array_equal(expected, arrays['baseline_agents']):
        raise ValueError('Persisted baseline differs from eligible-pool prefix')
    if np.any(np.diff(arrays['dist2']) < 0):
        raise ValueError('Pool is not in original distance order')
    return arrays, metadata
