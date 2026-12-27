"""Version 40, second part: findings of the second reviewer of version 39. Runs make40.py first (its drafts have never been run)."""
import make40 as M
sub, save = M.sub, M.save

s = 'check_records40.py'
sub(s, '''                words and four digests, a row only names of agents, the counts that follow from them and one number (CV)
''', '''                words and four digests, a row only names of agents, the counts that follow from them and one number (CV); the rows
                of C are those of F, apart from the input S chose and the fixed columns
''')
sub(s, '''    F_projection  intervals = the registered function on the stored replicates; counts and ratios agree; losses, actions and
                  deletions of both versions = those of the F journal; what is not computed is absent, never a number
''', '''    F_projection  intervals = the registered function on the stored replicates; L, K and p lie where their replicates do; L, K and
                  p of every version = their own counts; losses, actions, deletions and the windows behind them = those of the F
                  journal; a value is held back exactly where the rule asks for it; what is not computed is absent, never a number
''')
sub(s, '''Tied to the seed by the header alone, not by value: the other arms of the table, the choices, item 12a, the executed share,
item 12b of F, and which draw each replicate row belongs to.
''', '''Tied to the seed by the header alone, not by value: the other arms of the table, the choices, item 12a, the executed share,
item 12b, the donor, companion and raw-ID tables of the projection, the counts of hits, and which draw a replicate row belongs to.
''')
sub(s, "not there (not offered, or its stream failed). HELD lines name what the registered small-cell rules keep back.", "not there (not offered, or its stream failed). HELD lines name what the registered small-cell rules keep back, and files in the\nfolder that are no records and were not looked at.")
sub(s, "    return (all(isinstance(x, str) for x in [r['sid'], *there, *r['outs']]) and", "    return (type(r['slots']) is type(r['outs']) is list and all(isinstance(x, str) for x in [r['sid'], *there, *r['outs']]) and")
sub(s, '''def blanks(x):
    """Paths that a marker in the seed's own list holds back."""
    out = set()
    for mark in x['suppressed']:''', '''def blanks(x):
    """Paths that a marker in the seed's own list holds back -> the number of windows it states."""
    out = {}
    for mark, units in x['suppressed'].items():''')
sub(s, "            out |= {head + p for p, v in leaves(root) for f in fields if parent(root, p) is cell and p.split('/')[-1] == f}\n    return out\n",
    '''            out.update({head + p: units for p, v in leaves(root) for f in fields if parent(root, p) is cell and p.split('/')[-1] == f})
    return out


def due_markers(d):
    """Where publish_point, publish_companion and publish_intervals must hold back, from the numbers of windows the record states."""
    n, c = d['support'], d['companion']
    tv = min(n['donor_gain'], n['donor_loss'])
    out = {'point/%s/%s' % (a, b): n['%s_%s' % (a, b)] for a in ('primary', 'switch', 'stay', 'top1') for b in ('L', 'Kp')}
    out |= {'point/donor/%s/%s' % (a, b): u for a in ('own', 'donor') for b, u in (('gain', n['donor_gain']), ('loss', n['donor_loss']), ('TV', tv))}
    out |= {'point/band_D_mm': n['band'], 'point/B_mm': n['primary_Kp'], 'point/zero_counts': n['primary_Kp'], 'point/gain_side': n['gain'],
            'point/max_bound_violation_mm': n['deletion']}
    out |= {'intervals/' + k: u for k, u in zip(METRICS, (n['primary_L'], n['primary_Kp'], n['primary_Kp'], tv, tv))}
    for m in P3.METHODS:
        for g in P3.GROUPS:
            at, t = 'companion/%s/%s' % (m, g), c[m][g]
            out |= {at: t['top_windows'], at + '/pearson': t['pearson']['n'], at + '/spearman': t['spearman']['n']}
            for a, x in n['companion'][m][g].items():
                for b, u in x.items():
                    k = '%s/sign/%s/%s' % (at, a, b)
                    out |= {k + w: u['windows'] for w in ('', '/action', '/window')} | {k + w + '/donor': u['donor_windows'] for w in ('/action', '/window')}
    return {k: u for k, u in out.items() if u <= 4}
''')
sub(s, '''    return [int(v) for k in (5, 3) for v in ((x[:, k] < -1).sum(), (abs(x[:, k]) > 1).sum())] + [len(x)]
''', '''    return [int(v) for k in (5, 3) for v in ((x[:, k] < -1).sum(), (abs(x[:, k]) > 1).sum())] + [len(x)]


def behind(f):
    """The windows behind the same numbers."""
    d = [x[1:1 + r['order_rows']] for r, x in f]
    return dict({'%s_%s' % (a, b): sum(bool(t(x[:, k]).any()) for x in d) for a, k in (('primary', 5), ('top1', 3))
                 for b, t in (('L', lambda v: v < -1), ('Kp', lambda v: abs(v) > 1))}, deletion=sum(len(x) > 0 for x in d))
''')
sub(s, '''    blank = lambda v: v is None or isinstance(v, list) and all(x is None for x in v)
''', '''    blank = lambda v: v is None or isinstance(v, list) and all(x is None for x in v)
    kept_back = lambda v, units: all(x is None or units == 0 and x == 0 for x in (v if isinstance(v, list) else [v]))
    lone = lambda k: re.fullmatch('companion/[^/]+/[^/]+/pooled', k) and not any(parent(part, k)[q]['n'] for q in ('pearson', 'spearman'))
    if d['suppressed'] != due_markers(d):
        bad.append(who + 'what is held back is not what the small-cell rule holds back')
    if {k: d['support'][k] for k in behind(f)} != behind(f):
        bad.append(who + 'the windows behind the losses, actions or deletions are not those of the F journal')
''')
sub(s, '''        elif blank(v) and (k in hidden or re.fullmatch('companion/[^/]+/[^/]+/pooled', k)):          # or: all values equal
            held.append(who + k)
''', '''        elif blank(v) and (k in hidden or lone(k)):                      # lone: equal values, no window has a correlation of its own
            held.append(who + k)
        elif k in hidden and not kept_back(v, hidden[k]):
            bad.append(who + k + ' has a value beside its marker')
''')
sub(s, '''            if not ok:
                bad.append(who + 'interval %s and its replicates' % k)
''', '''            if not ok:
                bad.append(who + 'interval %s and its replicates' % k)
            elif k in 'LKp' and not v.get('na') and v['interval'] and abs(r[:, j].mean() - p['primary'][k]) > r[:, j].std() + 1e-12:
                bad.append(who + k + ' and its replicates do not belong together')
''')
sub(s, "    small = lambda have, want: have == want or have is None                 # None: held back, checked above\n",
    "    small = lambda have, want: have == want or have is None                 # None: held back where the rule asks for it, see above\n")
