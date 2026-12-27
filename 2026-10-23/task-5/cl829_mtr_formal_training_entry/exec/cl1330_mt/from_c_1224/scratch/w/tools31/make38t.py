"""The tests of version 38 from those of version 36/37, and what the second review asked for."""
from pathlib import Path
import re
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
SRC = {p.name.replace('36', '38'): p for p in F.glob('*36.py') if p.name not in ('endpoint36.py', 'check_extra36.py', 'check_records36.py', 'make_names36.py',
                                                                                  'run_seed36.py', 'drive36.py', 'assemble36.py')}
SRC.update({'run_seed38.py': F / 'run_seed37.py', 'drive38.py': F / 'drive37.py'})
T = {}
for name, p in SRC.items():
    t = p.read_text('utf-8')
    for a, b in (('staged_r7', 'staged_r8'), ('check_extra36', 'check_extra38'), ('check_records36', 'check_records38'), ('old_journal36', 'old_journal38'),
                 ('ndpnet36', 'ndpnet38'), ('check_code36', 'check_code38'), ('drive37', 'drive38'), ('drive36', 'drive38')):
        t = t.replace(a, b)
    T[name] = re.sub(r'\b(run_[a-z]+)3[67]\b', r'\g<1>38', t)


def sub(name, old, new, n=1):
    assert T[name].count(old) == n, (name, T[name].count(old), old[:90])
    T[name] = T[name].replace(old, new)


# ---------------------------------------------------------------- made-up data with small cells and few neighbours
T['made38.py'] = '''"""made35.py (unchanged) with kinds of windows its seeds never had. change(modes) replaces its window() and streams:
  menus   windows without outside candidates have fewer neighbours, as in the real set: 0, 1, 2, 5, 12; the last window has none
  top1    the most probable path is the same for every input except in three windows: small cells of the Top-1 version
  flat    in all windows but three every deletion leaves the paths of S0: small cells almost everywhere
  six     as flat, but six windows keep their deletions: more than four, and some draws hold none of them
The changes are those of the second reviewer's gen3.py (records/evidence_r7)."""
import made35
from made35 import *

FEW = {n - 1: 0, n - 2: 1, n - 3: 2, 10: 5, 12: 12}
occupied = lambda m: sum(s is not None for s in m.slots) - 1


def change(modes):
    base, cert = made35.window, made35.certificate

    def window(seed, i, large, good, kind='raw'):
        m, raw, y, cv, o = base(seed, i, large, good, kind)
        keep = {'flat': (7, 8, 11), 'six': (7, 8, 11, 13, 14, 15)}
        if 'top1' in modes and i not in (7, 8, 11):
            raw['probs'][:] = raw['probs'][0]
        if any(k in modes and i not in v for k, v in keep.items()):
            for k in ('traj', 'kept_ids', 'probs'):
                raw[k][1:32] = raw[k][0]
        raw['top1'] = raw['probs'].argmax(1).astype(np.int16)
        raw['kept_traj'] = raw['traj'][np.arange(len(raw['traj']))[:, None], raw['kept_ids']]
        if 'menus' in modes and i in FEW:
            k = 1 + FEW[i]
            slots = SLOTS[:k] + [None] * (32 - k)
            raw = {a: b[:k] for a, b in raw.items()}
            stage = dict(context=m.stage['context'][:k - 1], outside=[])
            m = NS(**dict(vars(m), slots=slots, outs=[], physical=native.menu(slots, []), stage=stage, objects=stage))
            o = o[:k - 1]
        return m, raw, y, cv, o

    def certificate(seed, i, a):
        """Drawn for the whole menu, then cut, so that the numbers do not depend on the mode."""
        if len(a['probs']) in {1 + k for k in FEW.values()} and 'menus' in modes:
            whole = cert(seed, i, base(seed, i, 6, True)[1])
            return {k: v[:len(a['probs'])] for k, v in whole.items()}
        return cert(seed, i, a)

    def seed_inputs(seed, large, good, reads, kind='raw'):
        view, c, _, binding = made35_inputs(seed, large, good, reads, kind)
        rows = [window(seed, i, large, good, kind) for i in range(n)]

        def side():
            for m, a, y, cv, o in rows:
                reads['second view'] += 1
                L = len(m.outs)
                common, ctx = main.features.history_columns(m.history, occupied(m) + L, L)
                yield m, a, [0.] * 18 if ctx is None else ctx, common[4], y

        def order():
            for m, a, y, cv, o in rows:
                reads['O_CERT'] += 1
                yield m.sid, [s for s in m.slots[1:] if s is not None], o
        view.independent = side()
        binding.counts = (n, sum(len(m.physical) for m, *_ in rows), sum(occupied(m) for m, *_ in rows))
        return view, c, order(), binding
    made35_inputs = made35.seed_inputs
    made35.window, made35.certificate = window, certificate
    return window, certificate, seed_inputs
'''

