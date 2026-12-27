"""Version 40, tests. Runs make40.py and make40b.py first."""
import make40b as M
from make40 import new, sub, save, text

text['made40.py'] = '''"""made38.py (unchanged) with one more kind of windows. change(modes) as there, and
  still   every deletion of every window leaves the paths, IDs and probabilities of S0: no deletion changes anything, so all values
          behind a pooled correlation are equal and it is not defined, although nothing is held back for size"""
import made38
from made38 import *


def change(modes):
    base = made35.window

    def window(seed, i, large, good, kind='raw'):
        m, raw, y, cv, o = base(seed, i, large, good, kind)
        for k in ('traj', 'kept_ids', 'probs'):
            raw[k][1:32] = raw[k][0]
        raw['top1'] = raw['probs'].argmax(1).astype(np.int16)
        raw['kept_traj'] = raw['traj'][np.arange(len(raw['traj']))[:, None], raw['kept_ids']]
        return m, raw, y, cv, o
    if 'still' in modes:
        made35.window = window
    return made38.change(modes)
'''

# ------------------------------------------------------------------ run_seed40
s = new('run_seed39.py')
sub(s, 'import made38 as d', 'import made40 as d')
sub(s, "  menus, top1, flat, six        not faults: kinds of windows of made38.py\n", "  menus, top1, flat, six, still   not faults: kinds of windows of made38.py and made40.py\n"
    "  acted_call    the record of the acts raises before its first byte\n  no_share      the reader finds the executed share absent, as its own guard would say\n")
sub(s, "('menus', 'top1', 'flat', 'six')]", "('menus', 'top1', 'flat', 'six', 'still')]")
sub(s, "         (staged, 'statistics_record'),", "         (staged, 'statistics_record'), (staged, 'acted_record'), (staged.main.executed29, 'seed'),")
sub(s, '''if 'bias_stream' in faults:
''', '''if 'acted_call' in faults:
    staged.acted_record = stop
if 'no_share' in faults:
    staged.main.executed29.seed = lambda *a, **k: dict(absent='independent W1')
if 'bias_stream' in faults:
''')
sub(s, '''                     acted={k: [bool(x) for x in fit.acted[k + '|F0']] for k in ('S', 'N6')})
''', '''                     acted={k: [bool(x) for x in v] for k, v in fit.acted.items()})
''')
sub(s, '''    refused = []
    if again: ''', '''    def other_ID(C=False):
        """The same ledger with one retained raw ID of one deletion exchanged for one that is no better: every loss stays."""
        done = False
        for i, (m, raw) in enumerate(C2() if C else F2()):
            if not done and len(raw['traj']) > 1:
                k, j = np.array(raw['kept_ids']), 1000 * np.linalg.norm(raw['traj'][1].astype(float) - d.window(seed, i, large, good == 'good', kind)[2], axis=-1).mean(-1)
                p = int(np.argmax(j[k[1]]))
                k[1, p] = next(x for x in range(64) if x not in k[1] and j[x] > j[k[1]].min())
                done, raw = True, dict(raw, kept_ids=k, kept_traj=raw['traj'][np.arange(len(k))[:, None], k])
            yield m, raw
    def other_past():
        """The same ledger and the same current speed, another past track in one window: item 12b would start from it."""
        for i, (m, raw) in enumerate(F2()):
            if i == 11:
                h = {q: np.array(v) for q, v in m.history.items()}
                h['s0_obj_trajs'][0, :19, 0] -= 3.
                m = d.NS(**dict(vars(m), history=h))
            yield m, raw
    refused = []
    if again: ''')