sub(s, "or d['bindings'] != P3.bindings() or d['absent'] != P3.ABSENT:\n        bad.append(who + 'seed, site, program, or what is not computed')\n",
    "or d['bindings'] != P3.bindings() or d['absent'] != P3.ABSENT \\\n            or d['bootstrap_order_sha256'] != P3.C.ids_digest(sorted(ids, key=P3.C.utf8_key)):\n"
    "        bad.append(who + 'seed, site, program, order of the draws, or what is not computed')\n")
sub(s, '''    for a, m in (('L', 'loss_hits'), ('p', 'agreement_hits')):
        c = p['primary']
        k = c['losses' if a == 'L' else 'actions']
        if None not in (c[a], c[m], k) and k and not math.isclose(c[a], c[m] / k, rel_tol=1e-12):
            bad.append(who + a + ' is not its own ratio')
''', '''    for at, c in [('primary', p['primary']), *p['variants'].items()]:
        for a, m in (('L', 'loss_hits'), ('K', 'certified'), ('p', 'agreement_hits')):
            k = c['losses' if a == 'L' else 'actions']
            if None not in (c[a], c[m], k) and k and not math.isclose(c[a], c[m] / k, rel_tol=1e-12):
                bad.append(who + '%s of %s is not its own ratio' % (a, at))
''')
# the gate, wherever it can be read; other files; C without its records
sub(s, '''        self.ids = [r['sid'] for r, _ in self.rows]
''', '''        self.ids = [r['sid'] for r, _ in self.rows]
        self.passed = None                                                   # from the first record that says it and can be read
        for arm in ('F_product', 'F_statistics', 'F_acted'):
            try:
                self.passed = bool(json.loads(latest(folders, arm).partition(b'\\n')[0])['gate']['pass'])
                break
            except Exception:
                pass
        other = sorted({p.name for x in folders for p in Path(x).iterdir() if p.is_file() and not re.fullmatch(r'(F|C|%s)(_\\d+)?' % '|'.join(ALL), p.name)})
        if other:
            self.held.append('%d files in the folder that are no records, not looked at: %s' % (len(other), ', '.join(other[:5])))
''')
sub(s, '''        first = latest(self.folders, 'F_product') or latest(self.folders, 'F_statistics')
        passed = self.passed = bool(first and json.loads(first.partition(b'\\n')[0])['gate']['pass'])
        for arm in ('F_product', 'F_statistics', 'F_acted', 'F_projection', 'F_profile', 'F_endpoint'):
''', '''        passed = self.passed
        if passed is None:
            bad.append('gate not known: no record that states it can be read, so the others are not judged')
            bad += [arm + ': absent' for arm in ALL[:6] if latest(self.folders, arm) is None]
            return bad
        for arm in ALL[:6]:
''')
sub(s, '''FIVE = list(P4.NATIVE + P4.PAIRS)
''', '''ALL = ('F_product', 'F_statistics', 'F_acted', 'F_projection', 'F_profile', 'F_endpoint', 'C_product', 'C_profile')
FIVE = list(P4.NATIVE + P4.PAIRS)
''')
sub(s, '''        blob = latest(self.folders, 'C')
        if not self.passed:
''', '''        blob = latest(self.folders, 'C')
        if self.passed is None:
            return 'not judged', ['the gate is not known']
        if not self.passed:
''')
sub(s, '''        if not there and (bad or len(c) != self.n):
            return 'not there',''', '''        if not there and any(not re.match('C: layout after window', x) for x in bad):
            return 'refused', bad
        if not there and (bad or len(c) != self.n):
            return 'not there',''')