# ---------------------------------------------------------------- the seed process
s = 'run_seed38.py'
sub(s, 'import made35 as d\n', 'import made38 as d\n')
sub(s, "  FDE_column    an array", '''  no_C          the parent offers no C
  menus, top1, flat, six        not faults: kinds of windows of made38.py
  FDE_column    an array''')
sub(s, '''view, cert, order, binding = d.seed_inputs(''', '''KINDS = [f for f in faults if f in ('menus', 'top1', 'flat', 'six')]
if KINDS:
    d.window, d.certificate, d.seed_inputs = d.change(KINDS)
view, cert, order, binding = d.seed_inputs(''')
sub(s, "z = staged.seed_stage(seed, d.ids, range(d.n), view, d.draws, cert, order, sink, binding)", "z = staged.seed_stage(seed, d.ids, range(d.n), view, d.draws, None if 'no_C' in faults else cert, order, sink, binding)")
sub(s, '''        for name, bad in (('stops early', lambda: (x for i, x in enumerate(F2()) if i < d.n - 1)), ('out of order', lambda: reversed(list(F2())))):
''', '''        other = d.SEEDS[(d.SEEDS.index(seed) + 1) % 3]
        for name, bad in (('stops early', lambda: (x for i, x in enumerate(F2()) if i < d.n - 1)), ('out of order', lambda: reversed(list(F2()))),
                          ('F of another seed', lambda: ((m, raw) for m, raw, *_ in (d.window(other, i, large, good == 'good', kind) for i in range(d.n)))),
                          ('C instead of F', C2)):
''')
sub(s, '''    left = staged.finish(''', '''        try:
            staged.finish(z, d.Folder(folder / 'later_other_draws'), d.draws[::-1], F2(), C2())
            refused.append(['other draws', 'taken'])
        except Exception:
            refused.append(['other draws', 'refused', before[:2] == (dict(z.receipts), staged.unfinished(z)) and before[2] is z.held.rows])
        if 'C' in z.receipts and staged.settled(z.projection) and staged.settled(z.profile) and staged.settled(z.endpoint):
            try:
                staged.finish(z, d.Folder(folder / 'later_F_as_C'), d.draws, None, F2())
                refused.append(['F instead of C', 'taken'])
            except ValueError:
                refused.append(['F instead of C', 'refused', before[:2] == (dict(z.receipts), staged.unfinished(z)) and before[2] is z.held.rows])
    if any(f in staged.WHERE.values() for f in ()) or 'finish_fails' in faults:
        # the writes of finish() itself fail: what it computed is right, but the sealed document is still the failed one
        box = d.Folder(folder / 'later_no_write', [a + '_%d' % k for a in staged.WHERE for k in range(2, 6)])
        first = staged.finish(z, box, d.draws, *((F2(), C2()) if again else ()))
        refused.append(['writes of finish() fail', first, z.held is not None])
    left = staged.finish(''')
T[s] = T[s].replace("    if any(f in staged.WHERE.values() for f in ()) or 'finish_fails' in faults:\n", "    if 'finish_fails' in faults:\n")
sub(s, "  no_C          the parent", "  finish_fails  with another fault: the first finish() cannot write either, the second can\n  no_C          the parent")

