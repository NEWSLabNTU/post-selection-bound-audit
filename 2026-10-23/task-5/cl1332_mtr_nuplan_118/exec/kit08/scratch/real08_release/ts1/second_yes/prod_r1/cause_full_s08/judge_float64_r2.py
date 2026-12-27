"""Criteria of PLAN_DIAG_FLOAT64_r2.md on diag_float64_r2.py's output.  usage: python -B judge_float64_r2.py DIAG64.json [--selftest]"""
import copy
import json
import sys


def judge(a):
    return [('F1 single-precision passes reproduce the stored ledgers', len(a) > 0 and all(r['A_is_stored'] and r['B_is_stored'] for r in a)),
            ('F2 every listed action shows its gap again', any(r['listed_over'] for r in a) and all(r['gap32_mm'] > 0.1 for r in a if r['listed_over'])),
            ('F3 double precision: no gap above 0.001 mm', all(r['gap64_mm'] <= 0.001 for r in a)),
            ('F4 double precision: no changed map selection', all(r['changed64'] == 0 for r in a)),
            ('F5 the double model computes the same function', len(a) > 0 and all(sorted(r[k] for r in a)[len(a) // 2] <= 0.1 for k in ('A32_A64_mm', 'B32_B64_mm')))]


def main(v):
    a = json.loads(open(v[0], encoding='utf-8').read())['actions']
    res = judge(a)
    for n, ok in res:
        print('PASS' if ok else 'FAIL', n)
    top = lambda k, rows: max([r[k] for r in rows] or [0.0])
    print('FACT tested %d listed %d' % (len(a), sum(r['listed_over'] for r in a)))
    print('FACT largest gap between the packings, mm: single %.4f double %.3g' % (top('gap32_mm', a), top('gap64_mm', a)))
    print('FACT changed selections: single %d actions, double %d actions' % (sum(r['changed32'] > 0 for r in a), sum(r['changed64'] > 0 for r in a)))
    print('FACT above 1 mm in single: %d, of these with a changed selection %d' % (sum(r['gap32_mm'] > 1 for r in a), sum(r['gap32_mm'] > 1 and r['changed32'] > 0 for r in a)))
    print('FACT above 0.1 mm in single without changed selection: %d, largest %.4f mm' % (sum(r['gap32_mm'] > 0.1 and not r['changed32'] for r in a), top('gap32_mm', [r for r in a if not r['changed32']])))
    print('FACT distance of single from double, mm, largest: first packing %.4f second packing %.4f' % (top('A32_A64_mm', a), top('B32_B64_mm', a)))
    print('FACT distance of single from double, mm, median: %.4f %.4f' % tuple(sorted(r[k] for r in a)[len(a) // 2] for k in ('A32_A64_mm', 'B32_B64_mm')))
    print('FACT double: largest probability gap %.3g, Top-1 equal %s' % (top('prob_gap64', a), all(r['same_top1_64'] for r in a)))
    ok = all(x for _, x in res)
    print('VERDICT', 'cause established: single-precision rounding, amplified by map selection' if ok else 'cause NOT established')
    if '--selftest' in v:
        i = next(k for k, r in enumerate(a) if r['listed_over'])
        good, was = 0, {n[:2] for n, o in res if not o}
        for k, change in {'F1': dict(B_is_stored=False), 'F2': dict(gap32_mm=0.05), 'F3': dict(gap64_mm=0.002), 'F4': dict(changed64=1)}.items():
            b = copy.deepcopy(a)
            b[i].update(change)
            bad = {n[:2] for n, o in judge(b) if not o}
            good += k in bad and k not in was
            print('SELFTEST', k, 'refused' if k in bad and k not in was else 'NOT SHOWN', sorted(bad))
        bad = {n[:2] for n, o in judge([dict(r, A32_A64_mm=r['A32_A64_mm'] + 1) for r in a]) if not o}
        good += 'F5' in bad and 'F5' not in was
        print('SELFTEST F5', 'refused' if 'F5' in bad and 'F5' not in was else 'NOT SHOWN', sorted(bad))
        print('SELFTEST %d/5' % good)
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