sub(s, '''            if head['seed'] != self.seed or head['formal'] != self.pin or [r['sid'] for r, _ in c] != [r['sid'] for r, _ in self.rows] \\
                    or [r['selected'] for r, _ in c] != at:
                bad.append('C: seed, F journal, windows or chosen inputs differ from F')
''', '''            same = lambda rows: [{k: v for k, v in r.items() if k not in ('selected', 'fixed')} for r, _ in rows]
            if head['seed'] != self.seed or head['formal'] != self.pin or same(c) != same(self.rows) or [r['selected'] for r, _ in c] != at:
                bad.append('C: seed, F journal, windows with their agents, CV loss or chosen inputs differ from F')
''')
sub(s, "'passed' if s.passed else 'failed')", "{True: 'passed', False: 'failed', None: 'not known'}[s.passed])")

s = 'check_extra40.py'
sub(s, 'main table and supplement as soon as one seed passed, the four members\nbeside them,', 'main table and supplement as soon as one seed passed, no blank cell in the\nsupplement but where the sealed record of a seed itself says why, the four members beside them,')
sub(s, 'import hashlib\nimport json\nimport sys\nfrom pathlib import Path\n', 'import csv\nimport hashlib\nimport json\nimport sys\nfrom io import StringIO\nfrom pathlib import Path\n')
sub(s, "    m.files[''] = names                                              # the window list, for contents()\n",
    "    lacking = {str(s): (x.executed or {}).get('absent', 'no record') for s, x in parts.items() if x.product.gate['pass'] and 'windows' not in (x.executed or {})}\n"
    "    m.files[''] = names, lacking                                     # for contents() and supplement()\n")
sub(s, '''def due_of_C(''', '''def supplement(text, passers, lacking):
    """The registered programs hand this table over even when they could not fill it, and say so in one of its cells only.
    lacking: seed -> why its sealed record has no executed share."""
    bad, held, members = [], [], list(map(str, passers)) + ['mean'] * (len(passers) >= 2)
    rows = list(csv.DictReader(StringIO(text), delimiter='\\t'))
    if [r['member'] for r in rows] != members:
        bad.append('rows %s instead of %s' % ([r['member'] for r in rows], members))
    for r in rows:
        gone = [k for k, v in r.items() if v in ('', None) and k != 'empty_double_fallback']
        if gone or r['D_A_status'] != 'same_read':
            why = lacking.get(r['member']) or r['member'] == 'mean' and ', '.join(lacking.values())
            own = set(gone) <= set(paper29.SIGNED)
            (held if why and own else bad).append('%s, %d blank cells, %s' % (r['member'], len(gone), why if why and own else r['D_A_status']))
    return [['%s: %s' % (N['supplement'], x) for x in y] for y in (bad, held)]


def due_of_C(''')
sub(s, '''        if 'C' not in state['receipts']:
''', '''        if 'C' not in state['receipts'] and not state['failure'] and any((Path(f) / 'C').exists() for f in folders):
            bad.append('C of %s: a journal lies with the records, but the stored state names neither its receipt nor a failure' % s)
            continue
        if 'C' not in state['receipts']:
''')
sub(s, "    for state, _ in seeds:\n        s = str(state['seed'])", "    for state, folders in seeds:\n        s = str(state['seed'])")
sub(s, '''    if kind == 'projection' and not stated:
        bad.append('what is not computed is not named as absent')
''', '''    if kind == 'projection' and not stated:
        bad.append('what is not computed is not named as absent')
    if kind == 'statistics':
        bad += ['item 12a, %s of %s: %d windows and no value' % (k, s, c['used']) for k, v in (d['beside_the_tables'].get('item_12a') or {}).items()
                for s, c in v['per'].items() if c['used'] > 4 and c.get('point') is None]
''')
sub(s, "json.loads(files[N['exit']]), set(files[''])\n", "json.loads(files[N['exit']]), set(files[''][0])\n")
sub(s, '''                bad += a + contents(key, json.loads(have), windows)
                held += h
''', '''                bad += a + contents(key, json.loads(have), windows)
                held += h
            elif key == 'supplement':
                a, h = supplement(have.decode('utf-8'), want['passers'], files[''][1])
                bad += a
                held += h
''')
if __name__ == '__main__':
    save()
