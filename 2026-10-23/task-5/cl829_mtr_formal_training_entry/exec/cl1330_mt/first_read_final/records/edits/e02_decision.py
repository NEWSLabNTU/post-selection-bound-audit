"""Edit 2: the record F_decision. staged_r10 -> staged_r11, check_records40 -> check_records42, SHAPES40 -> SHAPES42, check_extra40 -> check_extra42."""
import os
import re
from pathlib import Path
R = Path(__file__).resolve().parents[2]
C = R / 'code'
for a, b in (('staged_r10.py', 'staged_r11.py'), ('check_records40.py', 'check_records42.py'), ('SHAPES40.txt', 'SHAPES42.txt'), ('check_extra40.py', 'check_extra42.py')):
    os.rename(C / a, C / b)
for p in [*C.glob('*.py'), *(R / 'rehearsal').glob('*.py')]:
    t = p.read_text('utf-8')
    u = re.sub(r'staged_r10', 'staged_r11', re.sub(r'check_records40', 'check_records42', re.sub('SHAPES40', 'SHAPES42', re.sub('check_extra40', 'check_extra42', t))))
    if u != t:
        p.write_text(u, 'utf-8', newline='\n')
        print('names in', p.name)


def change(name, *pairs):
    p = R / name
    t = p.read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a[:70])
        t = t.replace(a, b)
    p.write_text(t, 'utf-8', newline='\n')