# ---------------------------------------------------------------- joint route
s = 'run_joint38.py'
sub(s, "import check_extra38\n", "import check_extra38\nimport check_records38\n")
sub(s, "code, absent, held = check_extra38.verdict(origin.root, d.n, [[f] for f in folders])\nd.check('acceptance of the three new members: nothing absent', (code in (0, 2), absent), (True, []))\n",
    '''seeds = [(x['handed'], [f]) for x, f in zip(rec, folders)]
code, absent, held = check_extra38.verdict(origin.root, seeds)
d.check('acceptance: every member is what the sealed records give, nothing absent', (code in (0, 2), absent), (True, []))
for f, g in zip(folders, gates):
    v = check_records38.verdict(f)
    d.check(f.name + ': acceptance of its records', (v[0], v[1], v[2], v[3]), (0, [], 'accepted' if g == 'p' else 'not due', []))
''')

s = 'run_missing38.py'
sub(s, "'KEYS33.txt', 'NAMES36.txt'):", "'KEYS33.txt'):")
sub(s, "code, absent, held = check_extra38.verdict(origin.root, d.n, [[runs / x] for x in ('s06', 's07', 's08')])",
    "code, absent, held = check_extra38.verdict(origin.root, [(J(runs / x / 'receipts.json')['handed'], [runs / x]) for x in ('s06', 's07', 's08')])")

s = 'run_endpoint38.py'
sub(s, "K.X.record(", "K.record(")
T['check_code38.py'] = T['check_code38.py'].replace("staged_r8.py', 7)", "staged_r8.py', LOST)")

# ---------------------------------------------------------------- records
s = 'run_records38.py'
T[s] = T[s].replace('K.X.record', 'K.record')
sub(s, "d.check('good records', K.verdict(folder), (0, []))\n", '''good = K.verdict(folder)
d.check('good records', good[:4], (0, [], 'accepted' if passed else 'not due', []))
print('       held back:', len(good[4]), good[5])
''')
sub(s, '''    code, bad = K.verdict(f)
    d.check('refused: ' + name, code, 1)
    print('       named:', bad)
''', '''    code, bad, state, of_C, _, _ = K.verdict(f)
    # A change in a record of C must never touch the verdict on F, and one in F is named on the side of F.
    d.check('refused: ' + name, (code, bool(bad), state if arm[0] == 'C' else 'any'), (1, arm[0] == 'F', 'refused' if arm[0] == 'C' else 'any'))
    print('       named:', bad, of_C)
''')
sub(s, "d.check('a record written later in another folder counts, and is accepted', K.verdict(folder, later), (0, []))",
    "d.check('a record written later in another folder counts, and is accepted', K.verdict(folder, later)[:2], (0, []))")