sub(s, "('one deletion moved', moved), ('C with the S0 of F', same_S0)):", "('one deletion moved', moved), ('C with the S0 of F', same_S0),\n                          ('one retained ID exchanged', other_ID), ('another past track', other_past)):")
sub(s, '''            try:
                staged.finish(z, d.Folder(folder / 'later_F_as_C'), d.draws, None, F2())
                refused.append(['F instead of C', 'taken'])
            except ValueError:
                refused.append(['F instead of C', 'refused', before[:2] == (dict(z.receipts), staged.unfinished(z)) and before[2] is z.held.rows])
''', '''            for name, bad in (('F instead of C', F2), ('one retained ID exchanged in C', lambda: other_ID(True))):
                try:
                    staged.finish(z, d.Folder(folder / ('later_' + name.replace(' ', '_'))), d.draws, None, bad())
                    refused.append([name, 'taken'])
                except ValueError:
                    refused.append([name, 'refused', before[:2] == (dict(z.receipts), staged.unfinished(z)) and before[2] is z.held.rows])
''')

# ------------------------------------------------------------------ run_records40
s = new('run_records39.py')
sub(s, '"""Replies 03 and supplement 04 on one sealed made-up seed: records without an FDE per window or per action are\naccepted, the same with one put back are refused.',
    '"""Reply 03, supplements 04 and 06 on one sealed made-up seed: records without an FDE per window or per action are accepted, the\nsame with one put back are refused; so are flags that are not the decisions of the scoring. When a journal is changed the\nother records name the changed bytes, as they would if the seed had written them so, and the reason must be the one meant.')
