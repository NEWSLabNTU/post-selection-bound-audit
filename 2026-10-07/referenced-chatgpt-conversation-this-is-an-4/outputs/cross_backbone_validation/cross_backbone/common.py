import csv
import hashlib
import json
from pathlib import Path

import numpy as np


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8-sig'))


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


def digest(value):
    return hashlib.sha256(json.dumps(clean(value), sort_keys=True, ensure_ascii=True,
                                    allow_nan=False).encode()).hexdigest()


def sha(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def write(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + '.partial')
    temporary.write_text(json.dumps(clean(value), ensure_ascii=False, indent=2,
                                    allow_nan=False), encoding='utf-8')
    temporary.replace(path)


def save_npz(path, **arrays):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + '.partial')
    with temporary.open('wb') as stream:
        np.savez_compressed(stream, **arrays)
    temporary.replace(path)


def load_npz(path):
    with np.load(path, allow_pickle=False) as bundle:
        return {k: bundle[k].copy() for k in bundle.files}


def write_csv(path, rows):
    require(bool(rows), 'Refuse empty research table')
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', newline='', encoding='utf-8-sig') as stream:
        fields = list(dict.fromkeys(k for row in rows for k in row))
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows([clean(row) for row in rows])


def config(path):
    c = read(path)
    require(c['K'] == {'SF': 18, 'WF': 19}, 'Preserve native SF18/WF19 budgets')
    t = c['training']
    require(t['updates'] == 100 and t['lr'] == .001 and t['weight_decay'] == .0001
            and t['pairs'] == 512 and t['epsilon_m'] == .00001 and t['clip'] == 5,
            'Phase-one baseline hyperparameters changed')
    require(t['normalization'] == 'LayerNorm184_only' and t['loss'] == 'BCE2RankNet',
            'Preserve latest baseline normalization/loss')
    require(c['metric'] == 'top_score_single_ego_xy_ADE_3s_30frames', 'Primary J changed')
    require(len(t['seeds']) >= 3 and len(set(t['seeds'])) == len(t['seeds']), 'Use >=3 unique seeds')
    for spec in c['models'].values():
        require(sha(spec['checkpoint']) == spec['checkpoint_sha256'], 'Frozen checkpoint changed')
        for name, key in (('vae_weights', 'vae_sha256'), ('z_stats', 'z_stats_sha256')):
            if name in spec:
                require(sha(spec[name]) == spec[key], 'Frozen VAE/statistics changed')
    return c


def identity(c):
    """All config/code changes invalidate committed artifacts, including source paths."""
    root = Path(__file__).absolute().parent
    code = {p.name: sha(p) for p in sorted(root.glob('*.py'))}
    return digest(dict(config=c, code=code))


def commit(path, contract, files, **extra):
    write(path, dict(contract=contract, files={str(p): sha(p) for p in files}, **extra))


def verify_commit(path, contract):
    record = read(path)
    require(record['contract'] == contract, 'Artifact contract changed: ' + str(path))
    for file, expected in record['files'].items():
        require(sha(file) == expected, 'Artifact changed: ' + file)
    return record
