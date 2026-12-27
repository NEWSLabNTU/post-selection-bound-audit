"""Supplement CL1017-27 section 1 item 2: per-action gap of the Top-1 trajectory (30 scoring frames, xy) between two stored ledgers.  CPU, no labels.
usage: python -B top1_gap.py OUT.json NAME:pair:DIR_A:DIR_B ... NAME:originals:DIR     (no arguments: self-test)
Top-1 of each pass is recomputed from its stored 64 probabilities (highest value, lowest index at a tie, design section 10.3 item 2) and must equal the
stored one.  e(a) is the largest distance over the 30 frames between the Top-1 trajectories of the two passes, each with its own Top-1.
Reported: actions above 0.1 mm, above 1 mm, the largest; and the largest 64-trajectory gap, which must equal the one of compare_ledgers.py."""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import compare_ledgers as C  # noqa: E402


def top1_xy(a):
    p = a['probs'].astype(np.float64)
    t = p.argmax(axis=1)
    if p.shape[1] != 64 or a['traj'].shape[1:] != (64, 30, 2) or not np.array_equal(t, a['top1'].astype(np.int64)):
        raise ValueError('stored Top-1 or shapes differ from the rule')
    return a['traj'].astype(np.float64)[np.arange(len(t)), t], t


def gaps(a, b):
    xa, ta = top1_xy(a)
    xb, tb = top1_xy(b)
    return np.sqrt(((xa - xb) ** 2).sum(-1)).max(axis=1), C.xy_gap(a['traj'], b['traj']), ta != tb


def report(name, parts, windows):
    e, g, ch = (np.concatenate([p[k] for p in parts]) for k in range(3))
    return {'name': name, 'windows': windows, 'actions': len(e), 'top1_above_0.1mm': int((e > C.INVESTIGATE).sum()), 'top1_above_1mm': int((e > C.LINE).sum()), 'top1_max_mm': float(e.max()) * 1e3,
            'top1_median_mm': float(np.median(e)) * 1e3, 'top1_changes': int(ch.sum()), 'all64_above_0.1mm': int((g > C.INVESTIGATE).sum()), 'all64_above_1mm': int((g > C.LINE).sum()), 'all64_max_mm': float(g.max()) * 1e3}


def one(spec):
    name, kind, *dirs = spec.split(':')
    ha, ra = C.rows_of(dirs[0])
    if kind == 'pair':
        hb, rb = C.rows_of(dirs[1])
        if ha['window_order'] != hb['window_order']:
            raise ValueError('windows differ')
        parts = []
        for x, y in zip(ra, rb):
            a, sa = C.shard(dirs[0], x)
            b, sb = C.shard(dirs[1], y)
            if any(not np.array_equal(a[k], b[k]) for k in ('a_type', 'o_slot', 'i_index')) or sa['tensor_sha256'] != sb['tensor_sha256']:
                raise ValueError('actions differ')
            parts.append(gaps(a, b))
        return [report(name, parts, len(ra))]
    rows = {'alone_vs_first': (0, 1), 'alone_vs_last': (0, 2), 'first_vs_last': (1, 2)}
    parts = {k: [] for k in rows}
    for x in ra:
        a, _ = C.shard(dirs[0], x)
        for k, (i, j) in rows.items():
            parts[k].append(gaps(*({f: a[f][q:q + 1] for f in C.KEYS} for q in (i, j))))
    return [report('%s_%s' % (name, k), v, len(ra)) for k, v in parts.items()]


def selftest():
    r = np.random.default_rng(7)
    p = r.random((5, 64)).astype(np.float32)
    a = {'probs': p, 'traj': r.random((5, 64, 30, 2)).astype(np.float32), 'top1': p.argmax(1)}
    cp = lambda: {k: v.copy() for k, v in a.items()}
    res = {}
    e, g, ch = gaps(a, cp())
    res['equal ledgers give zero'] = not e.any() and not g.any() and not ch.any()
    b = cp()
    other = (b['top1'][2] + 1) % 64
    b['traj'][2, other, 7, 0] += 0.002
    e, g, ch = gaps(a, b)
    res['a change outside Top-1 is seen only over 64'] = not e.any() and int((g > C.LINE).sum()) == 1
    b = cp()
    b['traj'][3, b['top1'][3], 29, 1] += 0.0005
    e, g, ch = gaps(a, b)
    res['a 0.5 mm change of Top-1 in the last frame counts above 0.1 mm, not above 1 mm'] = int((e > C.INVESTIGATE).sum()) == 1 and not (e > C.LINE).any() and e.argmax() == 3
    b = cp()
    b['probs'][1, (b['top1'][1] + 5) % 64] = 2.0
    b['top1'] = b['probs'].argmax(1)
    e, g, ch = gaps(a, b)
    res['a changed Top-1 compares two different trajectories'] = ch.tolist() == [False, True, False, False, False] and e[1] > 0.01 and not g.any()
    b = cp()
    b['top1'][0] = (b['top1'][0] + 1) % 64
    try:
        gaps(a, b)
        res['a stored Top-1 against the rule is refused'] = False
    except ValueError:
        res['a stored Top-1 against the rule is refused'] = True
    for k, v in res.items():
        print('PASS' if v else 'FAIL', 'SELFTEST', k)
    return all(res.values())


if __name__ == '__main__':
    if not selftest():
        sys.exit(3)
    if len(sys.argv) > 1:
        out = [x for spec in sys.argv[2:] for x in one(spec)]
        Path(sys.argv[1]).write_text(json.dumps(out, indent=1, sort_keys=True) + '\n', encoding='utf-8')
        for x in out:
            print('TOP1 ' + json.dumps(x, sort_keys=True))
        print('TOP1_ALL_END')