sub(s, 'import made35 as d\n', 'import made40 as d\n')
sub(s, '''def variant(name, arm, change):
    f = out / name.replace(':', '')
    shutil.copytree(folder, f)
    (f / arm).write_bytes(change((folder / arm).read_bytes()))
''', '''def follow(f):
    """source and formal of every other record name the journals as they are now."""
    pin = d.H((f / 'F').read_bytes())
    if (f / 'C').exists():
        (f / 'C').write_bytes(rows(lambda r: None, lambda h: h.update(formal=pin))((f / 'C').read_bytes()))
    for p in f.iterdir():
        if p.name in K.ALL:
            p.write_bytes(head(lambda x: x.update(source=pin if p.name[0] == 'F' else d.H((f / 'C').read_bytes()), **(dict(formal=pin) if 'formal' in x else {})))(p.read_bytes()))


def variant(name, arm, change, reason='', base=None):
    """reason: words that the refusal must hold."""
    f = out / name.replace(':', '').replace('|', ' ')
    shutil.copytree(base or folder, f, ignore=shutil.ignore_patterns('later*'))
    for a in (arm,) if isinstance(arm, str) else arm:
        (f / a).write_bytes(change((f / a).read_bytes()))
    if arm in ('F', 'C'):
        follow(f)
    arm = arm if isinstance(arm, str) else arm[0]
''')
sub(s, '''    d.check('refused: ' + name, (code, bool(bad), state if arm[0] == 'C' else 'any'), (1, arm[0] == 'F', 'refused' if arm[0] == 'C' else 'any'))
''', '''    d.check('refused: ' + name, (code, bool(bad), state if arm[0] == 'C' else 'any', any(reason in x for x in (bad if arm[0] == 'F' else of_C))),
            (1, arm[0] == 'F', 'refused' if arm[0] == 'C' else 'any', True))
''')
# rows() must exist before the first variant of a journal: move the loop behind it
loop = '''for arm in ('F', 'C') if passed else ('F',):
    variant(arm + ' journal with an FDE column, header tells', arm, lambda b: column(b, True))
    variant(arm + ' journal with an FDE column, header silent', arm, lambda b: column(b, False))
    variant(arm + ' journal with a number more in a window row', arm, field)
'''
sub(s, loop, '')
sub(s, "same, ROWS = lambda r: None, [1.] * d.n\n", "same, ROWS = lambda r: None, [1.] * d.n\nFDE = lambda r: '%.31f' % (1234.5 + r['ix'])\n")
sub(s, '''True)
for name, change in (('CV loss is a list with the FDE', lambda r: r.update(cv_mm=[r['cv_mm'], 5.5])),''', '''True)
for arm in ('F', 'C') if passed else ('F',):
    variant(arm + ' journal with an FDE column, header tells', arm, lambda b: column(b, True), 'columns')
    f = out / (arm + ' journal with an FDE column, header silent')
    shutil.copytree(folder, f)
    (f / arm).write_bytes(column((folder / arm).read_bytes(), False))
    v = K.verdict(f)
    d.check('refused: %s journal with an FDE column, header silent' % arm, (v[0], arm == 'C' or bool(v[1]), arm == 'F' or v[2]), (1, True, arm == 'F' or 'refused'))
    variant(arm + ' journal with a number more in a window row', arm, field, 'layout')
for name, change in (('CV loss is a list with the FDE', lambda r: r.update(cv_mm=[r['cv_mm'], 5.5])),''')
sub(s, '''                     ('one superset index for all', lambda r: r.update(ix=0))):
    variant('F rows: ' + name, 'F', rows(change))
''', '''                     ('one superset index for all', lambda r: r.update(ix=0)), ('slots is one text of 32 digits', lambda r: r.update(slots=FDE(r)[:32])),
                     ('outside list is one text', lambda r: r.update(outs=FDE(r)[:len(r['outs'])] if r['outs'] else ''))):
    variant('F rows: ' + name, 'F', rows(change), 'a window twice' if ' for all' in name else 'layout' if name[:5] == 'fixed' else 'entries of the row')
''')
sub(s, "    variant('F header: another ' + name, 'F', rows(same, lambda h: h.update({name: change})))\n", "    variant('F header: another ' + name, 'F', rows(same, lambda h: h.update({name: change})), 'columns')\n")
sub(s, '''('no fixed columns', lambda r: r.update(fixed=[None] * 5))):
        variant('C rows: ' + name, 'C', rows(change))
''', '''('no fixed columns', lambda r: r.update(fixed=[None] * 5))):
        variant('C rows: ' + name, 'C', rows(change), 'entries of the row')
    for name, change in (('CV loss is another number', lambda r: r.update(cv_mm=1234.5 + r['ix'])), ('another numbering', lambda r: r.update(ix=1000 - r['ix'])),
                         ('names of the neighbours are numbers as text', lambda r: r.update(slots=[r['slots'][0]] + ['%.6f' % (1234.5 + r['ix'] + j) for j in range(1, 32)]))):
        variant('C rows: ' + name, 'C', rows(change), 'windows with their agents')
''')
sub(s, "for arm in ['F_product', 'F_statistics', 'F_projection', 'F_profile', 'F_endpoint'] + ['C_product', 'C_profile'] * passed:\n    variant('one array",
    "for arm in ['F_product', 'F_statistics', 'F_acted', 'F_projection', 'F_profile', 'F_endpoint'] + ['C_product', 'C_profile'] * passed:\n    variant('one array")
sub(s, "for arm in ['F_product', 'F_statistics'] + ['C_product'] * passed:\n", "for arm in ['F_product', 'F_statistics', 'F_acted'] + ['C_product'] * passed:\n")
sub(s, "variant('window list of F_endpoint gone', 'F_endpoint', document(lambda x: x.pop('order_sha256')))\n", '''variant('window list of F_endpoint gone', 'F_endpoint', document(lambda x: x.pop('order_sha256')))
variant('gate of F_acted turned round', 'F_acted', head(lambda x: x['gate'].update({'pass': not passed})), 'another gate')
''')
sub(s, "    cross = folder.parent /", '''    other_list = K.P3.C.ids_digest([d.ids[1], d.ids[0], *d.ids[2:]])
    variant('two windows exchanged in the window list of F_projection', 'F_projection', document(lambda x: x.update(order_sha256=other_list)), 'window list')
    variant('window list of F_projection gone', 'F_projection', document(lambda x: x.pop('order_sha256')))
    cross = folder.parent /''')