sub(s, "seeds = ['s06', 's07', 's08']\n", '''KNOWN = ['mean_m', 'median_m', 'n', 'seed', 'unit', 'windows', 'cells', 'status', 'A95', 'arm']
FIVES = [ROWS[i:i + 5] for i in range(0, d.n, 5)]
values = lambda f: lambda b: (lambda h, v: (lambda w: wire(dict(h, arrays=[[k, list(x.shape)] for k, x in w.items()])) + b''.join(
    np.asarray(x, dtype='<f8').tobytes() for x in w.values()))({**v, **f(v)}))(*K.record(b))
for arm in DOCS:
    variant('failure holds numbers under known names in ' + arm, arm, document(lambda x: x.update(failure=dict(zip(KNOWN, ROWS)))))
    variant('failure holds five lists of five in ' + arm, arm, document(lambda x: x.update(failure=FIVES)))
    variant('failure holds a text with digits in ' + arm, arm, document(lambda x: x.update(failure=' '.join(map(str, ROWS)))))
variant('a marker per window, intervals/, in F_projection', 'F_projection', document(lambda x: x.setdefault('suppressed', {}).update({'intervals/' + w: 1 for w in d.ids})))
variant('a marker per window, point/, in F_projection', 'F_projection', document(lambda x: x.setdefault('suppressed', {}).update({'point/' + w: 1 for w in d.ids})))
variant('a registered marker with a value in F_projection', 'F_projection', document(lambda x: x.setdefault('suppressed', {}).update({'intervals/L': 812.5})))
variant('E of the table moved by 100 mm', 'F_statistics', head(lambda x: x['table']['E'].update(mean=x['table']['E']['mean'] + 100)))
variant('gate of F_statistics turned round', 'F_statistics', head(lambda x: x['gate'].update({'pass': not passed})))
if passed:
    cross = folder.parent / ('s07' if folder.name[:3] == 's06' else 's06')
    theirs = lambda arm: K.record((cross / arm).read_bytes())[1]
    def exchange(x):
        for r in x['replicates']:
            r[0], r[1] = r[1], r[0]
    variant('replicate columns L and K of F_projection exchanged', 'F_projection', document(exchange))
    variant('replicates of F_projection hold one value per window', 'F_projection', document(lambda x: x.update(replicates=[(ROWS * 200)[i:i + 5] for i in range(0, 5000, 5)])))
    variant('replicates of F_projection of another seed', 'F_projection', document(lambda x: x.update(replicates=json.loads((cross / 'F_projection').read_bytes())['document']['replicates'])))
    variant('W2 larger by 50 mm in every window', 'F_product', values(lambda v: dict(W2=v['W2'] + 50)))
    variant('W1 and W4 exchanged', 'F_product', values(lambda v: dict(W1=v['W4'], W4=v['W1'])))
    variant('W1 to W4 moved by one window', 'F_product', values(lambda v: {k: np.roll(v[k], 1) for k in ('W1', 'W2', 'W3', 'W4')}))
    variant('all but the errors of F_product of another seed', 'F_product', values(lambda v: {k: x for k, x in theirs('F_product').items() if k != 'errors'}))
    variant('S and N6 of F_statistics exchanged', 'F_statistics', values(lambda v: {'S|F0': v['N6|F0'], 'N6|F0': v['S|F0']}))
    variant('five of the six ratios of item 12a gone', 'F_product', head(lambda x: x.update(item_12a=dict([sorted(x['item_12a'].items())[0]]))))
    variant('N6 and S of C_product exchanged', 'C_product', values(lambda v: dict(locked=v['locked'][:, [0, 2, 1, 3, 4]])))
    variant('values of C_product of another seed', 'C_product', values(lambda v: theirs('C_product')))
    variant('C_product all zero', 'C_product', values(lambda v: {k: 0 * x for k, x in v.items()}))
    variant('transfer of C_product of another seed', 'C_product', values(lambda v: dict(transfer=theirs('C_product')['transfer'])))
    # C is not there: F has its own verdict, and damage in F is still named one by one
    f = out / 'no C'
    shutil.copytree(folder, f, ignore=shutil.ignore_patterns('C', 'C_*'))
    d.check('C not offered: F accepted, C not there', K.verdict(f)[:4], (3, [], 'not there', ['no journal: not offered']))
    f = out / 'half C'
    shutil.copytree(folder, f, ignore=shutil.ignore_patterns('C', 'C_*'))
    (f / 'C').write_bytes((folder / 'C').read_bytes()[:-9999])
    d.check('the C stream broke: F accepted, C not there', K.verdict(f)[:3], (3, [], 'not there'))
    for arm, change in (('F_statistics', head(lambda x: x.update(table=None))), ('F_product', values(lambda v: dict(errors=v['errors'] + 1000))),
                        ('F_endpoint', document(lambda x: x.update(cells={}, unit='km'))), ('F_profile', document(lambda x: x.update(cells={})))):
        (f / arm).write_bytes(change((folder / arm).read_bytes()))
    code, bad, state, of_C, _, _ = K.verdict(f)
    d.check('and four damaged F records beside it: refused, each of the four named', (code, state, sorted({x.split(':')[0] for x in bad})),
            (1, 'not there', ['F_endpoint', 'F_product', 'F_profile', 'F_statistics']))
    print('       named:', bad)
seeds = ['s06', 's07', 's08']
''')

