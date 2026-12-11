"""Build one rehearsal adapter from a pinned census and three staged original-S0 extracts."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

from build_a_release import sha

SEEDS = (20261006, 20261007, 20261008)
BASE = b'CL436-A-base-v1\0'
NOISE = b'CL436-A-noise-v1\0' + b'20261204\0'


def sources(manifest, expected, fixture):
    if sha(manifest) != expected:
        raise ValueError('stage manifest digest')
    spec = json.loads(manifest.read_bytes())
    if spec['purpose'] != ('A-fixture' if fixture else 'A-staged-extracts'):
        raise ValueError('stage manifest purpose')

    def bound(record):
        part = Path(record['file'])
        path = manifest.parent / part
        if len(part.parts) != 1 or path.is_symlink() or sha(path) != record['sha256']:
            raise ValueError('staged leaf binding')
        return path

    census = json.loads(bound(spec['census']).read_bytes())
    ids = [r['id'] for r in census]
    if len(ids) != len(set(ids)) or any(not isinstance(w, str) or not w for w in ids):
        raise ValueError('census identities')
    if any(type(r['cached']) is not bool or not isinstance(r['track_ids'], list) or
           any(not isinstance(t, str) or not t for t in r['track_ids']) for r in census):
        raise ValueError('census class or annotation identity')
    cached = {r['id'] for r in census if r['cached']}
    if len(ids) - len(cached) != 9 or not cached or (not fixture and len(cached) != 5858):
        raise ValueError('census counts')
    if set(spec['original_s0']) != set(map(str, SEEDS)):
        raise ValueError('original seed set')
    originals = {}
    for seed in SEEDS:
        with np.load(bound(spec['original_s0'][str(seed)]), allow_pickle=False) as z:
            order, probs, top, traj = z['ids'], z['probs'], z['top1'], z['traj']
        if order.ndim != 1 or order.dtype.kind != 'U' or len(order) != len(cached) or set(order) != cached:
            raise ValueError('S0 scene identities')
        n = len(order)
        if (probs.ndim != 2 or probs.shape[0] != n or probs.shape[1] == 0 or top.shape != (n,) or
                top.dtype.kind not in 'iu' or traj.shape != (*probs.shape, 30, 2) or
                not np.isfinite(probs).all() or not np.isfinite(traj).all() or
                not np.array_equal(top, np.argmax(probs, axis=1))):
            raise ValueError('S0 arrays or first argmax')
        originals[seed] = dict(zip(order.tolist(), traj[np.arange(n), top].astype(np.float64)))
    return census, originals


def generate(manifest, expected, output, fixture=False):
    census, originals = sources(manifest, expected, fixture)
    cached = [r['id'] for r in census if r['cached']]
    rank = sorted(cached, key=lambda w: (hashlib.sha256(BASE + w.encode('utf-8')).digest(), w.encode('utf-8')))
    assignment = {w: SEEDS[i % 3] for i, w in enumerate(rank)}
    n = len(census)
    gt = np.full((n, 30, 2), np.nan, dtype=np.float64)
    frames = np.arange(1, 31, dtype=np.float64) / 10
    ann_ids, selections = [], []
    for i, row in enumerate(census):
        w = row['id']
        if row['cached']:
            seed = int.from_bytes(hashlib.sha256(NOISE + w.encode('utf-8')).digest(), 'big')
            u1, u2 = np.random.Generator(np.random.PCG64(seed)).random(2)
            angle = 2 * np.pi * u2
            gt[i] = originals[assignment[w]][w] + frames[:, None] * (0.5 + u1) * [np.cos(angle), np.sin(angle)]
        tracks = sorted(set(row['track_ids']), key=lambda t: t.encode('utf-8'))
        if row['cached'] and tracks:
            ann_ids.append(w)
            selections.append(json.dumps(tracks[:1], ensure_ascii=False))
    with output.open('xb') as f:
        np.savez(f, ids=np.array([r['id'] for r in census], dtype=str),
                 valid=np.ones((n, 30), dtype=np.uint8), gt=gt,
                 has_gt=np.array([r['cached'] for r in census], dtype=bool),
                 ann_ids=np.array(ann_ids, dtype=str), ann_selected=np.array(selections, dtype=str),
                 ann_unresolved=np.zeros(len(ann_ids), dtype=np.int64))
    return {'prenative': n, 'cached': len(cached), 'exceptions': n - len(cached), 'sha256': sha(output)}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('manifest', type=Path)
    parser.add_argument('sha256')
    parser.add_argument('output', type=Path)
    parser.add_argument('--fixture', action='store_true')
    args = parser.parse_args()
    print(json.dumps(generate(args.manifest, args.sha256, args.output, args.fixture), sort_keys=True))
