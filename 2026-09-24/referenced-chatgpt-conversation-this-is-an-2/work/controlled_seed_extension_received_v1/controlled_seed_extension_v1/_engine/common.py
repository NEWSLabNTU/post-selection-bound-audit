"""Small, portable persistence and strict input-validation helpers."""
import csv
import hashlib
import json
from pathlib import Path

import numpy as np


def read_json(path):
    return json.loads(Path(path).read_text(encoding='utf-8-sig'))


def clean(x):
    if isinstance(x, dict):
        return {str(k): clean(v) for k, v in x.items()}
    if isinstance(x, (list, tuple, np.ndarray)):
        return [clean(v) for v in x]
    if isinstance(x, np.generic):
        return clean(x.item())
    if isinstance(x, float) and not np.isfinite(x):
        return None
    return x


def digest_json(x):
    return hashlib.sha256(json.dumps(clean(x), sort_keys=True,
                         ensure_ascii=False, allow_nan=False).encode()).hexdigest()


def write_json(path, x):
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    temp = p.with_suffix(p.suffix + '.tmp')
    temp.write_text(json.dumps(clean(x), ensure_ascii=False, indent=2,
                              allow_nan=False), encoding='utf-8')
    temp.replace(p)


def write_csv(path, rows):
    rows = [clean(r) for r in rows]
    if not rows:
        raise ValueError('Do not publish an empty result table')
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    fields = list(dict.fromkeys(k for r in rows for k in r))
    temp = p.with_suffix(p.suffix + '.tmp')
    with temp.open('w', encoding='utf-8-sig', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    temp.replace(p)


def sha256(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as f:
        for b in iter(lambda: f.read(1024 * 1024), b''):
            h.update(b)
    return h.hexdigest()


def array_hash(a):
    a = np.ascontiguousarray(a)
    return hashlib.sha256(str((a.dtype.str, a.shape)).encode() + a.tobytes()).hexdigest()


def load_pool(path):
    p = Path(path)
    m = read_json(p.with_suffix('.json'))
    if m.get('schema') != 1 or sha256(p) != m['npz_sha256']:
        raise ValueError('Pool checksum/schema mismatch: ' + str(p))
    with np.load(p, allow_pickle=False) as z:
        a = {k: z[k] for k in z.files}
    n, k = m['N'], m['K']
    if k != 18 or m.get('ego_slots') != 1 or m.get('pipeline_config_NUM_AGENTS') != 19:
        raise ValueError('This protocol requires the audited K=18 + ego=1 pipeline')
    if m.get('pipeline_variant') != 'local_token_aware_ego_in_NUM_AGENTS':
        raise ValueError('Do not mix upstream K=19 pools with this local K=18 pilot')
    if a['pool'].shape != (n, 20, 9) or a['ego'].shape != (20, 9):
        raise ValueError('Unexpected history/feature shapes')
    if a['labels'].ndim != 2 or a['labels'].shape[0] != 30 or a['labels'].shape[1] < 2:
        raise ValueError('Expected fixed 30-step ego-local XY target')
    tokens = m['agent_tokens']
    if len(tokens) != n or len(set(tokens)) != n or 'ego' in tokens:
        raise ValueError('Missing, duplicate or invalid track tokens')
    for key in ('pool', 'ego', 'matrix', 'labels', 'baseline_agents', 'dist2'):
        if not np.isfinite(a[key]).all():
            raise ValueError('Nonfinite pool input: ' + key)
    if a['dist2'].shape != (n,) or np.any(np.diff(a['dist2']) < 0):
        raise ValueError('Pool must preserve the original persisted full distance order')
    base = np.concatenate([a['ego'][None], a['pool'][:k]])
    if not np.array_equal(base, a['baseline_agents']):
        raise ValueError('Persisted S0 does not equal canonical baseline prefix')
    if not m.get('baseline_tensor_equal') or not m.get('baseline_tokens_equal'):
        raise ValueError('Original baseline extraction has not passed both checks')
    if m.get('baseline_tokens') != ['ego'] + tokens[:k]:
        raise ValueError('Baseline track identities differ from canonical pool prefix')
    if m.get('scene_id') != p.stem:
        raise ValueError('Filename and scene identity disagree')
    return a, m


def validate_panel(panel_path, pools):
    panel = read_json(panel_path)
    unsigned = {k: v for k, v in panel.items() if k != 'signature'}
    if digest_json(unsigned) != panel.get('signature'):
        raise ValueError('Panel manifest has been edited; create a new version')
    if panel.get('protocol') != 'oracle_transfer_r1_v1':
        raise ValueError('Unexpected panel protocol')
    entries = panel['entries']
    if len({e['scene_id'] for e in entries}) != len(entries) or not entries:
        raise ValueError('Duplicate/empty pilot panel')
    for e in entries:
        path = Path(pools) / (e['scene_id'] + '.npz')
        if sha256(path) != e['pool_sha256'] or sha256(path.with_suffix('.json')) != e['metadata_sha256']:
            raise ValueError('Panel inputs changed: ' + e['scene_id'])
        _, m = load_pool(path)
        if (m['N'], m['K']) != (e['N'], e['K']) or m['N'] <= m['K']:
            raise ValueError('Cardinality changed: ' + e['scene_id'])
    return panel


def align_matrix(D, out_tokens, in_tokens, metadata):
    """Align by explicit identities, never by the source matrix's row position."""
    D = np.asarray(D, dtype=np.float64)
    outs, ins = list(map(str, out_tokens)), list(map(str, in_tokens))
    k = metadata['K']
    expected_out = metadata['agent_tokens'][:k]
    expected_in = metadata['agent_tokens'][k:]
    if len(set(outs)) != len(outs) or len(set(ins)) != len(ins):
        raise ValueError('Duplicate matrix track identities')
    if set(outs) != set(expected_out) or set(ins) != set(expected_in):
        raise ValueError('Gain matrix omits eligible agents or contains foreign tokens')
    if D.shape != (len(outs), len(ins)) or not np.isfinite(D).all():
        raise ValueError('Incomplete or nonfinite gain matrix')
    return D[np.ix_([outs.index(t) for t in expected_out],
                    [ins.index(t) for t in expected_in])]
