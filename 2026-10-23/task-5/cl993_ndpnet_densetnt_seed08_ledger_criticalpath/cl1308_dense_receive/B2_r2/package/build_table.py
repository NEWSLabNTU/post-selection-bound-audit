"""CL1148: the C-train table of one model and seed. Usage: python -B build_table.py <model> <seed> <out folder> <root> [root ...]
e = Top-1 - y in the record's raw-20 heading frame, first 30 future frames; Top-1 is the first maximum of the native scores. Records: raw 19, 20 and the first 30 future frames valid, v0 >= 0.5 m/s.
Cuts: numpy.quantile(v0, 0.1 ... 0.9, linear). Stratum: searchsorted(cuts, v0, side='right'). Value: per stratum, frame and component numpy.median. Fewer than 5 records or a non-finite value stops the program before anything is written.
Writes RECORDS_<model>_<seed>.npz (sealed), C_TRAIN_<model>_<seed>.npz with exactly cuts (9,) and values (10,30,2), float64, and C_TRAIN_<model>_<seed>_META.json, all read-only. Prints counts, v0 counts, PASS/FAIL and digests."""
import json, sys
from pathlib import Path

import numpy as np

import ctrain_lib as L


def table(v0, e):
    if not (np.isfinite(v0).all() and np.isfinite(e).all()):
        L.stop(9, 'a non-finite v0 or error; no table is written')
    cuts = np.quantile(v0, np.arange(1, 10) / 10, method='linear'); layer = np.searchsorted(cuts, v0, side='right'); n = np.bincount(layer, minlength=10)
    if n.min() < 5:
        L.stop(9, f'a stratum has {n.min()} records, fewer than 5; no table is written')
    values = np.stack([np.median(e[layer == k], axis=0) for k in range(10)])
    if not np.isfinite(values).all():
        L.stop(9, 'a non-finite table value; no table is written')
    return cuts, values, n


def pairing_ok(top, v0, shift=0):
    """Label-free: one second ahead the Top-1 must lie near v0 * 1 s along +x; its median distance must be below a third of the one with the records moved by one."""
    far = lambda p: float(np.median(np.hypot(p[:, 9, 0] - v0, p[:, 9, 1]))); p = np.roll(top, shift, 0)
    return far(p) * 3 < far(np.roll(top, shift + 1, 0)) if shift == 0 else far(p) * 3 < far(top)


def load(model, seed, roots):
    c, p = [], []
    for r in roots:
        a, b = L.OUT / 'common' / f'{r}.npz', L.OUT / 'pred' / model / str(seed) / f'{r}.npz'
        if not (L.finished(a) and L.finished(b)):
            L.stop(8, f'{r} is not finished')
        if L.SET == 'full_v1' and (len(roots) != 100 or json.loads(L.receipt(a).read_text())['limit'] is not None):
            L.stop(8, 'the full table needs 100 whole roots')
        a, b = np.load(a), np.load(b)
        if not (np.array_equal(a['scene'], b['scene']) and np.array_equal(a['sdc'], b['sdc'])):
            L.stop(8, f'{r}: the two files hold other records')
        c.append({k: a[k] for k in a.files}); p.append({k: b[k] for k in b.files})
    return ({k: np.concatenate([x[k] for x in c]) for k in c[0]}, {k: np.concatenate([x[k] for x in p]) for k in p[0]}, np.concatenate([np.full(len(x['sdc']), i) for i, x in enumerate(c)]))


def main():
    model, seed, out, roots = sys.argv[1], int(sys.argv[2]), Path(sys.argv[3]), sys.argv[4:]; roots = __import__('ego_arrays').all_roots() if roots == ['all'] else roots; L.data_path(out); out.mkdir(parents=True, exist_ok=True); L.free_gate(L.ROOT_FREE)
    c, p, root_index = load(model, seed, roots); n = len(c['sdc']); first = p['scores'].argmax(1)
    if not np.array_equal(first, p['top']):
        L.stop(8, 'the stored choice is not the first maximum')
    top = np.stack([L.to_heading(p['xy60'][i, first[i], :30], c['pose'][i]) for i in range(n)])
    ok = pairing_ok(top, c['v0']); print('CHECK pairing_and_axes', 'PASS' if ok else 'FAIL')
    if not ok:
        L.stop(8, 'predictions do not continue the record they are paired with')
    e = top - c['y']; use = c['selected'] & (c['v0'] >= 0.5); cuts, values, counts = table(c['v0'][use], e[use])
    rec = out / f'RECORDS_{model}_{seed}.npz'; tab = out / f'C_TRAIN_{model}_{seed}.npz'
    d1 = L.save_npz(rec, root_index=root_index, scene=c['scene'], sdc=c['sdc'], v0=c['v0'], selected=c['selected'], used=use, top1=top, e=e); d2 = L.save_npz(tab, cuts=cuts, values=values)
    L.save_json(out / f'C_TRAIN_{model}_{seed}_META.json', dict(model=model, seed=seed, roots=len(roots), first_root=roots[0], last_root=roots[-1], records=n, selected=int(c['selected'].sum()), used=int(use.sum()), per_stratum=counts.tolist(),
                v0_counts_1mps=L.histogram(c['v0'][use]), records_sha256=d1, table_sha256=d2, frame='heading frame at raw frame 20: +x forward, +y left; frames raw 21..50; metres', weight_sha256=L.WEIGHTS[(model, seed)][1],
                rule='quantile linear; searchsorted side right; median; v0 >= 0.5; fewer than 5 stops'))
    print('TABLE', model, seed, 'records', n, 'selected', int(c['selected'].sum()), 'used', int(use.sum())); print('PER_STRATUM', *counts.tolist()); print('V0_USED', *L.histogram(c['v0'][use]))
    print('SHA256', rec.name, d1); print('SHA256', tab.name, d2, flush=True)


if __name__ == '__main__':
    main()