sub(s, "    # C is not there: F has its own verdict,", '''    # Supplement 06: the acts. c(h, v): the counts of the head follow the changed flags, as they would if the seed had written them so.
    flags = K.record((folder / 'F_acted').read_bytes())[1]
    names = [k for k in flags if k != 'replaceable']
    def recount(h, v):
        can = v['replaceable'] == 1
        return dict(h, counts={k: dict(acted=int((v[k] == 1).sum()), abstained=int((can & (v[k] == 0)).sum()), not_replaceable=int((~can).sum())) for k in names})
    def flag(change, follow=False):
        def inner(b):
            h, v = K.record(b)
            v = {k: x.copy() for k, x in v.items()}
            v.update(change(v) or {})
            h = recount(h, v) if follow else h
            return wire(dict(h, arrays=[[k, list(x.shape)] for k, x in v.items()])) + b''.join(x.astype('<f8').tobytes() for x in v.values())
        return inner
    d.check('the flags taken apart and put together again are the same bytes', flag(lambda v: None, True)((folder / 'F_acted').read_bytes()) == (folder / 'F_acted').read_bytes(), True)
    def turn(k, was):
        def change(v):
            v[k][next(i for i in range(d.n) if v['replaceable'][i] == 1 and v[k][i] == was)] = 1 - was
        return change
    acting = [k for k in names if flags[k].any()]
    d.check('arms that act somewhere, and both kinds of not acting occur', (len(acting) >= 8, bool(((flags['replaceable'] == 1) & (flags['S|F0'] == 0)).any()),
            bool((flags['replaceable'] == 0).any())), (True, True, True))
    print('       counts:', json.loads((folder / 'F_acted').read_bytes().partition(b'\\n')[0])['counts'])
    for k in names:
        for was in (0, 1):
            if any(flags['replaceable'][i] == 1 and flags[k][i] == was for i in range(d.n)):
                variant('flag of one window of %s turned from %d to %d' % (k, was, 1 - was), 'F_acted', flag(turn(k, was)), 'its counts are not those of its flags')
        if k in acting:
            variant('one act of %s told as an abstention, the counts too' % k, 'F_acted', flag(turn(k, 1), True), 'C-train' if k == 'C|F0' else k + ' has a gain of its own')
    for k, reason in (('S|F0', 'not the same decisions'), ('N6|F0', 'C-train acts wherever it can'), ('M1', 'C-train acts wherever it can')):
        variant('one abstention of %s told as an act, the counts too' % k, 'F_acted', flag(turn(k, 0), True), reason)
        variant('flags of %s moved by one window' % k, 'F_acted', flag(lambda v: {k: np.roll(v[k], 1)}))
    variant('a flag in a window without an input to replace', 'F_acted', flag(lambda v: v['CG|F0'].__setitem__(int(np.flatnonzero(v['replaceable'] == 0)[0]), 1.), True), 'without an input to replace')
    variant('one window said to have no input to replace', 'F_acted', flag(lambda v: v['replaceable'].__setitem__(int(np.flatnonzero(v['S|F0'] == 0)[0]), 0.), True), 'windows with an input to replace')
    variant('a flag of one half', 'F_acted', flag(lambda v: v['N1|F0'].__setitem__(0, .5)), 'neither 0 nor 1')
    variant('abstained and not replaceable as one number', 'F_acted', head(lambda x: [c.update(abstained=c['abstained'] + c['not_replaceable'], not_replaceable=0) for c in x['counts'].values()]),
            'its counts are not those of its flags')
    variant('abstained and not replaceable as one entry', 'F_acted', head(lambda x: x.update(counts={k: dict(acted=c['acted'], not_acted=c['abstained'] + c['not_replaceable']) for k, c in x['counts'].items()})))
    variant('flags of one arm gone', 'F_acted', flag(lambda v: v.pop('N6-1se') is None and None), 'arrays')
    variant('replaceable gone', 'F_acted', flag(lambda v: v.pop('replaceable') is None and None), 'arrays')
    variant('F_acted: flags of another seed', 'F_acted', values(lambda v: theirs('F_acted')))
    variant('F_acted: flags and counts of another seed', 'F_acted', flag(lambda v: theirs('F_acted'), True))
    variant('window list of F_acted: two exchanged', 'F_acted', head(lambda x: x.update(order_sha256=other_list)), 'window list')
    f = out / 'no F_acted'
    shutil.copytree(folder, f, ignore=shutil.ignore_patterns('F_acted'))
    d.check('F_acted alone is gone: it alone is named, C stays accepted', K.verdict(f)[:3], (1, ['F_acted: absent'], 'accepted'))
    # What the small-cell rules hold back must follow from the journal, and nothing may be lost under their name.
    def held_L(x):
        c = x['point']['primary']
        c.update(L=None, loss_hits=None, losses=None)
        x['suppressed'].update({'point/primary/L': 3, 'intervals/L': 3})
        x['intervals']['L'] = dict(valid=None, na=None, interval=None, suppressed_small_cell=True)
        for r in x['replicates']:
            r[0] = None
    variant('the main value L held back as small, with %d windows behind it' % d.n, 'F_projection', document(held_L), 'not what the small-cell rule holds back')
    variant('the same, and the number of windows told as 3', 'F_projection', document(lambda x: (held_L(x), x['support'].update(primary_L=3))), 'windows behind the losses')
    variant('K moved by 0.1, its counts as they were', 'F_projection', document(lambda x: x['point']['primary'].update(K=x['point']['primary']['K'] + .1)), 'K of primary')
    variant('digest of the order of the draws changed', 'F_projection', document(lambda x: x.update(bootstrap_order_sha256='f' * 64)), 'order of the draws')
    variant('replicates and intervals of the refused gate: L moved by five spreads', 'F_projection', document(lambda x: (lambda r: (
        x.update(replicates=r.tolist()), x['intervals'].update(json.loads(json.dumps(K.P3.PS.load_core().intervals(r))))))(
            np.array(x['replicates'], dtype=float) + np.array([5, 0, 0, 0, 0]) * np.array(x['replicates'], dtype=float).std(0))), 'L and its replicates do not belong together')
    variant('all four pooled correlations lost, windows with one of their own there', 'F_projection', document(lambda x: [x['companion'][m][g].update(pooled=None)
            for m in ('top1', 'min6') for g in ('delete', 'legal_delete')]), 'pooled')
    # C is not there: F has its own verdict,''')
