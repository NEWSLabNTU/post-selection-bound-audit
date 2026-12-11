"""Lays the three CL158 result CSVs and RUN_CHECKS.json out as Markdown for REPORT_CL158.md.  No computation beyond
formatting (values rounded for display only; the CSVs keep full precision)."""
import csv
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get('CL158_OUT', os.path.join(HERE, 'results', 'out'))


def load(name):
    with open(os.path.join(OUT, name), newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def get(rows, item, stat, caliber=None, stratum=None, metric=None):
    hits = [r for r in rows if r['item'] == item and r['stat'] == stat and (caliber is None or r['caliber'] == caliber)
            and (stratum is None or r['stratum'] == stratum) and (metric is None or r['metric'] == metric)]
    if len(hits) != 1:
        raise KeyError((item, stat, caliber, stratum, metric, len(hits)))
    return hits[0]


def f3(r):
    return '%.3f' % float(r['value'])


def f6(r):
    return '%.6f' % float(r['value'])


def n(r):
    return '{:,}'.format(int(r['value']))


def wd(r):
    return '{:,} / {}'.format(int(r['n_windows']), r['n_days'])


def table_A(t):
    sup, al = 'deletions on support windows only', 'all-slot deletions on all windows'
    print('#### A-1 items 1, 2 (deletions = the 14 policy-legal deletions on support windows)\n')
    print('| quantity | caliber | value | windows / days |\n|---|---|---|---|')
    for it in ('H-bar', 'Hd-bar (policy-legal deletions)', 'Hc-bar = mean of max(H_w, Hd_w)', 'mean of (H_w - Hd_w)+',
               'mean of (Hd_w - H_w)+'):
        r = get(t, it, 'day-equal mean', stratum=sup)
        print('| %s | (ii) | %s | %s |' % (it, f3(r), wd(r)))
    print('\n#### A-1 item 3 (denominator: support windows)\n')
    print('| category | windows | count ratio | day-equal mean | denominator windows / days |\n|---|---|---|---|---|')
    for c in range(1, 5):
        it = [r['item'] for r in t if r['item'].startswith('category %d' % c) and r['stratum'] == sup][0]
        a, b, d = get(t, it, 'count', stratum=sup), get(t, it, 'share (window count ratio)', stratum=sup), \
            get(t, it, 'share (day-equal mean of 0/1 indicator)', stratum=sup)
        print('| %s | %s | %s | %s | %s |' % (it, n(a), f6(b), f6(d), wd(a)))
    print('\n#### A-1 item 4: H_w - Hd_w window distribution\n')
    print('| min | Q1 | median | Q3 | max | windows / days |\n|---|---|---|---|---|---|')
    rs = [get(t, 'H_w - Hd_w distribution', s) for s in ('min', 'Q1', 'median', 'Q3', 'max')]
    print('| %s | %s |' % (' | '.join(f3(r) for r in rs), wd(rs[0])))
    print('\n#### A-1 item 5 (all-slot deletion reference on all 2,915 windows)\n')
    print('| quantity | caliber | value | windows / days |\n|---|---|---|---|')
    for it in ('H-bar', 'Hd_all-bar (all-slot deletion reference)', 'Hc_all-bar = mean of max(H_w, Hd_all_w)',
               'mean of (H_w - Hd_all_w)+', 'mean of (Hd_all_w - H_w)+'):
        r = get(t, it, 'day-equal mean', stratum=al)
        print('| %s | (ii) | %s | %s |' % (it, f3(r), wd(r)))
    print('\n| category | windows | count ratio | day-equal mean | denominator windows / days |\n|---|---|---|---|---|')
    for c in range(1, 5):
        it = [r['item'] for r in t if r['item'].startswith('category %d' % c) and r['stratum'] == al][0]
        a, b, d = get(t, it, 'count', stratum=al), get(t, it, 'share (window count ratio)', stratum=al), \
            get(t, it, 'share (day-equal mean of 0/1 indicator)', stratum=al)
        print('| %s | %s | %s | %s | %s |' % (it, n(a), f6(b), f6(d), wd(a)))


def table_B(t):
    print('\n#### B items 1-4\n')
    print('| quantity | caliber | value | windows / days |\n|---|---|---|---|')
    for it, cal in (('W-bar', '(ii)'), ('W-bar', '(i)'), ('-G_del(o-)', '(ii)'), ('-G_fill(o-, i-)', '(ii)'),
                    ('R-_w (worst row mean)', '(ii)'), ('R-_w (worst row mean)', '(i)'),
                    ('C-_w (worst column mean)', '(ii)'), ('C-_w (worst column mean)', '(i)')):
        r = get(t, it, 'day-equal mean', caliber=cal)
        print('| %s | %s | %s | %s |' % (it, cal, f3(r), wd(r)))
    for it in ('R-bar / W-bar', 'C-bar / W-bar'):
        for cal in ('(ii)', '(i)'):
            r = get(t, it, 'ratio of means', caliber=cal)
            print('| %s | %s | %s | |' % (it, cal, f6(r)))
    for it in ('windows with W_w > 0', 'support windows with W_w = 0'):
        r = get(t, it, 'windows')
        print('| %s | | %s | %s days |' % (it, n(r), r['n_days']))
    print('\n| class (among W_w > 0) | windows | contribution to W-bar (ii) | share of W-bar |\n|---|---|---|---|')
    for r in [x for x in t if x['item'].startswith('class ') and x['stat'] == 'windows (among W_w > 0)']:
        it = r['item']
        c = get(t, it, 'contribution to W-bar (day-equal mean, others 0)')
        s = get(t, it, 'share of W-bar')
        print('| %s | %s | %s | %s |' % (it[6:], n(r), f3(c), f6(s)))
    it = 'o- is the slot with the smallest deletion gain (ties: smaller slot)'
    a, b, d = get(t, it, 'count'), get(t, it, 'share (window count ratio)'), get(t, it, 'share (day-equal mean of 0/1 indicator)')
    print('\n%s: windows %s; count ratio %s; day-equal mean %s; denominator %s\n' % (it, n(a), f6(b), f6(d), wd(a)))
    for prefix, label in (('worst deletion row: ', 'item 5'), ('best deletion row: ', 'item 6')):
        rows = [r for r in t if r['item'].startswith(prefix)]
        print('\n#### B %s\n' % label)
        print('| quantity | stat | value | windows / days |\n|---|---|---|---|')
        for r in rows:
            if r['stat'] in ('Q1', 'median', 'Q3', 'max'):
                continue
            if r['stat'] == 'min' and r['item'].endswith('distribution'):
                q = [get(t, r['item'], s) for s in ('min', 'Q1', 'median', 'Q3', 'max')]
                print('| %s | min / Q1 / median / Q3 / max | %s | %s |' % (r['item'][len(prefix):], ' / '.join(f6(x) for x in q),
                                                                         wd(r)))
                continue
            v = n(r) if r['stat'] == 'windows' else (f6(r) if 'share' in r['item'] else f3(r))
            print('| %s | %s | %s | %s |' % (r['item'][len(prefix):], r['stat'], v, wd(r)))


def table_C(t):
    print('\n#### C\n')
    for it, met in (('S0 prob-weighted ADE', 'prob-weighted ADE'), ('S0 minADE@6', 'minADE@6')):
        r = get(t, it, 'day-equal mean')
        print('- %s day-equal mean: %r (%s)' % (it, float(r['value']), wd(r)))
    for tol in 'abc':
        print('- tolerance (%s): eps_pw = %r, eps_min = %r' % (tol, float(get(t, 'tolerance (%s)' % tol, 'eps_pw')['value']),
                                                             float(get(t, 'tolerance (%s)' % tol, 'eps_min')['value'])))
    r = get(t, 'no constraint', 'day-equal mean')
    print('- no constraint: %r\n' % float(r['value']))
    print('| constraint | tol | Hk-bar | Hk/H | D_pw | D_min | no-abst | same A | same B | H>m, Hk<=m | Hk=0, H>0 |')
    print('|---|---|---|---|---|---|---|---|---|---|---|')
    strata = []
    for r in t:
        if r['item'] == 'Hk-bar' and r['stratum'] not in strata:
            strata.append(r['stratum'])
    for st in strata:
        cons, tol = st.rsplit('; tolerance ', 1)
        print('| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |' % (
            cons, tol, f3(get(t, 'Hk-bar', 'day-equal mean', stratum=st)),
            f6(get(t, 'Hk-bar / H-bar', 'ratio of means', stratum=st)),
            f3(get(t, 'gain of the chosen action', 'day-equal mean', stratum=st, metric='prob-weighted ADE')),
            f3(get(t, 'gain of the chosen action', 'day-equal mean', stratum=st, metric='minADE@6')),
            n(get(t, 'windows without abstention', 'count', stratum=st)),
            n(get(t, 'constrained best = unconstrained best (reading A: among H_w > 0 windows)', 'count', stratum=st)),
            n(get(t, 'constrained best = unconstrained best (reading B: all windows, both abstaining counts as same)',
                  'count', stratum=st)),
            n(get(t, 'H_w > m but Hk_w <= m', 'count', stratum=st)), n(get(t, 'Hk_w = 0 while H_w > 0', 'count', stratum=st))))
    print('\ncross-check (CL155 analysis 4 rows):')
    for r in t:
        if r['item'].startswith('cross-check'):
            print('- %s | %s | %r' % (r['item'], r['metric'], float(r['value'])))


def checks():
    rc = json.load(open(os.path.join(OUT, 'RUN_CHECKS.json'), encoding='utf-8'))
    print('\n#### RUN_CHECKS\n')
    print(json.dumps({k: rc.get(k) for k in ('reconcile', 'extra', 'checks', 'started', 'finished', 'numpy_version',
                                        'python_version', 'windows', 'support_windows', 'truth_gate')},
                     indent=1, ensure_ascii=False, sort_keys=True))


if __name__ == '__main__':
    table_A(load('T1_A_swap_vs_deletion.csv'))
    table_B(load('T2_B_worst_swap.csv'))
    table_C(load('T3_C_constrained_headroom.csv'))
    checks()
    sys.exit(0)
