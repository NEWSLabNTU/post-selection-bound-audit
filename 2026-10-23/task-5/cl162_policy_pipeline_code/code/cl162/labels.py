"""CL162 label table: the single entry through which the policy pipeline touches labels, and the synthetic generator.

A label table is a directory:
  HEADER.json   {"format": "cl162-label-table-v1", "synthetic": true, "synthetic_marker": SYNTHETIC_MARKER, ...,
                 "binding": {feature manifest SHAs}, "arrays": {name: {"sha256", "shape", "dtype"}}}
  D.npy         float64 (3 systems, 3 metrics, n_oi)   replacement gain D_w(o, i), mm, feature row order
  Gdel.npy      float64 (3, 3, n_o)                    deletion gain G_del,w(o), mm, (widx, o) order
  JS0.npy       float64 (3, 3, n_eval)                 S0 loss J_w(S0), mm, eval_windows.csv order
  switch.npy    int8    (3, n_eval)                    1 if the exact Top-1 argmax swap switches the Top-1 mode, 0 if
                                                       not, -1 if the window has no positive argmax
systems = (20261006, 20261007, 20261008); metrics = (top1, pw, min6) = Top-1 ADE, probability-weighted ADE, minADE@6.

open_label_table() refuses every table whose header does not carry "synthetic": true and the exact marker.  This
candidate has no unlock path for real labels: a later dispatch must add it (CL162 constraint).
"""
import hashlib
import json
import os

import numpy as np

FORMAT = 'cl162-label-table-v1'
SYNTHETIC_MARKER = 'CL162-SYNTHETIC-LABELS-NOT-DERIVED-FROM-ANY-LEDGER'
SYSTEMS = (20261006, 20261007, 20261008)
METRICS = ('top1', 'pw', 'min6')
ARRAYS = ('D', 'Gdel', 'JS0', 'switch')
BINDING_FILES = ('index_oi.npy', 'eval_windows.csv', 'windows_index.csv', 'x_oi.npy', 'x_o.npy')
KINDS = {'noise': 1, 'planted': 2, 'heavy': 3}


class LabelRefused(RuntimeError):
    pass


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 22), b''):
            h.update(chunk)
    return h.hexdigest()


def feature_binding(feat_dir):
    with open(os.path.join(feat_dir, 'MANIFEST.json'), encoding='utf-8') as f:
        man = json.load(f)
    return {name: man[name]['sha256'] for name in BINDING_FILES}


def open_label_table(path, feat_dir):
    """The only label entry.  Returns {'header', 'D', 'Gdel', 'JS0', 'switch'} or raises LabelRefused."""
    hp = os.path.join(path, 'HEADER.json')
    if not os.path.isfile(hp):
        raise LabelRefused('no HEADER.json in %s' % path)
    with open(hp, encoding='utf-8') as f:
        header = json.load(f)
    if header.get('synthetic') is not True or header.get('synthetic_marker') != SYNTHETIC_MARKER:
        raise LabelRefused('label table header lacks the synthetic marker; this candidate refuses non-synthetic labels')
    if header.get('format') != FORMAT:
        raise LabelRefused('unknown label table format %r' % header.get('format'))
    if header.get('binding') != feature_binding(feat_dir):
        raise LabelRefused('label table is bound to a different feature table')
    out = {'header': header}
    for name in ARRAYS:
        p = os.path.join(path, name + '.npy')
        spec = header['arrays'][name]
        if sha256_file(p) != spec['sha256']:
            raise LabelRefused('%s.npy SHA differs from the header' % name)
        arr = np.load(p, allow_pickle=False)
        if list(arr.shape) != spec['shape'] or str(arr.dtype) != spec['dtype']:
            raise LabelRefused('%s.npy shape/dtype differs from the header' % name)
        out[name] = arr
    if not (np.isfinite(out['D']).all() and np.isfinite(out['Gdel']).all() and np.isfinite(out['JS0']).all()):
        raise LabelRefused('non-finite label (P3: stop, no filling)')
    return out


def write_label_table(path, arrays, header_extra, feat_dir):
    os.makedirs(path, exist_ok=False)
    header = {'format': FORMAT, 'synthetic': True, 'synthetic_marker': SYNTHETIC_MARKER, 'systems': list(SYSTEMS),
              'metrics': list(METRICS), 'binding': feature_binding(feat_dir), 'arrays': {}}
    header.update(header_extra)
    for name in ARRAYS:
        p = os.path.join(path, name + '.npy')
        np.save(p, arrays[name], allow_pickle=False)
        header['arrays'][name] = {'sha256': sha256_file(p), 'shape': list(arrays[name].shape),
                                  'dtype': str(arrays[name].dtype)}
    with open(os.path.join(path, 'HEADER.json'), 'w', encoding='utf-8') as f:
        json.dump(header, f, indent=1, sort_keys=True)
    return header


# ------------------------------------------------------------------------------------------------ synthetic
PLANTED = {
    # D = A1 tanh(z(c1)) + A2 z(c2) + A3 z(c3) * 1[z(c4) > 0] + B + N(0, SD); z = window-equal standardization
    'D': {'cols': ('hd05_dist_last', 'rank_ri_div_Nw', 'ho11_speed_last2', 'hi11_speed_last2'),
          'A': (30.0, -20.0, 15.0), 'B': -25.0, 'SD': 40.0},
    # G_del = A1 tanh(z(c1)) + A2 z(c2) + B + N(0, SD) on x(o)
    'G': {'cols': ('ho05_dist_last', 'ho11_speed_last2'), 'A': (25.0, -10.0), 'B': -20.0, 'SD': 30.0},
}