D = C / 'decision42.py'
t = D.read_text('utf-8')
at = t.index('ARRAYS = (')
D.write_text(t[:at] + '''ARRAYS = ('projection', 'residual_N6_mm', 'residual_S_mm', 'replaceable', 'axis', 'fold')
UNIT = 'projection: m, summed over the thirty frames, before the threshold; residuals: mean length per frame, mm; 0 where replaceable is 0'


def taken(port, fit, dev):
    """The arrays, from the objects the fit scored with. What N6 decided on must be the size of the projection given here."""
    out = {k: np.zeros(dev.n) for k in ARRAYS}
    out['fold'][:], out['replaceable'][:] = dev.fold, dev.repl
    for a in range(5):
        x, six, s = port['n6'][a], *(fit.per_fold[k][a]['chosen'] for k in ('N6|F0', 'S|F0'))
        where, at = x['te'], x['pte']
        f = port['fields']('N6', a, six['alpha'])
        inner, axis = f['ip'][at], f['has'][at]
        need(x['ch']['tau'] == six['tau'] and np.array_equal(where, np.flatnonzero(dev.repl & (dev.fold == a))))
        need(np.array_equal(x['sc'], np.where(axis & (inner != 0), np.abs(inner), np.nan), equal_nan=True))
        out['projection'][where], out['axis'][where] = inner, axis
        out['residual_N6_mm'][where] = gate_score(port['BASEB'][six['alpha']][a][where])
        out['residual_S_mm'][where] = gate_score(port['BASEB'][s['alpha']][a][where])
    return out


@contextmanager
def watch():
    """While it is open, the fit is called with its reference port. box: the arrays, or the word for what went wrong."""
    box, right = {}, cl298_core.score_ext

    def with_port(dev, *a, **k):
        port = {}
        fit = right(dev, *a, _debug=port, **k)
        try:
            box.update(taken(port, fit, dev))
        except Exception as e:
            box['fault'] = type(e).__name__
        return fit
    cl298_core.score_ext = with_port
    try:
        yield box
    finally:
        cl298_core.score_ext = right


def record(out, z, box):
    """(header, arrays). An exception here is one record that is not there, nothing else."""
    head = dict(source=out.receipts['F'], index=out.index, gate=fields31.gate(out.product.gate))
    if not out.product.gate['pass']:
        return head, {}
    need(set(box) == set(ARRAYS))                        # 'fault' stands in it where they could not be taken
    can, axis, p = box['replaceable'] == 1, box['axis'] == 1, box['projection']
    pick = {'N6': ('outer_fold', 'alpha', 'p', 'tau'), 'S': ('outer_fold', 'alpha', 'lam', 'tau')}
    head.update(unit=UNIT, order_sha256=projection39.C.ids_digest([k for k, *_ in z.fixed_menu]),
                chosen={arm: [{k: fields31.plain(dict(x['chosen'], outer_fold=x['outer_fold'])[k]) for k in keys} for x in z.fit.per_fold[arm + '|F0']] for arm, keys in pick.items()},
                counts=dict(replaceable=int(can.sum()), without_axis=int((can & ~axis).sum()), projection_zero=int((axis & (p == 0)).sum()),
                            not_scored_by_N6=int(z.fit.checks['N_forced_not_acting_outer_windows']['N6|F0'])))
    return head, box
''', 'utf-8', newline='\n')
change('code/staged_r11.py',
 ('"""MTR WOMD (241), CL1334. Supersedes staged_r9.py back to staged_r2.py and staged.py (167e690a), all kept.\n',
  '"""MTR WOMD (241), CL1341. Supersedes staged_r10.py (3df69cc5, kept with the delivery of 2026-12-23) and the versions before it. New against r10: F_decision,\n'
  'and nothing else. It stands beside the others: unfinished() does not name it, no analysis and no joint step reads it, and where it cannot be\n'
  'made or written the seed goes on and unrecorded says so.\n'),
 ("  C_product     the C series the paired step needs\n", "  F_decision    three quantities per window the fit used when it scored (decision42); private, not opened by the joint step\n  C_product     the C series the paired step needs\n"),
 ("import fields31, projection39, profile39, endpoint40\n", "import fields31, projection39, profile39, endpoint40, decision42\n"),
 ("""        z,err=three.one(main,'MTR',seed,ids,origin,view.cuts,view.table,draws,
                        formal(),view.independent,view.tolerance)
""", """        with decision42.watch() as scored:
            z,err=three.one(main,'MTR',seed,ids,origin,view.cuts,view.table,draws,
                            formal(),view.independent,view.tolerance)
"""),
 ("""    keep(out,private,'F_acted',lambda:acted_record(out,z))
    analyses(out,held,draws,THREE)
""", """    keep(out,private,'F_acted',lambda:acted_record(out,z))
    keep(out,private,'F_decision',lambda:decision42.record(out,z,scored))
    analyses(out,held,draws,THREE)
"""),
 ("""    held=NS(core=core,ids=ids,""", """    held=NS(scored=scored,core=core,ids=ids,"""),
 ("""        if arm in open_:keep(out,private,arm,build)
""", """        if arm in open_:keep(out,private,arm,build)
    if kept(out.receipts,'F_decision') is None:                                  # never asked for by itself
        keep(out,private,'F_decision',lambda:decision42.record(out,h.z,h.scored))
"""))
change('code/store41.py', ("'F_acted', 'F_projection'", "'F_acted', 'F_decision', 'F_projection'"))
change('code/seed41.py', ("F_RECORDS = ('F', 'F_product', 'F_statistics', 'F_acted') + staged.THREE", "F_RECORDS = ('F', 'F_product', 'F_statistics', 'F_acted', 'F_decision') + staged.THREE"))
change('code/check_records42.py',
 ('"""Acceptance of one seed\'s sealed records. Supersedes check_records39.py (kept).', '"""Acceptance of one seed\'s sealed records. Supersedes check_records40.py (kept); new: F_decision.'),
 ("              F_acted=[a + '|F0' for a in ARMS] + ['N6-1se', 'M1', 'M2', 'replaceable'])\n",
  "              F_acted=[a + '|F0' for a in ARMS] + ['N6-1se', 'M1', 'M2', 'replaceable'],\n              F_decision=['projection', 'residual_N6_mm', 'residual_S_mm', 'replaceable', 'axis', 'fold'])\n"),
 ("            F_acted=({'gate', 'order_sha256', 'counts', 'arms'}, {'gate'}),", "            F_acted=({'gate', 'order_sha256', 'counts', 'arms'}, {'gate'}), F_decision=({'gate', 'order_sha256', 'counts', 'chosen', 'unit'}, {'gate'}),"),
 ("""selected = lambda v, f:""", """def decision(h, v, s, flags, p, ids, f, bad):
    \"\"\"The quantities N6 and S decided by, against the decisions and thresholds the seed has sealed elsewhere. s, flags, p: F_statistics, F_acted
    and F_product, or None. A projection worked out from the gains is 0 wherever N6 did not act, or breaks the rule below in some window.\"\"\"
    who = 'F_decision: '
    if any(x is not None and x[0]['gate'] != h['gate'] for x in (s, flags, p)):
        bad.append(who + 'another gate than the other records')
    if not h['gate']['pass']:
        return
    window_list(who, h, ids, bad)
    x, fold = v['projection'], np.array([features.scenario_fold(k) for k in ids])
    if not all(np.isin(v[k], (0, 1)).all() for k in ('replaceable', 'axis')) or not np.array_equal(v['fold'], fold):
        bad.append(who + 'a flag that is neither 0 nor 1, or another fold')
        return
    can, axis = v['replaceable'] == 1, v['axis'] == 1
    if not np.array_equal(can, [r['rows'] > 1 + r['order_rows'] for r, _ in f]) or (axis & ~can).any():
        bad.append(who + 'windows with an input to replace are not those of the F journal')
    if any((v[k][~can] != 0).any() for k in ('projection', 'residual_N6_mm', 'residual_S_mm')) or (x[~axis] != 0).any():
        bad.append(who + 'a quantity where there is none')
    if any((v[k][can] <= 0).any() for k in ('residual_N6_mm', 'residual_S_mm')):
        bad.append(who + 'a predicted residual without a length')
    if (abs(x) > .9 * v['residual_N6_mm']).any():        # an axis of mean length 1 over thirty frames is at most 30 long in one of them
        bad.append(who + 'a projection longer than its residual allows: another unit, or another quantity')
    zero = int((axis & (x == 0)).sum())
    if zero or h['counts'] != dict(replaceable=int(can.sum()), without_axis=int((can & ~axis).sum()), projection_zero=zero, not_scored_by_N6=int((can & (x == 0)).sum())):
        bad.append(who + 'projections of exactly 0, or counts that are not those of the arrays: N6 scored other windows')
    tau = np.array([fields31.back(r)['tau'] for r in h['chosen']['N6']])
    on = axis & (x != 0) & (abs(x) > tau[fold])
    if flags is not None and not np.array_equal(on, flags[1]['N6|F0'] == 1):
        bad.append(who + 'N6 did not act where its projection is above the threshold of the fold, and only there')
    if s is not None:
        for arm in ('N6', 'S'):
            there = [dict(r['chosen'], outer_fold=r['outer_fold']) for r in s[0]['choices'][arm + '|F0']]
            if [r['outer_fold'] for r in h['chosen'][arm]] != list(range(5)) or any(r != {k: q[k] for k in r} for r, q in zip(h['chosen'][arm], there)):
                bad.append(who + 'the choices of ' + arm + ' are not those of F_statistics')


selected = lambda v, f:"""),
 ("""if p.is_file() and not re.fullmatch(r'(F|C|%s)(_\\d+)?' % '|'.join(ALL), p.name)})""", """if p.is_file() and not re.fullmatch(r'(F|C|F_decision|%s)(_\\d+)?' % '|'.join(ALL), p.name)})"""),
 ("""        self.ask(bad, 'F_profile', lambda: profile('F',""", """        if latest(self.folders, 'F_decision') is None:   # asked for by nobody but a later table: named, no reason to refuse
            held.append('F_decision: absent, the three quantities per window were not kept')
        else:
            self.open('F_decision', self.pin, ARRAYS['F_decision'] if passed else [], PLAIN | MORE['F_decision'][not passed], bad)
            self.ask(bad, 'F_decision', lambda: decision(*self.got['F_decision'], s, self.got.get('F_acted'), p, self.ids, self.rows, bad))
        self.ask(bad, 'F_profile', lambda: profile('F',"""))
print('done')
