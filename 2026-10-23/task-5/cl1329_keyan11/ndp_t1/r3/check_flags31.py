"""Unit acceptance of flags31 and acted_decomp on hand-made rows (research 11, 2026-12-23).  PC only, no data.

Plan ACCEPTANCE_PLAN_ACTED_FLAGS_20261223.md rows P1-P5, P7 (unit part) and P9 (hand-made part).  Every row has a
case that must pass, and where the plan names one, a wrong implementation that the same test must reject.
usage: check_flags31.py      (prints one line per case; exit 0 only when every case is as required)
"""
import copy
import sys
from pathlib import Path
from types import SimpleNamespace as NS

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE / 'entry30'), str(HERE)]
import numpy as np
import flags31
import acted_decomp as D

V = ('F0-29', 'F0-36-weight6')
RESULTS = []


def report(name, ok):
    RESULTS.append(ok)
    print('%s %s' % ('AS REQUIRED    ' if ok else 'NOT AS REQUIRED', name))


# Six windows.  gains over Top-1: C (baseline), S and N6 totals.
#  w0 no replacement menu (neither arm can act)      w1 menu, both abstain
#  w2 S acts alone (+2)                              w3 both act, N6 gain exactly zero
#  w4 S abstains, N6 acts (-1)                       w5 both act, S gain exactly zero, N6 +0.5
C = np.array([1.0, 2.0, 0.5, 1.5, 3.0, 0.25])
INC_S = np.array([0, 0, 2.0, 1.0, 0, 0.0])
INC_N = np.array([0, 0, 0, 0.0, -1.0, 0.5])
ACT_S = np.array([False, False, True, True, False, True])
ACT_N = np.array([False, False, False, True, True, True])


def result(base=C, inc_s=INC_S, inc_n=INC_N, act_s=ACT_S, act_n=ACT_N):
    return NS(baseline=base.copy(), totals={'N6|F0': base + inc_n, 'S|F0': base + inc_s},
              acted={'N6|F0': act_n.copy(), 'S|F0': act_s.copy()})


def rows_for(results):
    rows = []
    for i in range(len(C)):
        outside = [] if i == 0 else ['a%d' % i]
        actions = [['S0', -1, -1]] + ([['R', 1, 0]] if outside else [])
        row = dict(id='fixture%d' % i, index=i, fold=i % 5, outside=outside, actions=actions)
        for key, res in zip(V, results):
            c, s, n = float(res.baseline[i]), float(res.totals['S|F0'][i]), float(res.totals['N6|F0'][i])
            act = bool(res.acted['S|F0'][i])
            row[key] = dict(C_eval=c, N6=n, S=s, W1=s - c, W2=s - n, W4=n - c, S_abstain=not act,
                            S_action=['R', 1, 0] if act else None)
        rows.append(row)
    return rows


def good():
    r1, r2 = result(), result(base=C + 0.125)
    return rows_for((r1, r2)), [r1, r2]


def wrong_attach(seed, rows, kept, views):
    """Wrong implementation for P1: N6 flag inferred from 'gain differs from C'."""
    for key in views:
        for row in rows:
            row[key]['N6_abstain'] = row[key]['N6'] == row[key]['C_eval']
            row[key]['S_eligible'] = len(row['outside']) >= 1


def p1(attach):
    rows, kept = good()
    attach('t', rows, kept, V)
    return [r[V[0]]['N6_abstain'] for r in rows] == [True, True, True, False, False, False]


report('P1 N6 acted with zero gain is recorded as acting', p1(flags31.attach))
report('P1 negative: inferring the flag from a nonzero gain is rejected by the same test', not p1(wrong_attach))


def wrong_counts_none_as_abstain(row, view):
    v = row[view]
    a, f = not v.get('S_abstain'), not v.get('N6_abstain')   # None -> abstain: wrong
    cls = 'U' if a and not f else 'I' if a and f else 'Z' if f else 'N'
    return cls, 'acted' if a else 'ineligible' if not v.get('S_eligible') else 'eligible_abstain'


def p2(classify):
    rows, kept = good()
    flags31.attach('t', rows, kept, V)
    rows[4][V[0]]['N6_abstain'] = None
    c = D.counts(rows, V[0], classify)
    return c['missing'] == 1 and c['N'] == 2 and c['Z'] == 0 and c['U'] + c['I'] + c['Z'] + c['N'] + c['missing'] == 6


report('P2 a missing flag is counted as missing, not as abstaining', p2(D.classify))
report('P2 negative: counting None as abstaining is rejected by the same test', not p2(wrong_counts_none_as_abstain))


def wrong_counts_merged(row, view):
    cls, s = D.classify(row, view)
    return cls, ('eligible_abstain' if s == 'ineligible' else s)


def p3(classify):
    rows, kept = good()
    flags31.attach('t', rows, kept, V)
    c = D.counts(rows, V[0], classify)
    elig = [r[V[0]]['S_eligible'] for r in rows]
    closed = all(r[V[0]]['S_abstain'] and r[V[0]]['N6_abstain'] for r in rows if r[V[0]]['S_eligible'] is False)
    return elig == [False, True, True, True, True, True] and closed and c['ineligible'] == 1 and c['eligible_abstain'] == 2