# ---------------------------------------------------------------- refusals
s = 'run_refuse38.py'
T[s] = re.sub(r"check_extra38\.verdict\(root, d\.n, where\((good|folders)\)\)", r"accepted(root, \1)", T[s])
sub(s, "where = lambda folders: [[f] + [f / 'later'] * (f / 'later').exists() for f in folders]\n", '''HAVE = {}


def accepted(root, folders, state='receipts.json'):
    """check_extra38 on one folder. The repeated joint step of the same three seeds is kept."""
    seeds = []
    for f in folders:
        done = state if (f / state).exists() else 'receipts.json'
        seeds.append((J(f / done)['handed'], [f] + [f / 'later'] * (done == 'finished.json')))
    offered = json.loads((root / N['certificate']).read_bytes())['seeds'] if (root / N['certificate']).exists() else {}
    key = str((sorted(offered), seeds))
    if key not in HAVE:
        try:
            HAVE[key] = check_extra38.rebuild(seeds, [int(x) for x in offered])
        except Exception:
            HAVE[key] = None
    return check_extra38.verdict(root, seeds, HAVE[key])


''')
sub(s, "check_extra38.verdict(root, d.n, [[f], [good[1]], [good[2]]])", "accepted(root, [f] + good[1:])", 3)
sub(s, "check_extra38.verdict(root, d.n, where([f] + good[1:]))[:2],\n             check_records38.verdict(f, f / 'later')), (0, True, [True] * 3, (2, []), (0, [])))",
    "accepted(root, [f] + good[1:], 'finished.json')[:2],\n             check_records38.verdict(f, f / 'later')[:4]), (0, True, [True] * 3, (2, []), (0, [], 'accepted', [])))")
sub(s, "check_extra38.verdict(root, d.n, where([g] + good[1:]))[:2], check_records38.verdict(g, g / 'later')),\n            ([], sorted(a + '_3' for a in arms), 0, True, [True] * 3, (2, []), (0, [])))",
    "accepted(root, [g] + good[1:], 'finished.json')[:2], check_records38.verdict(g, g / 'later')[:4]),\n            ([], sorted(a + '_3' for a in arms), 0, True, [True] * 3, (2, []), (0, [], 'accepted', [])))")
sub(s, '''                [['stops early', 'refused', True], ['out of order', 'refused', True]])
''', '''                [[k, 'refused', True] for k in ('stops early', 'out of order', 'F of another seed', 'C instead of F', 'other draws')
                 + (('F instead of C',) if name == 'cert_stream' else ())])
''')
sub(s, "code, absent), ([True] * 6, 'ValueError', 1, [Z + ': C_failed_ValueError']))", "code, absent), ([True] * 6, 'ValueError', 1, [Z + ': C_failed_ValueError']))\nd.check('1 the C stream breaks: its records are accepted for F, C is named as not there', check_records38.verdict(f)[:3], (3, [], 'not there'))")
sub(s, "    (folder / N['exit']).write_bytes(sink.wire(dict(exit_ok, **pins)))\n    return check_extra38.verdict(folder, d.n, where(good))\n",
    "    for key in ('primary', 'supplement', 'certificate'):\n        (folder / N[key]).write_bytes((out / 'ok' / N[key]).read_bytes())\n    (folder / N['exit']).write_bytes(sink.wire(dict(exit_ok, **pins)))\n    return accepted(folder, good)\n")
sub(s, '"""The three members as given, with an exit record that names their bytes."""', '"""The members as given, the tables as they were, and an exit record that names these bytes."""')
sub(s, "        ('native totals of one seed gone', 'statistics',", '''        ('C against F of two seeds exchanged', 'statistics', lambda x: (lambda q: q.update({s6: q[s7], s7: q[s6]}))(x['beside_the_tables']['certificate_pairs'])),
        ('C against F, joint difference zero', 'statistics', lambda x: x['beside_the_tables']['certificate_pairs']['joint']['W2'].update(C_minus_F=[0., 0., 0.])),
        ('C against F of one seed gone', 'statistics', lambda x: x['beside_the_tables']['certificate_pairs'].pop(s7)),
        ('one ratio of item 12a left', 'statistics', lambda x: [x['beside_the_tables']['item_12a'].pop(q) for q in sorted(x['beside_the_tables']['item_12a'])[1:]]),
        ('mean of ratios changed', 'statistics', lambda x: x['beside_the_tables']['item_12a']['swap|sign'].update(mean_of_ratios=.5)),
        ('threshold changed', 'statistics', lambda x: x['beside_the_tables'].update(threshold=99)),
        ('seeds with C empty', 'statistics', lambda x: x['beside_the_tables'].update(certificate_received=[])),
        ('one passing seed only', 'statistics', lambda x: x['beside_the_tables'].update(passers=[a])),
        ('digest of the window list changed', 'projection', lambda x: x.update(final_list_sha256='f' * 64)),
        ('records hold numbers as a text', 'projection', lambda x: x['records'][s7].update(F_projection=' '.join(map(str, ROWS)))),
        ('records hold five lists of five', 'endpoint', lambda x: x['records'][s7].update(F_endpoint=[ROWS[i:i + 5] for i in range(0, 25, 5)])),
        ('native totals of one seed gone', 'statistics',''')
