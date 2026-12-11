"""Independently verify the rehearsal adapter against the staged S0 extracts."""
import argparse
from collections import Counter
import hashlib
import json
import math
from pathlib import Path

import numpy as np

from generate_a_inputs import sources, sha


def check(stage, stage_digest, adapter, adapter_digest, fixture=False):
    if sha(adapter) != adapter_digest:
        raise ValueError('adapter digest')
    census, original = sources(stage, stage_digest, fixture)
    cached = {row['id'] for row in census if row['cached']}
    ranking = sorted(cached, key=lambda w: (hashlib.sha256(b'CL436-A-base-v1\x00' + w.encode()).digest(),
                                            w.encode()))
    base_seed = {w: 20261006 + i % 3 for i, w in enumerate(ranking)}
    with np.load(adapter, allow_pickle=False) as z:
        expected = {'ids', 'valid', 'gt', 'has_gt', 'ann_ids', 'ann_selected', 'ann_unresolved'}
        if set(z.files) != expected or len(z.files) != len(expected):
            raise ValueError('adapter fields')
        d = {k: z[k] for k in expected}
    n = len(census)
    if d['ids'].tolist() != [row['id'] for row in census] or d['valid'].shape != (n, 30) or not (d['valid'] == 1).all():
        raise ValueError('adapter order or valid frames')
    gt = d['gt']
    if (gt.shape != (n, 30, 2) or gt.dtype != np.float64 or d['has_gt'].dtype != np.bool_
            or d['has_gt'].tolist() != [row['cached'] for row in census]):
        raise ValueError('adapter shape, dtype or target availability')
    ann = []
    max_endpoint_error = 0.0
    for i, row in enumerate(census):
        w = row['id']
        if w not in cached:
            if not np.isnan(gt[i]).all():
                raise ValueError('exception coordinates')
            continue
        raw = w.encode()
        noise = hashlib.sha256(b'CL436-A-noise-v1\x0020261204\x00' + raw).digest()
        if noise == hashlib.sha256(b'CL436-A-base-v1\x00' + raw).digest():
            raise ValueError('domain separation')
        rng = np.random.Generator(np.random.PCG64(int(noise.hex(), 16)))
        speed, angle = 0.5 + rng.random(), math.tau * rng.random()
        s0 = original[base_seed[w]][w]
        expected_track = np.array([[s0[j - 1, 0] + j / 10 * speed * math.cos(angle),
                                    s0[j - 1, 1] + j / 10 * speed * math.sin(angle)] for j in range(1, 31)])
        if not np.isfinite(gt[i]).all() or not np.allclose(gt[i], expected_track, rtol=0, atol=1e-10):
            raise ValueError('cached coordinates')
        delta = gt[i, -1] - s0[-1]
        err = abs(math.hypot(*delta) - 3.0 * speed)
        if err > 1e-10:
            raise ValueError('endpoint displacement')
        max_endpoint_error = max(max_endpoint_error, err)
        if row['track_ids']:
            ann.append((w, [min(row['track_ids'], key=lambda t: t.encode())], 0))
    if any(d[k].shape != (len(ann),) for k in ('ann_ids', 'ann_selected', 'ann_unresolved')):
        raise ValueError('adapter annotation lengths')
    observed = list(zip(d['ann_ids'].tolist(), map(json.loads, d['ann_selected'].tolist()),
                        d['ann_unresolved'].tolist()))
    if observed != ann or d['ann_unresolved'].dtype != np.int64:
        raise ValueError('adapter annotations')
    return {'status': 'pass', 'prenative': n, 'cached': len(cached), 'exceptions': n - len(cached),
            'base_counts': dict(Counter(base_seed.values())), 'max_endpoint_error_m': max_endpoint_error}


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('stage', type=Path)
    p.add_argument('stage_sha')
    p.add_argument('adapter', type=Path)
    p.add_argument('adapter_sha')
    p.add_argument('--fixture', action='store_true')
    args = p.parse_args()
    print(json.dumps(check(args.stage, args.stage_sha, args.adapter, args.adapter_sha, args.fixture), sort_keys=True))
