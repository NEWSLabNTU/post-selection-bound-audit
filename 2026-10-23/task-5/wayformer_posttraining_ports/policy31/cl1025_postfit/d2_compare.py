"""CL966 script 3: comparator.  Reads the four theta point values of the three systems and their three-system mean from a
P7-shaped reference (CL231 report_P7.json in segment B) and compares them with the recomputed values.

reference_points(p7) -> {(theta, scope): value}, scope in ('20261006', '20261007', '20261008', 'mean')
compare(ref, rec, tol) -> (ok, rows); ok only if every pair is finite and |ref - rec| <= tol.
The tolerance is the dispatch's 1e-9 mm (DISPATCH_CL966 section 2, third bullet).
Standalone use: python d2_compare.py REFERENCE.json RECOMPUTED.json TOL  (RECOMPUTED = {"theta|scope": value}).
"""
import json
import math
import sys

from d2_lib import SYS_S, THETA

SCOPES = SYS_S + ('mean',)


def reference_points(p7):
    out = {}
    for th, pol, _fam, key in THETA:
        for s in SYS_S:
            out[(th, s)] = float(p7['policies'][pol]['per_system'][s][key]['value'])
        out[(th, 'mean')] = float(p7['theta'][th]['value'])
        # inside the reference: the theta block must be the policy block's mean_of_systems (run_pipeline 237-240)
        mos = float(p7['policies'][pol]['mean_of_systems'][key]['value'])
        if not (mos == out[(th, 'mean')]):
            raise ValueError('reference: theta.%s %r != policies.%s.mean_of_systems.%s %r'
                             % (th, out[(th, 'mean')], pol, key, mos))
    return out


def compare(ref, rec, tol):
    rows, ok = [], True
    for th, _p, _f, _k in THETA:
        for sc in SCOPES:
            r, x = ref[(th, sc)], rec.get((th, sc), float('nan'))
            fin = math.isfinite(r) and math.isfinite(x)
            d = abs(r - x) if fin else float('inf')
            p = fin and d <= tol
            ok = ok and p
            rows.append({'theta': th, 'scope': sc, 'reference': r, 'recomputed': x, 'abs_diff': d, 'tol': tol,
                         'pass': p})
    return ok, rows


def main(argv):
    ref = reference_points(json.load(open(argv[1], encoding='utf-8')))
    raw = json.load(open(argv[2], encoding='utf-8'))
    rec = {tuple(k.split('|')): float(v) for k, v in raw.items()}
    ok, rows = compare(ref, rec, float(argv[3]))
    for r in rows:
        print('%s %s %s ref=%r rec=%r diff=%r' % ('PASS' if r['pass'] else 'FAIL', r['theta'], r['scope'],
                                                 r['reference'], r['recomputed'], r['abs_diff']))
    return 0 if ok else 3


if __name__ == '__main__':
    sys.exit(main(sys.argv))