sub(s, "d.check('3 an exit record that asks for a second read: refused', accept('second read', body)[:2], (1, ['exit record: a second read']))",
    "code, absent, held = accept('second read', body)\nd.check('3 an exit record that asks for a second read: refused', (code, 'exit record: a second read' in absent), (1, True))")
sub(s, "d.check('3 the sealed records of two seeds exchanged: refused', check_extra38.verdict(out / 'ok', d.n, where([good[1], good[0], good[2]]))[0], 1)\nd.check('3 no sealed records given: refused', check_extra38.verdict(out / 'ok', d.n, [[], [], []])[0], 1)\n",
    '''state = lambda f: J(f / 'receipts.json')['handed']
d.check('3 the sealed records of two seeds exchanged: refused', check_extra38.verdict(out / 'ok', [(state(good[0]), [good[1]]), (state(good[1]), [good[0]]), (state(good[2]), [good[2]])])[0], 1)
d.check('3 no sealed records given: refused', check_extra38.verdict(out / 'ok', [(state(f), []) for f in good])[0], 1)
for key in ('primary', 'supplement', 'certificate'):
    folder = out / ('3 changed ' + key)
    folder.mkdir()
    for k in N.values():
        b = (out / 'ok' / k).read_bytes()
        (folder / k).write_bytes(b.replace(b'1', b'2', 1) if k == N[key] else b)
    code, absent, held = accepted(folder, good)
    d.check('3 one digit changed in %s: refused, named' % N[key], (code, any(N[key] in x or 'exit' in x for x in absent)), (1, True))
''')
sub(s, "# 4. gates: one seed passes, none passes", '''# 3c. small cells, few neighbours, no C: good files that no earlier made-up seed ever showed. They must be accepted.
for name, first, seeds_there in (('top1', 's06_top1', good[1:]), ('flat', 's06_flat', good[1:]), ('six', 's06_six', good[1:]), ('menus', 's06_menus', good[1:]),
                                 ('top1, one seed passes', 's06_top1', [runs / 's07_refused', runs / 's08_refused']), ('no C', 's06_no_C', good[1:])):
    folders = [runs / first] + seeds_there
    v = check_records38.verdict(folders[0])
    d.check('3c %s: the records of the seed are accepted' % name, v[:4], (3, [], 'not there', ['no journal: not offered']) if name == 'no C' else (0, [], 'accepted', []))
    q, t, _ = joint(folders)
    rc, root, e = write('3c ' + name.replace(',', ''), q, t)
    code, absent, held = accepted(root, folders)
    d.check('3c %s: the joint members are accepted' % name, (rc, code, absent), (0, 1, ['item 12b, arm C, 20261006: C_not_run']) if name == 'no C' else (0, 2, []))
    x = J(root / N['projection'])
    print('       held back in the records: %d, of them projection %d; joint, projection: %d' % (len(v[4]), sum(k.startswith('F_projection') for k in v[4]),
          sum(k.startswith('projection') for k in held)), x['site']['reading_text'], x['site']['reason'])

# 3d. finish() whose own writes fail: what is right in memory is not taken for what is sealed
for name, arm in (('paths_compute', 'F_projection'), ('bias_compute', 'F_profile'), ('ends_compute', 'F_endpoint'), ('cert_call', 'C_profile')):
    f = runs / ('s06_%s_unwritten' % name)
    x = J(f / 'finished.json')
    want = [arm] + ['C_profile'] * (name == 'bias_compute')
    d.check('3d %s: the first finish() computes but cannot write: still open and held; the second closes it' % name, (x['refused'], x['left'], x['held']),
            ([['writes of finish() fail', want, True]], [], False))
    q, t, _ = joint([f] + good[1:], state='finished.json')
    rc, root, e = write('3d ' + name, q, t)
    d.check('3d %s: then every member has the content of the good run and is accepted' % name, (rc, four(root) == main, [bare(J(root / N[k])) == bare(body[k]) for k in
            ('projection', 'profile', 'endpoint')], accepted(root, [f] + good[1:], 'finished.json')[:2], check_records38.verdict(f, f / 'later')[:4]),
            (0, True, [True] * 3, (2, []), (0, [], 'accepted', [])))
bare = lambda z: {k: v for k, v in z.items() if k != 'records'}

# 4. gates: one seed passes, none passes''')
T[s] = T[s].replace("bare = lambda z: {k: v for k, v in z.items() if k != 'records'}\n\n# 4. gates", "\n# 4. gates")
sub(s, "bare = copy.copy(r)\ndel bare.projection, bare.profile, bare.endpoint\nrc, root, e = write('2 beside() not called', bare, p)", "less = copy.copy(r)\ndel less.projection, less.profile, less.endpoint\nrc, root, e = write('2 beside() not called', less, p)")
sub(s, "'2 one changed byte in %s: refused and named, tables kept' % arm, (z[d.SEEDS[0]].unrecorded, four(root) == main,\n            any(a.startswith(which) for a in accepted(root, good)[1])",
    "'2 one changed byte in %s: refused and named, tables kept' % arm, (z[d.SEEDS[0]].unrecorded, four(root) == main,\n            any(q.startswith(which) for q in accepted(root, good)[1])")

