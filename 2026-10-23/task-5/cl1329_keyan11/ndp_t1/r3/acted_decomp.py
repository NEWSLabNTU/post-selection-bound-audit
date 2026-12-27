"""Shared-action decomposition from restricted private rows (research 11, 2026-12-23).  Acceptance tool for NDPNet
T1 entry r3.  Runs only on invented data: every window id must start with 'fixture'.

CHOICE_20261222.md section 2 (d5deebfd...): the rows hold gains over Top-1, so X = J(C)-J(S) = S - C_eval (= W1) and
Y = J(C)-J(N6) = N6 - C_eval (= W4).  A = not S_abstain, F = not N6_abstain; U = A(1-F), I = AF, Z = (1-A)F.
E = equal-weight mean over all qualifying windows (this line: each window is its own day and recording).
B_S = E[UX], D_I = E[I(X-Y)], G_U = E[U|X|], O = -E[ZY] computed directly, W2 = E[X-Y].
A window whose flag or eligibility is None or absent is a missing record: counted as missing, never as abstaining.
The sums are computed only when no record is missing; otherwise they are reported as undefined.

usage: acted_decomp.py <walk out folder> [shift]      (shift: flags moved by one window, for the negative case)
"""
import json
import math
import sys
from pathlib import Path

SEEDS = ('20261006', '20261007', '20261008')
VIEWS = ('F0-29', 'F0-36-weight6')
TOL = 1e-9


def flag(v, name):
    x = v.get(name)
    return x if type(x) is bool else None


def classify(row, view):
    """One of U, I, Z, N (both abstain) or missing; and S's own state: ineligible, eligible_abstain, acted."""
    v = row[view]
    sab, nab, el = flag(v, 'S_abstain'), flag(v, 'N6_abstain'), flag(v, 'S_eligible')
    if sab is None or nab is None or el is None:
        return 'missing', 'missing'
    a, f = not sab, not nab
    cls = 'U' if a and not f else 'I' if a and f else 'Z' if f else 'N'
    s_state = 'acted' if a else 'ineligible' if not el else 'eligible_abstain'
    return cls, s_state


def counts(rows, view, classify=classify):
    c = dict(n=len(rows), U=0, I=0, Z=0, N=0, missing=0, ineligible=0, eligible_abstain=0, acted=0)
    for row in rows:
        cls, s_state = classify(row, view)
        c[cls] += 1
        if s_state != 'missing':
            c[s_state] += 1
    return c


def decomp(rows, view, classify=classify):
    c = counts(rows, view, classify)
    out = dict(counts=c)
    if c['missing']:
        out['sums'] = 'undefined: %d missing records' % c['missing']
        return out
    n = len(rows)
    acc = dict(B_S=0.0, D_I=0.0, G_U=0.0, O=0.0, W2=0.0)
    terms = {k: [] for k in acc}
    for row in rows:
        v = row[view]
        x, y = v['S'] - v['C_eval'], v['N6'] - v['C_eval']
        cls, _ = classify(row, view)
        u, i, z = cls == 'U', cls == 'I', cls == 'Z'
        terms['B_S'].append(x if u else 0.0)
        terms['D_I'].append(x - y if i else 0.0)
        terms['G_U'].append(abs(x) if u else 0.0)
        terms['O'].append(-y if z else 0.0)
        terms['W2'].append(x - y)
    for k in acc:
        acc[k] = math.fsum(terms[k]) / n
    out.update(acc)
    out['W2_rows'] = math.fsum(v[view]['W2'] for v in rows) / n
    return out


def checks(d, w2_joint=None):
    """Answer section 1, synthetic checks.  Returns list of (name, ok, detail)."""
    c = d['counts']
    res = [('four classes plus missing equal the qualifying windows',
            c['U'] + c['I'] + c['Z'] + c['N'] + c['missing'] == c['n'], '%(U)d+%(I)d+%(Z)d+%(N)d+%(missing)d vs %(n)d' % c),
           ('S states plus missing equal the qualifying windows',
            c['acted'] + c['ineligible'] + c['eligible_abstain'] + c['missing'] == c['n'],
            'acted %(acted)d, ineligible %(ineligible)d, eligible but abstaining %(eligible_abstain)d' % c)]
    if isinstance(d.get('sums'), str):
        res.append(('sums', False, d['sums']))
        return res
    gap = d['W2'] - (d['B_S'] + d['D_I'] + d['O'])
    res.append(('W2 = B_S + D_I + O (O computed directly as -E[ZY])', abs(gap) <= TOL, 'gap %.3e' % gap))
    res.append(('|B_S| <= G_U', abs(d['B_S']) <= d['G_U'] + TOL, '%.6g vs %.6g' % (abs(d['B_S']), d['G_U'])))
    res.append(('E[X-Y] equals the rows\' W2', abs(d['W2'] - d['W2_rows']) <= TOL, '%.3e' % (d['W2'] - d['W2_rows'])))
    if w2_joint is not None:
        res.append(('rows\' W2 equals the main table\'s W2 point', abs(d['W2_rows'] - w2_joint) <= TOL,
                    '%.3e' % (d['W2_rows'] - w2_joint)))
    return res


def shifted(rows, view):
    """Negative case: every flag field taken from the next window (cyclic)."""
    keys = ('S_abstain', 'N6_abstain', 'S_eligible')
    vals = [{k: r[view].get(k) for k in keys} for r in rows]
    out = []
    for i, r in enumerate(rows):
        q = dict(r)
        q[view] = dict(r[view], **vals[(i + 1) % len(rows)])
        out.append(q)
    return out


def load(folder):
    seeds = {}
    for s in SEEDS:
        with (folder / s / 'actions.jsonl').open('rb') as f:
            rows = [json.loads(line) for line in f]
        if not rows or not all(str(r['id']).startswith('fixture') for r in rows):
            raise SystemExit('refused: not invented data')
        seeds[s] = rows
    return seeds


def main():
    folder = Path(sys.argv[1])
    shift = len(sys.argv) > 2 and sys.argv[2] == 'shift'
    seeds = load(folder)
    joint = json.loads((folder / 'joint.json').read_bytes()) if (folder / 'joint.json').exists() else None
    all_ok = True
    for view in VIEWS:
        per = {}
        for s, rows in seeds.items():
            rows = shifted(rows, view) if shift else rows
            d = decomp(rows, view)
            w2 = joint['per_seed'][s]['views'][view]['W2']['point'] if joint else None
            per[s] = d
            for name, ok, detail in checks(d, w2):
                all_ok &= ok
                print('%s %s %s | %s | %s' % ('OK  ' if ok else 'FAIL', view, s, name, detail))
            print('     %s %s counts %s' % (view, s, json.dumps(d['counts'], sort_keys=True)))
        if all(isinstance(per[s].get('B_S'), float) for s in SEEDS):
            pooled = {k: sum(per[s][k] for s in SEEDS) / 3 for k in ('B_S', 'D_I', 'G_U', 'O', 'W2', 'W2_rows')}
            pooled['counts'] = per[SEEDS[0]]['counts']
            for name, ok, detail in checks(pooled)[2:]:
                all_ok &= ok
                print('%s %s pooled | %s | %s' % ('OK  ' if ok else 'FAIL', view, name, detail))
    print('RESULT:', 'PASS' if all_ok else 'FAIL', '(shifted flags)' if shift else '')
    return 0 if all_ok else 1


if __name__ == '__main__':
    sys.exit(main())