def _z(col, weights):
    m = float(np.sum(weights * col) / np.sum(weights))
    s = float(np.sqrt(np.sum(weights * (col - m) ** 2) / np.sum(weights)))
    return (col - m) / s


def make_synthetic(feat_dir, out_path, kind, seed):
    """Fixed-seed synthetic labels from the features; kinds: noise (a), planted (b), heavy (c)."""
    import csv
    from .features_v1 import X_OI_NAMES, X_O_NAMES
    if kind not in KINDS:
        raise ValueError(kind)
    with open(os.path.join(feat_dir, 'windows_index.csv'), newline='', encoding='utf-8') as f:
        win = list(csv.DictReader(f))
    with open(os.path.join(feat_dir, 'eval_windows.csv'), newline='', encoding='utf-8') as f:
        n_eval = sum(1 for _ in csv.DictReader(f))
    n_rows = [int(r['n_rows']) for r in win]
    n_oi, n_o = sum(n_rows), 14 * len(win)
    w_oi = np.concatenate([np.full(n, 1.0 / n) for n in n_rows])       # window-equal standardization weights
    w_o = np.full(n_o, 1.0 / 14)
    D = np.empty((3, 3, n_oi)); G = np.empty((3, 3, n_o)); J = np.empty((3, 3, n_eval)); S = np.empty((3, n_eval), np.int8)
    if kind == 'planted':
        X = np.load(os.path.join(feat_dir, 'x_oi.npy'), mmap_mode='r')
        P = PLANTED['D']
        z = [_z(np.asarray(X[:, X_OI_NAMES.index(c)], dtype=np.float64), w_oi) for c in P['cols']]
        fD = P['A'][0] * np.tanh(z[0]) + P['A'][1] * z[1] + P['A'][2] * z[2] * (z[3] > 0) + P['B']
        XO = np.load(os.path.join(feat_dir, 'x_o.npy'), mmap_mode='r')
        Q = PLANTED['G']
        zo = [_z(np.asarray(XO[:, X_O_NAMES.index(c)], dtype=np.float64), w_o) for c in Q['cols']]
        fG = Q['A'][0] * np.tanh(zo[0]) + Q['A'][1] * zo[1] + Q['B']
        del X, XO, z, zo
    for si in range(3):
        def rng(part):
            return np.random.Generator(np.random.PCG64(np.random.SeedSequence([seed, KINDS[kind], si, part])))
        if kind == 'noise':
            d1 = rng(1).normal(0.0, 40.0, n_oi)
            g1 = rng(2).normal(0.0, 30.0, n_o)
        elif kind == 'planted':
            d1 = fD + rng(1).normal(0.0, PLANTED['D']['SD'], n_oi)
            g1 = fG + rng(2).normal(0.0, PLANTED['G']['SD'], n_o)
        else:
            r1, r2 = rng(1), rng(2)
            d1 = 15.0 * r1.standard_t(2.0, n_oi) - 5.0
            big = r1.random(n_oi) < 0.001
            d1 = d1 + big * r1.uniform(300.0, 1500.0, n_oi)
            g1 = 10.0 * r2.standard_t(2.0, n_o) - 5.0
            bigg = r2.random(n_o) < 0.002
            g1 = g1 + bigg * r2.uniform(200.0, 800.0, n_o)
        D[si, 0] = d1
        D[si, 1] = 0.6 * d1 + rng(3).normal(0.0, 20.0, n_oi)
        D[si, 2] = 0.3 * d1 + rng(4).normal(0.0, 20.0, n_oi)
        G[si, 0] = g1
        G[si, 1] = 0.6 * g1 + rng(5).normal(0.0, 15.0, n_o)
        G[si, 2] = 0.3 * g1 + rng(6).normal(0.0, 15.0, n_o)
        j0 = 800.0 + 400.0 * np.abs(rng(7).normal(0.0, 1.0, n_eval))
        J[si, 0] = j0
        J[si, 1] = 1.1 * j0
        J[si, 2] = 0.5 * j0
        S[si] = (rng(8).random(n_eval) < 0.3).astype(np.int8)
    # switch = -1 where the window has no positive Top-1 argmax (H_w = 0)
    import csv as _csv
    with open(os.path.join(feat_dir, 'eval_windows.csv'), newline='', encoding='utf-8') as f:
        ev = list(_csv.DictReader(f))
    off = {int(r['widx']): (int(r['row_offset']), int(r['n_rows'])) for r in win}
    for si in range(3):
        for e, r in enumerate(ev):
            wi = int(r['widx'])
            if wi < 0:
                S[si, e] = -1
                continue
            a, n = off[wi]
            if float(D[si, 0, a:a + n].max()) <= 0.0:
                S[si, e] = -1
    header = {'generator': {'kind': kind, 'seed': seed, 'module': 'cl162.labels.make_synthetic',
                            'planted': PLANTED if kind == 'planted' else None,
                            'note': 'synthetic labels generated from label-free features with a fixed seed'}}
    return write_label_table(out_path, {'D': D, 'Gdel': G, 'JS0': J, 'switch': S}, header, feat_dir)


def main(argv=None):
    import argparse
    ap = argparse.ArgumentParser(description='CL162: write a synthetic label table')
    ap.add_argument('--features', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--kind', required=True, choices=sorted(KINDS))
    ap.add_argument('--seed', type=int, required=True)
    a = ap.parse_args(argv)
    h = make_synthetic(a.features, a.out, a.kind, a.seed)
    print(json.dumps({k: v['sha256'] for k, v in h['arrays'].items()}))


if __name__ == '__main__':
    main()