report('P3 no-menu window kept apart from eligible-but-abstaining', p3(D.classify))
report('P3 negative: merging the two counts is rejected by the same test', not p3(wrong_counts_merged))


def all_none(rows, key):
    return all(r[key]['N6_abstain'] is None and r[key]['S_eligible'] is None for r in rows)


rows, kept = good()
flags31.attach('t', rows, kept, V)
report('P4 every row carries both fields in both views',
       all(type(r[k]['N6_abstain']) is bool and type(r[k]['S_eligible']) is bool for r in rows for k in V))
rows, kept = good()
k0 = kept[0]
rolled = NS(baseline=np.roll(k0.baseline, 1), totals={k: np.roll(v, 1) for k, v in k0.totals.items()},
            acted={k: np.roll(v, 1) for k, v in k0.acted.items()})
flags31.attach('t', rows, [rolled, kept[1]], V)
report('P4 negative: a result shifted by one window is refused (all None in that view only)',
       all_none(rows, V[0]) and not all_none(rows, V[1]))

rows, kept = good()
other = copy.deepcopy(kept[0])
other.totals['N6|F0'][4] += 1e-12
flags31.attach('t', rows, [other, kept[1]], V)
report('P5 negative: a result differing in one window from the row is refused', all_none(rows, V[0]))
rows, kept = good()
flags31.attach('t', rows, [kept[1], kept[0]], V)
report('P5 negative: the other view\'s fit is refused for both views', all_none(rows, V[0]) and all_none(rows, V[1]))
rows, kept = good()
k2 = copy.deepcopy(kept[0])
k2.acted['N6|F0'][2] = True        # says N6 acted where its total equals C
flags31.attach('t', rows, [k2, kept[1]], V)
report('P1 the flag is read from the kept decision, not from the totals: a decision to act with an unchanged total '
       'is written as acting', rows[2][V[0]]['N6_abstain'] is False)

rows, kept = good()
broken = NS(baseline=kept[0].baseline, totals=kept[0].totals, acted={'S|F0': kept[0].acted['S|F0']})
flags31.LOG.clear()
try:
    flags31.attach('t', rows, [broken, kept[1]], V)
    raised = False
except Exception:
    raised = True
report('P7 a failure while making the flags never raises and leaves that view missing',
       not raised and all_none(rows, V[0]) and not all_none(rows, V[1]) and flags31.LOG[0][2] == 'KeyError')
rows, kept = good()
before = [sorted(r) for r in rows]
flags31.attach('t', rows, kept, V)
report('P7 scene-level keys unchanged (main.private field check unaffected)', [sorted(r) for r in rows] == before)


# Wrapper: scoring's view loop calls fit twice, then hands fit to the policy step that calls it three more times.
def make_main():
    r = NS()
    calls = []

    def fit(tag):
        calls.append(tag)
        return result()
    r.fit = fit
    m = NS(r=r, VIEWS=V, calls=calls, policy_fit=[])

    def scoring(name, seed, fail=False):
        rows = rows_for((m.r.fit('v0'), m.r.fit('v1')))
        if fail:
            raise RuntimeError('scoring failed')
        f = m.r.fit
        m.policy_fit.append(f)
        for t in ('p0', 'p1', 'p2'):
            f(t)
        return dict(seed=seed, scenes=rows), {}
    m.scoring = scoring
    return m, fit, scoring


m, orig_fit, orig_scoring = make_main()
with flags31.attached(m):
    out, _ = m.scoring('NDPNet', 's1')
report('wrapper: policy step receives the original fit; flags written from the two view fits',
       m.policy_fit[0] is orig_fit and m.calls == ['v0', 'v1', 'p0', 'p1', 'p2']
       and all(type(r[k]['N6_abstain']) is bool for r in out['scenes'] for k in V))
report('wrapper: scoring and fit restored after the call', m.scoring is orig_scoring and m.r.fit is orig_fit)
m, orig_fit, orig_scoring = make_main()
try:
    with flags31.attached(m):
        m.scoring('NDPNet', 's1', fail=True)
except RuntimeError:
    pass
report('wrapper: restored also when scoring raises (the error itself passes through unchanged)',
       m.scoring is orig_scoring and m.r.fit is orig_fit)

# P9 on hand-made rows.
rows, kept = good()
flags31.attach('t', rows, kept, V)
d = D.decomp(rows, V[0])
ok = all(o for _, o, _ in D.checks(d))
exp = dict(B_S=2.0 / 6, D_I=(1.0 - 0.0 + 0.0 - 0.5) / 6, G_U=2.0 / 6, O=1.0 / 6)
report('P9 hand-made: W2 = B_S + D_I + O, |B_S| <= G_U, counts; values equal the hand calculation',
       ok and all(abs(d[k] - v) <= 1e-15 for k, v in exp.items()))
d = D.decomp(D.shifted(rows, V[0]), V[0])
report('P9 negative: flags shifted by one window fail the sum check', not all(o for _, o, _ in D.checks(d)))

print('RUN RESULT:', 'PASS' if all(RESULTS) else 'FAIL', '(%d cases)' % len(RESULTS))
sys.exit(0 if all(RESULTS) else 1)
