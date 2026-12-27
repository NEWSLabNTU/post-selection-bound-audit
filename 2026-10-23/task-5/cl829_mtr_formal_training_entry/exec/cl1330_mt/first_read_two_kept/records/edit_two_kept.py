"""The change of 2026-12-25 afternoon, made in first_read_two_kept/code only: the supplement of the joint step no longer holds back the main table, and two more private
records per seed, F_gain and F_pick (kept43.py). Each old text must be there exactly once. Usage: edit_two_kept.py"""
from pathlib import Path
C = Path(__file__).resolve().parents[1] / 'code'
EDITS = {
    'staged_r11.py': [
        ("made or written the seed goes on and unrecorded says so.\n",
         "made or written the seed goes on and unrecorded says so. The same holds for F_gain and F_pick (mainline and owner, 2026-12-25).\n"),
        ("  C_product     the C series the paired step needs\n",
         "  F_gain        the gain of every replacement against C-eval; F_pick: which replacement each donor pseudo-target of item 12a picks (kept43);\n"
         "                private, made after the records above and those below that begin with F, not opened by the joint step\n"
         "  C_product     the C series the paired step needs\n"),
        ("import fields31, projection39, profile39, endpoint40, decision42\n", "import fields31, projection39, profile39, endpoint40, decision42, kept43\n"),
        ("def settled(doc):\n",
         "LOOSE=('F_decision','F_gain','F_pick')                                          # never waited for, never asked for by themselves\n\n"
         "def loose(out,private,z,menus):\n"
         "    \"\"\"F_gain and F_pick where they are not stored yet. menus: what kept43.watch() kept; it is let go when both are stored.\"\"\"\n"
         "    for arm,build in kept43.BUILD.items():\n"
         "        if kept(out.receipts,arm) is None:keep(out,private,arm,lambda:build(out,z,menus))\n"
         "    if all(kept(out.receipts,arm) for arm in kept43.BUILD):menus.clear()\n\n"
         "def settled(doc):\n"),
        ("    store(out,private,[arm for arm in open_ if arm in WHERE])\n", "    store(out,private,[arm for arm in open_ if arm in WHERE])\n    loose(out,private,h.z,h.menus)\n"),
        ("        with decision42.watch() as scored:\n", "        with decision42.watch() as scored,kept43.watch() as menus:\n"),
        ("    held=NS(scored=scored,core=core,", "    held=NS(scored=scored,menus=menus,core=core,"),
        ("    store(out,private,THREE)\n", "    store(out,private,THREE)\n    loose(out,private,z,menus)\n"),
        ("    report['gain24']=fitted24.after_joint(products,report,ids)\n    report['gain24']=three.attach_executed(report,products,executed)\n",
         "    try:                       # a fault of the supplement leaves the main table alone; paper29 then leaves its cells blank and check_extra42 names them\n"
         "        report['gain24']=three.attach_executed(dict(report,gain24=fitted24.after_joint(products,report,ids)),products,executed)\n"
         "    except Exception as e:\n"
         "        report['gain24']=None\n"
         "        report['gain24_failure']=type(e).__name__\n")],
    'store41.py': [("'F_decision', 'F_projection',", "'F_decision', 'F_gain', 'F_pick', 'F_projection',")],
    'seed41.py': [
        ("records=sorted(set(said(was)) - set(said(now)) - {'F_decision'})", "records=sorted(set(said(was)) - set(said(now)) - {*staged.LOOSE})"),
        ("All that one has of F is there and says the same. F_decision is waited for nowhere.\"\"\"", "All that one has of F is there and says the same. The records in staged.LOOSE are waited for nowhere.\"\"\""),
        ("set(said(one)) - {'F_decision'} <= set(said(two))", "set(said(one)) - {*staged.LOOSE} <= set(said(two))")],
    'check_records42.py': [
        ("\"\"\"Acceptance of one seed's sealed records. Supersedes check_records40.py (kept); new: F_decision. Run it",
         "\"\"\"Acceptance of one seed's sealed records. Supersedes check_records40.py (kept); new: F_decision, F_gain, F_pick. Run it"),
        ("    F_projection  intervals = the registered function on the stored replicates;",
         "    F_gain, F_pick  not asked for either, and no registered table reads them: what is absent or wrong stands in a HELD line, 'NOT TO BE USED' where it is wrong, and\n"
         "                  refuses nothing. F_gain: one number per replacement of the F journal; where S acted, the one at the place S chose is W1 within the tolerance of\n"
         "                  the two fits; no error behind C-eval is below 0 or further from that of the journal than the largest shift. F_pick: whole numbers, each a place in\n"
         "                  the menu of its window or -1; draws as in F_projection; the mean gain of item 12a came out again in every window with a donor\n"
         "    F_projection  intervals = the registered function on the stored replicates;"),
        ("which input S_donor chose where it acted; of the projection", "which input S_donor chose where it acted; the values of F_gain where S did not act, and which places F_pick names; of the projection"),
        ("'replaceable', 'axis', 'fold'])\n", "'replaceable', 'axis', 'fold'],\n              F_gain=['replacements', 'gain'], F_pick=['draws', 'pick'])\n"),
        ("'counts', 'chosen', 'unit'}, {'gate'}), C_product=", "'counts', 'chosen', 'unit'}, {'gate'}), F_gain=({'gate', 'order_sha256', 'counts', 'meaning', 'largest_shift_mm'}, {'gate'}),\n"
         "            F_pick=({'gate', 'order_sha256', 'counts', 'meaning', 'item_12a'}, {'gate'}), C_product="),
        ("selected = lambda v, f: [0 if c < 0", '''def beside(who, h, got, ids, bad):
    """Gate and windows of a record that stands beside the registered ones. False: there is nothing more to look at."""
    if any(x is not None and x[0]['gate'] != h['gate'] for x in map(got.get, ('F_product', 'F_statistics', 'F_acted'))):
        bad.append(who + 'another gate than the other records')
    if h['gate']['pass']:
        window_list(who, h, ids, bad)
    return h['gate']['pass']


def every_gain(h, v, got, ids, f, bad):
    who = 'F_gain: '
    if not beside(who, h, got, ids, bad):
        return
    size = np.array([r['rows'] - 1 - r['order_rows'] for r, _ in f])
    if not np.array_equal(v['replacements'], size) or h['counts'] != dict(replaceable=int((size > 0).sum()), replacements=int(size.sum())):
        bad.append(who + 'the numbers of replacements are not those of the F journal')
        return
    p, s = got.get('F_product'), got.get('F_statistics')
    if p is None or s is None:
        bad.append(who + 'nothing to compare it with, F_product or F_statistics is not there')
        return
    eps, first, j = p[0]['eps'], np.cumsum(size) - size, s[1]['S_choice']
    at = np.flatnonzero(j >= 0)
    off = abs(v['gain'][first[at] + j[at].astype(int)] - p[1]['W1'][at]) > eps
    if off.any():
        bad.append(who + 'in %d of %d windows where S acted, its gain at the place S chose is not W1' % (off.sum(), len(at)))
    left = np.repeat(p[1]['errors'] - s[1]['baseline'], size) - v['gain']                      # the error of each replacement behind C-eval, mm
    own = np.concatenate([x[1 + r['order_rows']:, 0] for r, x in f])
    if (left < -eps).any() or (abs(left - own) > h['largest_shift_mm'] + eps).any():
        bad.append(who + 'an error behind C-eval below 0, or further from that of the F journal than the shift can move it')


def every_pick(h, v, got, ids, f, bad):
    who = 'F_pick: '
    if not beside(who, h, got, ids, bad):
        return
    size, x, d = np.array([r['rows'] - 1 - r['order_rows'] for r, _ in f]), v['pick'], v['draws']
    if x.shape != (len(f), 20) or not np.isin(d, (0, 20)).all():
        bad.append(who + 'twenty draws per window, or none')
        return
    if (x != np.floor(x)).any() or (x < -1).any() or (x >= size[:, None]).any() or (x[d == 0] != -1).any():
        bad.append(who + 'a place that the menu of its window does not have')
    drawn = int((d > 0).sum())
    if h['counts'] != dict(replaceable=int((size > 0).sum()), empty_pool=len(f) - drawn) or h['item_12a'] != dict(windows=drawn, same_mean=drawn):
        bad.append(who + 'counts, or windows in which the mean of item 12a did not come out again')
    q = got.get('F_projection')
    if q is not None and q[0]['document']['status'] == 'complete' and q[0]['document']['donor_sequence']['draws'] != d.sum():
        bad.append(who + 'other draws than item 12a')


selected = lambda v, f: [0 if c < 0'''),
        ("r'(F|C|F_decision|%s)(_\\d+)?'", "r'(F|C|F_decision|F_gain|F_pick|%s)(_\\d+)?'"),
        ('''        """allowed: its arrays, one value per window and more only where main, second and locked have columns."""\n''',
         '''        """allowed: its arrays, one value per window and more only where main, second, locked and pick have columns; gain has one per replacement."""\n'''
         '''        size = {'gain': sum(r['rows'] - 1 - r['order_rows'] for r, _ in self.rows)} if arm == 'F_gain' else {}\n'''),
        ("            if sorted(v) != sorted(allowed) or any(len(x) != self.n or not np.isfinite(x).all() for x in v.values()):\n",
         "            if sorted(v) != sorted(allowed) or any(len(x) != size.get(k, self.n) or not np.isfinite(x).all() for k, x in v.items()):\n"),
        ("{k for k, x in v.items() if len(x) != self.n or not np.isfinite(x).all()}", "{k for k, x in v.items() if len(x) != size.get(k, self.n) or not np.isfinite(x).all()}"),
        ("        self.ask(bad, 'F_profile', lambda: profile('F',",
         "        for arm, check in (('F_gain', every_gain), ('F_pick', every_pick)):              # beside everything: they refuse nothing\n"
         "            own = []\n"
         "            if latest(self.folders, arm) is None:\n"
         "                held.append(arm + ': absent, it was not kept')\n"
         "                continue\n"
         "            self.open(arm, self.pin, ARRAYS[arm] if passed else [], PLAIN | MORE[arm][not passed], own)\n"
         "            self.ask(own, arm, lambda: check(*self.got[arm], self.got, self.ids, self.rows, own))\n"
         "            held += ['NOT TO BE USED, ' + x for x in own]\n"
         "        self.ask(bad, 'F_profile', lambda: profile('F',")]}
for name, pairs in EDITS.items():
    p = C / name
    t = p.read_bytes().decode('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (name, a, t.count(a))
        t = t.replace(a, b)
    p.write_bytes(t.encode('utf-8'))
    print(name, len(pairs), 'places')
