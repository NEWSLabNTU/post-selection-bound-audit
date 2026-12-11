#!/usr/bin/env python3
"""CL447 supplement 12, item 3 follow-up, frozen before the run.

Why: the pre-deletion report calls the 862 tied map positions "segments of exactly coincident geometry".  Tie values near
1,000 suggest that many have a single valid point, and that was not looked at.  This describes, for each of the positions
already listed in map_diff_records.jsonl, how many valid and distinct points it has and at which points the rows differ.

CHECKS (exit 1 on any failure): the listed file has its recorded SHA; 862 positions are read; for each, x, y and mask are
equal on both sides and the differing columns equal the listed ones.
Reads map_polylines and map_polylines_mask only.  Writes nothing; everything goes to stdout.
argv: <reference 0.h5> <candidate 0.h5> <map_diff_records.jsonl>  |  --selftest
"""
import collections
import hashlib
import json
import sys

import numpy as np

LISTED_SHA = 'c2d834013ff8be7ab6f3cdf5a5515b4a4aaa3a305a3ebf42d8383851fb4e00e0'
POSITIONS = 862


def describe(a, b, ma, mb):
    valid = np.nonzero(ma)[0]
    xy = a[valid, :2]
    return {'valid_points': len(valid),
            'distinct_xy': len({p.tobytes() for p in xy}),
            'differing_points': np.nonzero((a != b).any(axis=1))[0].tolist(),
            'first_valid': int(valid[0]) if len(valid) else None,
            'same_xy_and_mask': a[:, :2].tobytes() == b[:, :2].tobytes() and ma.tobytes() == mb.tobytes(),
            'columns': np.nonzero((a != b).any(axis=0))[0].tolist()}


def selftest():
    a = np.zeros((30, 29), dtype=np.float32)
    m = np.zeros(30, dtype=bool)
    a[0, :2] = 5
    a[0, 3] = 1
    m[0] = True
    b = a.copy()
    b[0, 3], b[0, 4] = 0, 1
    d = describe(a, b, m, m)
    ok = [d['valid_points'] == 1, d['distinct_xy'] == 1, d['differing_points'] == [0], d['columns'] == [3, 4],
          d['same_xy_and_mask']]
    m[1] = True
    a[1, :2] = b[1, :2] = 7
    d = describe(a, b, m, m)
    ok += [d['valid_points'] == 2, d['distinct_xy'] == 2]
    b[1, 0] = 8
    ok += [not describe(a, b, m, m)['same_xy_and_mask']]
    print('selftest', ok)
    return 0 if all(ok) else 1


def main(argv):
    import h5py
    raw = open(argv[3], 'rb').read()
    if hashlib.sha256(raw).hexdigest() != LISTED_SHA:
        print(json.dumps({'status': 'STOP', 'why': 'listed file sha'}))
        return 1
    bad, n = 0, 0
    by_valid, by_cols, by_points = collections.Counter(), collections.Counter(), collections.Counter()
    kinds = collections.Counter()
    single_records = 0
    with h5py.File(argv[1], 'r') as fr, h5py.File(argv[2], 'r') as fc:
        for rec in map(json.loads, raw.decode().splitlines()):
            hr, hc = fr[rec['group']], fc[rec['group']]
            a, b = hr['map_polylines'][()], hc['map_polylines'][()]
            ma, mb = hr['map_polylines_mask'][()], hc['map_polylines_mask'][()]
            singles = []
            for p in rec['changed_positions']:
                i = p['slot']
                d = describe(a[i], b[i], ma[i], mb[i])
                n += 1
                bad += not d['same_xy_and_mask'] or d['columns'] != p['differing_columns']
                kind = 'single_point' if d['valid_points'] == 1 else 'all_points_coincide' if d['distinct_xy'] == 1 else 'multi_point'
                kinds[kind] += 1
                singles.append(d['valid_points'] == 1)
                by_valid[d['valid_points']] += 1
                by_cols['%s|%s' % (','.join(map(str, d['columns'])), kind)] += 1
                where = 'first_valid_only' if d['differing_points'] == [d['first_valid']] else 'other'
                by_points['%s|%s' % (kind, where)] += 1
                d.update(group=rec['group'], slot=i, key=p['reference_key'], kind=kind)
                print('ROW ' + json.dumps(d, sort_keys=True))
            single_records += all(singles)
    ok = not bad and n == POSITIONS
    print('SUMMARY ' + json.dumps({'status': 'CHECKS_PASS' if ok else 'STOP', 'positions': n, 'mismatches': bad,
                                   'kinds': dict(kinds), 'valid_points': {str(k): v for k, v in sorted(by_valid.items())},
                                   'columns_by_kind': dict(sorted(by_cols.items())),
                                   'differing_points_by_kind': dict(sorted(by_points.items())),
                                   'records_all_single_point': single_records}, sort_keys=True))
    return 0 if ok else 1


if __name__ == '__main__':
    raise SystemExit(selftest() if sys.argv[1:] == ['--selftest'] else main(sys.argv))
