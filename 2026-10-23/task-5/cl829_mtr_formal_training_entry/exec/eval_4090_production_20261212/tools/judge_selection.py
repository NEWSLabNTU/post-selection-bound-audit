"""Criteria of PLAN_DIAG_K6b.md on diag_map_selection.py's output.  usage: python -B judge_selection.py DIAG.json [--selftest]"""
import copy
import json
import sys

LINE = 0.1


def judge(doc):
    a = doc['actions']
    over = [r for r in a if r['AB_mm'] > LINE]
    out = [('J1 both passes reproduce the stored ledgers', all(r['A_is_stored_formal'] and r['B_is_stored_certificate'] for r in a) and len(a) > 0),
           ('J2 every listed action shows its jump again', all(r['AB_mm'] > LINE for r in a if r['listed_over']) and any(r['listed_over'] for r in a)),
           ('J3 every action above 0.1 mm has a changed selection', bool(over) and all(r['n_swapped'] > 0 for r in over)),
           ('J4 imposing the batch-128 selection on batch 1 removes every jump', all(r['CA_mm'] <= LINE for r in a)),
           ('J5 imposing the batch-1 selection on batch 128 removes every jump', all(r['DB_mm'] <= LINE for r in a))]
    return out


def main(v):
    doc = json.loads(open(v[0], encoding='utf-8').read())
    res = judge(doc)
    for name, ok in res:
        print('PASS' if ok else 'FAIL', name)
    a = doc['actions']
    over, calm = [r for r in a if r['AB_mm'] > LINE], [r for r in a if r['AB_mm'] <= LINE]
    m = sorted(x for r in a for x in r['margin_at_swaps_m'] if r['first_layer'] is not None)
    print('FACT tested %d above_line %d calm %d calm_with_changed_selection %d calm_without %d' % (len(a), len(over), len(calm), sum(r['n_swapped'] > 0 for r in calm), sum(r['n_swapped'] == 0 for r in calm)))
    print('FACT largest gap mm: A-B %.4f  C-A %.4f  D-B %.4f' % tuple(max(r[k] for r in a) for k in ('AB_mm', 'CA_mm', 'DB_mm')))
    print('FACT largest A-B among actions without changed selection %.4f mm' % max([r['AB_mm'] for r in a if not r['n_swapped']] or [0]))
    first = [x for r in a if r['n_swapped'] for (l, q), x in zip(r['swapped_layer_query'], r['margin_at_swaps_m']) if l == r['first_layer']]
    print('FACT distance margin at the first changed selection, m: n %d max %.3g median %.3g' % (len(first), max(first or [0]), sorted(first)[len(first) // 2] if first else 0))
    print('FACT first changed layer counts', {l: sum(r['first_layer'] == l for r in a) for l in sorted({r['first_layer'] for r in a if r['first_layer'] is not None})})
    ok = all(x for _, x in res)
    print('VERDICT', 'cause established: map polyline selection' if ok else 'cause NOT established')
    if '--selftest' in v:
        def edit(f):
            d = copy.deepcopy(doc)
            f(d['actions'])
            return d
        i = next(k for k, r in enumerate(a) if r['listed_over'])
        cases = {'J1': lambda x: x[0].update(B_is_stored_certificate=False), 'J2': lambda x: x[i].update(AB_mm=0.05), 'J3': lambda x: x[i].update(n_swapped=0),
                 'J4': lambda x: x[i].update(CA_mm=0.2), 'J5': lambda x: x[0].update(DB_mm=0.2)}
        good = 0
        for k, f in cases.items():
            bad = [n[:2] for n, o in judge(edit(f)) if not o]
            was = [n[:2] for n, o in res if not o]
            hit = k in bad and k not in was
            good += hit
            print('SELFTEST', k, 'refused' if hit else 'NOT SHOWN', bad)
        print('SELFTEST %d/%d' % (good, len(cases)))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