# ---------------------------------------------------------------- driver
s = 'drive38.py'
sub(s, "REG = Path(__file__).resolve().parents[4] / 'cl1329_keyan11/da29/r2/collect_01'                  # holds fit29\n", '''T5 = Path(__file__).resolve().parents[4]
REG = os.pathsep.join(str(T5 / x) for x in ('cl1329_keyan11/da29/r2/collect_01', 'cl1329_keyan11/da29/r2', 'cl1321_keyan10/candidate/t1',
      'cl1320_keyan10/supplement', 'cl1323_keyan10', 'cl1324_keyan10', 'cl1324_keyan10/dense'))          # fit29, then the parent's own modules
''')
sub(s, "PYTHONPATH=str(REG)", "PYTHONPATH=REG")
sub(s, "records/r8", "records/r8", 2)
sub(s, "D = lambda *names:", '''for f in ('top1', 'flat', 'six', 'menus', 'no_C'):
    runs['s06_' + f] = (six, 'good', 'raw', f)
for f in ('paths_compute', 'bias_compute', 'ends_compute', 'cert_call'):
    runs['s06_%s_unwritten' % f] = (six, 'good', 'raw', f, 'finish_fails')
D = lambda *names:''')
a, b = T[s].index("A = ('s06', 's07', 's08')"), T[s].index("         'endpointA'")
T[s] = T[s][:a] + '''state = lambda name, done='receipts.json', *more: [str(data / name / done), ','.join([str(data / name), *more])]
A = state('s06') + state('s07') + state('s08')
late, rest = str(data / 's06_paths_stream/later'), state('s07') + state('s08')
third = {'extraA': ['check_extra38.py', *D('jointA/aggregate'), *A],
         'extraB': ['check_extra38.py', *D('jointB/aggregate'), *state('s06'), *state('s07_refused'), *state('s08')],
         'extra_wrong': ['check_extra38.py', *D('jointB/aggregate'), *A],
         'extra_late': ['check_extra38.py', *D('refuse/1 finished paths_stream'), *state('s06_paths_stream'), *rest],
         'extra_late2': ['check_extra38.py', *D('refuse/1 finished paths_stream'), *state('s06_paths_stream', 'finished.json', late), *rest],
         **{'finish_' + k: ['run_finish38.py', k, *D('finish_' + k, '.')] for k in ('streams', 'nowrite', 'refused', 'refused_nowrite', 'Cbroken', 'nocert', 'late', 'oncefail')},
''' + T[s][b:]
sub(s, "'records_refused': ['check_records38.py', *D('s07_refused')], 'records_column': ['check_records38.py', *D('s06_FDE_column')],",
    "'records_refused': ['check_records38.py', *D('s07_refused')], 'records_column': ['check_records38.py', *D('s06_FDE_column')],\n          'records_no_C': ['check_records38.py', *D('s06_no_C')],")
sub(s, "want = {'records_column': 1,", "want = {'records_column': 1, 'records_no_C': 3,")
for name, t in T.items():
    (F / name).write_text(t, 'utf-8', newline='\n')
print(sorted(T))