sub(s, '''    f3 = out / 'no F_product'
''', '''    for name, change, reason in (('CV loss is a list with the FDE', lambda r: r.update(cv_mm=[5.5]), 'entries of the row'), ('one window name for all', lambda r: r.update(sid='same'), 'a window twice')):
        f = out / ('C ended, nothing beside it, ' + name)
        shutil.copytree(folder, f, ignore=shutil.ignore_patterns('C_*'))
        (f / 'C').write_bytes(rows(change)((folder / 'C').read_bytes()))
        v = K.verdict(f)
        d.check('C complete and wrong, nothing beside it, %s: F accepted, C refused with its reason' % name, (v[0], v[1], v[2], any(reason in x for x in v[3])), (1, [], 'refused', True))
    f = out / 'half C'
    for name, gone, cut, want in (('F_product and F_statistics gone', ('F_product', 'F_statistics'), (), (['F_product: absent', 'F_statistics: absent'], 'accepted')),
                                  ('head of F_product cut', (), ('F_product',), (['F_product: not readable, JSONDecodeError'], 'accepted')),
                                  ('no record that states the gate', ('F_product', 'F_statistics', 'F_acted'), (), (None, 'not judged'))):
        g = out / name
        shutil.copytree(folder, g, ignore=shutil.ignore_patterns(*gone) if gone else None)
        for a in cut:
            (g / a).write_bytes((folder / a).read_bytes()[:200])
        v = K.verdict(g)
        d.check('%s: what is said about the seed is so' % name, (v[0], v[1] if want[0] else v[1][0][:14], 'gate not known' if not want[0] else 'gate passed', v[2] if name[:2] != 'F_' else 'any'),
                (1, want[0] or 'gate not known', v[5].split(', ')[-1], want[1] if name[:2] != 'F_' else 'any'))
        print('       ', v[5], '| named:', v[1], v[2], v[3])
    f3 = out / 'no F_product'
''')
old = text[s][text[s].index("    f4 = out / 'constant pooled correlation'"):text[s].index("    for arm, change in (('F_statistics', head(lambda x: x.update(table=None))),")]
sub(s, old, '''    if folder.name == 's06':                             # good and rare, then the small cells shown although the rule holds them back
        v = K.verdict(folder.parent / 's06_still')
        d.check('every deletion leaves S0 as it is, so no pooled correlation: accepted, named as held back', (v[0], v[1], 'F_projection: companion/top1/delete/pooled' in v[4]), (0, [], True))
        def shown(x):
            c = x['point']['primary']
            k = K.counted(K.journal((folder.parent / 's06_flat/F').read_bytes(), [], 'F')[1])
            c.update(losses=k[0], loss_hits=k[0], L=1.)
            x['suppressed'].pop('point/primary/L')
        variant('counts of three windows shown, their marker gone', 'F_projection', document(shown), 'not what the small-cell rule holds back', folder.parent / 's06_flat')
        variant('a value beside its marker', 'F_projection', document(lambda x: x['point']['primary'].update(losses=17)), 'has a value beside its marker', folder.parent / 's06_flat')
''')
sub(s, "    for arm in ['F_product', 'F_statistics', *DOCS] + ['C', 'C_product'] * passed:\n", "    for arm in ['F_product', 'F_statistics', 'F_acted', *DOCS] + ['C', 'C_product'] * passed:\n")
sub(s, "lambda b: (other / arm).read_bytes())\n", "lambda b: (other / arm).read_bytes()) if arm != 'C' else None\n")

