"""List every difference between two NDPNet T1 walk outputs on invented data (research 11, 2026-12-23).

Purpose: the full-budget walk (walk_t1_r5.py, out_r5_01) against the quick walk (walk_t1_r5q.py, out_r5q_good01),
both entry r2, same 25 invented windows.  The two differ by design only in the policy step's budgets (quick: the
policy module's own smoke budgets), so the expectation is: rows, components.npz and restricted_summary.json equal;
seed.json different only under 'controls' (and its digests that follow); joint.json different only in 'receipts'.
This tool does not excuse anything: it prints every differing path (names only, no values) and then says whether
the differences stay inside that expectation.  Invented data only (every row id must start with 'fixture').

usage: compare_full_quick.py <quick out folder> <full out folder>
Last line: RESULT: WITHIN BUDGET-ONLY EXPECTATION | RESULT: OTHER DIFFERENCES (n)
"""
import json
import sys
from pathlib import Path

import numpy as np

SEEDS = ('20261006', '20261007', '20261008')


def rows(folder, s):
    with (folder / s / 'actions.jsonl').open('rb') as f:
        out = [json.loads(line) for line in f]
    assert all(str(r['id']).startswith('fixture') for r in out), 'not invented data'
    return out


def paths(a, b, prefix='', depth=4):
    """Paths (names only) where a and b differ, down to the given depth."""
    if a == b:
        return []
    if depth == 0 or not (isinstance(a, dict) and isinstance(b, dict)):
        if isinstance(a, list) and isinstance(b, list) and len(a) == len(b) and depth:
            out = []
            for i, (x, y) in enumerate(zip(a, b)):
                out += paths(x, y, '%s[%d]' % (prefix, i), depth - 1)
            return out or [prefix]
        return [prefix or '/']
    out = []
    for k in sorted(set(a) | set(b), key=str):
        if k not in a or k not in b:
            out.append('%s/%s (only in %s)' % (prefix, k, 'quick' if k in a else 'full'))
        else:
            out += paths(a[k], b[k], '%s/%s' % (prefix, k), depth - 1)
    return out


def main():
    quick, full = Path(sys.argv[1]), Path(sys.argv[2])
    other = []

    def report(where, found, allowed):
        for p in found:
            inside = any(p == a or p.startswith(a + '/') or p.startswith(a + '[') for a in allowed)
            print('%s %s %s' % ('DIFF(expected)' if inside else 'DIFF(other)   ', where, p))
            if not inside:
                other.append((where, p))
        if not found:
            print('SAME          ', where)

    for s in SEEDS:
        a, b = rows(quick, s), rows(full, s)
        if [r['id'] for r in a] != [r['id'] for r in b]:
            report('%s/actions.jsonl' % s, ['window list or order'], [])
        else:
            found = []
            for i, (x, y) in enumerate(zip(a, b)):
                found += ['row%d%s' % (i, p) for p in paths(x, y, '', 3)]
            report('%s/actions.jsonl (%d rows)' % (s, len(b)), found[:40] + (['... %d more' % (len(found) - 40)] if len(found) > 40 else []), [])
        with np.load(quick / s / 'components.npz', allow_pickle=False) as za, np.load(full / s / 'components.npz', allow_pickle=False) as zb:
            names = sorted(set(za.files) | set(zb.files))
            found = [n for n in names if n not in za.files or n not in zb.files or not np.array_equal(za[n], zb[n], equal_nan=True)]
        report('%s/components.npz' % s, found, [])
        ma, mb = (json.loads((f / s / 'seed.json').read_bytes()) for f in (quick, full))
        report('%s/seed.json' % s, paths(ma, mb), ['/controls'])
    ja, jb = (json.loads((f / 'joint.json').read_bytes()) for f in (quick, full))
    report('joint.json', paths(ja, jb), ['/receipts'])
    ra, rb = (json.loads((f / 'restricted_summary.json').read_bytes()) for f in (quick, full))
    report('restricted_summary.json', paths(ra, rb), [])
    if other:
        print('RESULT: OTHER DIFFERENCES (%d)' % len(other))
        return 1
    print('RESULT: WITHIN BUDGET-ONLY EXPECTATION')
    return 0


if __name__ == '__main__':
    sys.exit(main())
