"""Exact replacements in my own copy (code/), from the untouched copy (before/). Each old text must occur exactly once."""
from pathlib import Path

Q = Path(__file__).resolve().parent
EDITS = {
    'staged_r10.py': [
        ("""  F_endpoint    five endpoint aggregates (endpoint40), cells and replicate means only: the same page, Part B
""", """  F_endpoint    five endpoint aggregates (endpoint40), cells and replicate means only: the same page, Part B
  F_decision    per window the signed projection of N6 before its gate, with the threshold of the fold, and the mean length of the
                predicted residual of the fits N6 and S chose (decision41), taken when the fit scored; private, not opened by the
                joint step. It is no part of unfinished(): if it cannot be made or written it is named in unrecorded, nothing waits
"""),
        ("import fields31, projection39, profile39, endpoint40\n", "import fields31, projection39, profile39, endpoint40, decision41\n"),
        ("def certificate_record(out):\n", """def decision_record(out,z,box):
    \"\"\"box: what decision41.watched() took while the fit scored. Raises if nothing was taken: keep() then names it.\"\"\"
    head=dict(source=out.receipts['F'],index=out.index,gate=fields31.gate(out.product.gate))
    if not out.product.gate['pass']:
        return head,{}
    more,arrays=decision41.record(box,z.fit.acted['N6|F0'],out.product.duals[2])
    return dict(head,order_sha256=projection39.C.ids_digest([k for k,*_ in z.fixed_menu]),**more),arrays

def certificate_record(out):
"""),
        ("""        if arm in open_:keep(out,private,arm,build)
    analyses(out,h,draws,todo)
""", """        if arm in open_:keep(out,private,arm,build)
    if kept(out.receipts,'F_decision') is None:keep(out,private,'F_decision',lambda:decision_record(out,h.z,h.decision))
    analyses(out,h,draws,todo)
"""),
        ("""    try:
        z,err=three.one(main,'MTR',seed,ids,origin,view.cuts,view.table,draws,
                        formal(),view.independent,view.tolerance)
""", """    box={}
    try:
        with decision41.watched(box):
            z,err=three.one(main,'MTR',seed,ids,origin,view.cuts,view.table,draws,
                            formal(),view.independent,view.tolerance)
"""),
        ("rows=rows,beside_F=None,seen=dict(F=jf.seen))\n", "rows=rows,beside_F=None,seen=dict(F=jf.seen),decision=box)\n"),
        ("""    store(out,private,THREE)
    if unfinished(out):out.held=held
""", """    store(out,private,THREE)
    keep(out,private,'F_decision',lambda:decision_record(out,z,box))          # last of the F records, and nothing waits for it
    if unfinished(out):out.held=held
"""),
    ],
    'store41.py': [
        ("'F_projection', 'F_profile', 'F_endpoint', 'C_product', 'C_profile')\nNAME", "'F_projection', 'F_profile', 'F_endpoint', 'C_product', 'C_profile', 'F_decision')\nNAME"),
    ],
    'check_records40.py': [
        ("""  F_projection and F_endpoint name the ordered window list of the F journal
""", """    F_decision    the signed projection of N6 before its gate and two lengths, taken when the fit scored. Absent: a HELD line and nothing
                  else. If it is there: folds as in F_statistics; above the threshold of the fold exactly where F_acted says N6 acted, and
                  the same for N6-1se; a value in every window with an axis, acted or not, so that no gain can stand in for it; not in the
                  order of the gain of any arm; the two lengths equal bit for bit where N6 and S chose one fit, and above the thresholds
                  of N1, N2 and CG exactly where these acted if they chose that fit; its second computation within the tolerance
  F_projection, F_endpoint and F_decision name the ordered window list of the F journal
"""),
        ("              F_acted=[a + '|F0' for a in ARMS] + ['N6-1se', 'M1', 'M2', 'replaceable'])\n",
         "              F_acted=[a + '|F0' for a in ARMS] + ['N6-1se', 'M1', 'M2', 'replaceable'],\n"
         "              F_decision=['projection', 'residual_N6', 'residual_S', 'second', 'replaceable', 'defined'])\n"),
        ("'F_endpoint', 'C_product', 'C_profile')\nFIVE", "'F_endpoint', 'C_product', 'C_profile', 'F_decision')\nFIVE"),
        ("C_product=({'formal'}, None))\n", "C_product=({'formal'}, None),\n            F_decision=({'gate', 'order_sha256', 'folds', 'columns'}, {'gate'}))\n"),
        ("selected = lambda v, f:", '''def decision(h, v, s, act, p, ids, f, bad):
    """What the fit had before the gates, against the decisions, choices and gains the seed sealed apart from it."""
    who = 'F_decision: '
    if any(x is None or x[0]['gate'] != h['gate'] for x in (s, act, p)):
        bad.append(who + 'another gate than F_product, F_statistics and F_acted, or one of these cannot be read')
        return
    if not h['gate']['pass']:
        return
    window_list(who, h, ids, bad)
    x, can, there = v['projection'], v['replaceable'] == 1, v['defined'] == 1
    if not all(np.isin(v[k], (0, 1)).all() for k in ('replaceable', 'defined')) or (there & ~can).any() \\
            or not np.array_equal(can, [r['rows'] > 1 + r['order_rows'] for r, _ in f]):
        bad.append(who + 'windows with an input to replace are not those of the F journal')
    if not np.array_equal(x != 0, there):
        bad.append(who + 'a projection must stand in every window with an axis, acted or not, and nowhere else')
    if any((v[k] < 0).any() or not np.array_equal(v[k] > 0, can) for k in ('residual_N6', 'residual_S')):
        bad.append(who + 'a length must stand in every window with an input to replace, and nowhere else')
    if v['second'].shape != (len(ids), 3) or np.abs(np.column_stack((x, v['residual_N6'], v['residual_S'])) - v['second']).max() > p[0]['eps']:
        bad.append(who + 'its two computations differ')
    chosen = {k: [r['chosen'] for r in x] for k, x in s[0]['choices'].items()}
    if h['folds'] != [dict(outer_fold=a, N6={k: chosen['N6|F0'][a][k] for k in ('alpha', 'p', 'tau')}, S={k: chosen['S|F0'][a][k] for k in ('alpha', 'lam')}) for a in range(5)]:
        bad.append(who + 'thresholds or fits are not those of F_statistics')
    t, on, fold = s[1], {k: y == 1 for k, y in act[1].items()}, np.array([features.scenario_fold(k) for k in ids])
    for a in range(5):
        at = can & (fold == a)
        c = {k: fields31.back(y[a]) for k, y in chosen.items()}
        for k in ('N6|F0', 'N6-1se'):
            if not np.array_equal(on[k][at], (there & (np.abs(x) > c[k]['tau']))[at]):
                bad.append(who + '%s did not act in fold %d exactly where the projection is above its threshold' % (k, a))
        long = {c['N6|F0']['alpha']: v['residual_N6']}
        if c['S|F0']['alpha'] in long and not np.array_equal(v['residual_S'][at], v['residual_N6'][at]):
            bad.append(who + 'one fit and two lengths in fold %d' % a)
        long[c['S|F0']['alpha']] = v['residual_S']
        for k in ('N1|F0', 'N2|F0', 'CG|F0'):
            if c[k]['alpha'] in long:
                d = c[k].get('lam', 1.) * long[c[k]['alpha']] - c[k]['tau']
                clear = at & (np.abs(d) > 1e-6)                              # lam before or after the mean: the last digits
                if not np.array_equal(on[k][clear], d[clear] > 0):
                    bad.append(who + '%s did not act in fold %d exactly where the length of its fit is above its threshold' % (k, a))
        for k, y in t.items():                                               # 12 windows or more: no chance order
            g, some = y - t['baseline'], at & there & (y != t['baseline'])
            order = lambda z: np.argsort(z[some], kind='stable')
            if k not in ('baseline', 'S_choice') and some.sum() >= 12 and any(np.array_equal(order(z), order(w * g)) for z in (x, np.abs(x)) for w in (1, -1)):
                bad.append(who + 'in fold %d the projection has the order of the gain of %s' % (a, k))


selected = lambda v, f:'''),
        ("""            bad.append('F_projection: values of a seed whose gate failed')
        return bad
""", """            bad.append('F_projection: values of a seed whose gate failed')
        if latest(self.folders, 'F_decision') is None:
            held.append('F_decision: not stored. It is descriptive, no other record needs it, and nothing waits for it')
        else:
            self.open('F_decision', self.pin, ARRAYS['F_decision'] if passed else [], PLAIN | MORE['F_decision'][not passed], bad)
            self.ask(bad, 'F_decision', lambda: decision(*self.got['F_decision'], s, self.got.get('F_acted'), p, self.ids, self.rows, bad))
        return bad
"""),
    ],
    'seed41.py': [
        ("asks = {a: x[a] for a in ('open', 'changed', 'unlogged', 'passed_over') if x.get(a)}",
         "asks = {a: x[a] for a in ('open', 'changed', 'unlogged', 'passed_over') if [y for y in x.get(a) or () if not y.startswith('F_decision')]}"),
    ],
    'prelabel41.py': [
        ("    out = dict(seed=seed, release=rel.sha,", "    out = dict(decision_record='made' if staged.kept(z.receipts, 'F_decision') else sorted(z.unrecorded.items()), seed=seed, release=rel.sha,"),
    ],
}
for name, edits in EDITS.items():
    text = (Q / 'before' / name).read_text('utf-8')
    for old, new in edits:
        assert text.count(old) == 1, (name, text.count(old), old[:80])
        text = text.replace(old, new)
    (Q / 'code' / name).write_text(text, 'utf-8', newline='\n')
    print(name, len(edits))