# ------------------------------------------------------------------ run_joint40
s = new('run_joint39.py')
sub(s, "always = {'F', 'F_product', 'F_statistics', 'F_projection',", "always = {'F', 'F_product', 'F_statistics', 'F_acted', 'F_projection',")
sub(s, "d.check('the joint step opens the derived records only', sorted(set(opened)),\n        sorted((always | {'C_product', 'C_profile'}) - {'F'}))",
    "d.check('the joint step opens the derived records only, and never the flags', sorted(set(opened)),\n        sorted((always | {'C_product', 'C_profile'}) - {'F', 'F_acted'}))")
sub(s, '''sizes = sorted(''', '''longest = max(q for k in ('statistics', 'projection', 'profile', 'endpoint') for q in lists(j_ := J(origin.root / N[k])))
d.check('joint files: no list longer than five, so no value or flag per window and no replicate means', (longest <= 5, d.n > 5), (True, True))
d.check('joint files: the flags of no arm of no seed, as a list, as a text or as a word per window',
        [k for k in N for f in folders for a, v in check_records40.record((f / 'F_acted').read_bytes())[1].items() for t in (v.tolist(), [bool(x) for x in v], [int(x) for x in v])
         for s_ in (json.dumps(t), json.dumps(t, separators=(',', ':')), ''.join(str(int(x)) for x in v)) if s_.encode() in (origin.root / N[k]).read_bytes()], [])
sizes = sorted(''')
sub(s, "lists(j_ := J(origin.root / N[k]))", "lists(J(origin.root / N[k]))")
if __name__ == '__main__':
    save()
