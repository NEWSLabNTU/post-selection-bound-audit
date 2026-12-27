"""Version 40, the other tests. Runs make40, make40b and make40t first."""
import make40t as M
from make40 import new, sub, save, text

s = 'run_records40.py'
a = text[s].index("    for name, gone, cut, want in (('F_product and F_statistics gone'")
b = text[s].index("    f3 = out / 'no F_product'\n")
text[s] = text[s][:a] + '''    for name, gone, cut, named, gate, state in (
            ('F_product and F_statistics gone', ('F_product', 'F_statistics'), '', ['F_product: absent', 'F_statistics: absent'], 'gate passed', 'accepted'),
            ('head of F_product cut', (), 'F_product', ['F_product: not readable'], 'gate passed', 'accepted'),
            ('no record that states the gate', ('F_product', 'F_statistics', 'F_acted'), '', ['gate not known', 'F_product: absent', 'F_statistics: absent', 'F_acted: absent'],
             'gate not known', 'not judged')):
        g = out / name
        shutil.copytree(folder, g, ignore=shutil.ignore_patterns(*gone))
        if cut:
            (g / cut).write_bytes((folder / cut).read_bytes()[:200])
        v = K.verdict(g)
        d.check(name + ': what is said about the seed is so', (v[0], [x[:len(y)] for x, y in zip(v[1], named)], len(v[1]), v[5].split(', ')[-1], v[2]),
                (1, named, len(named), gate, state))
''' + text[s][b:]
sub(s, "lambda b: (other / arm).read_bytes()) if arm != 'C' else None\n", "lambda b: (other / arm).read_bytes())\n")

# ------------------------------------------------------------------ run_refuse40
s = new('run_refuse39.py')
sub(s, "import made35 as d\n", "import made40 as d\n")
sub(s, "from fit29 import dual\n", "from fit29 import dual, executed29\n")
sub(s, "ALL = ARMS + ('F_projection', 'F_profile', 'F_endpoint', 'C_profile')", "ALL = ARMS + ('F_acted', 'F_projection', 'F_profile', 'F_endpoint', 'C_profile')")
sub(s, "'C instead of F', 'one deletion moved', 'C with the S0 of F', 'other draws')\n                 + (('F instead of C',) if name == 'cert_stream' else ())])",
    "'C instead of F', 'one deletion moved', 'C with the S0 of F', 'one retained ID exchanged',\n                 'another past track', 'other draws') + (('F instead of C', 'one retained ID exchanged in C') if name == 'cert_stream' else ())])")
sub(s, '''# 2. the write of the records
''', '''# 1b. supplement 06, item 5: the record of the acts fails, when it is formed and when it is written
for name, why, late in (('acted_call', 'ValueError', 'F_acted_2'), ('acted_write', 'OSError', 'F_acted_3')):
    f = runs / ('s06_' + name)
    x, y = J(f / 'receipts.json'), J(f / 'finished.json')
    d.check('1b %s: every other record same bytes, every stream read once, F_acted alone named and still in the process' % name,
            ([a for a in ALL if a != 'F_acted' and (f / a).read_bytes() != (good[0] / a).read_bytes()], x['reads'], x['unfinished'], x['held'],
             x['handed']['unrecorded']['F_acted']), ([], reads_ok, ['F_acted'], True, why))
    q, t, _ = joint([f] + good[1:])
    rc, root, e = write('1b ' + name, q, t)
    d.check('1b %s: main table and all others same bytes, no second read, the joint acceptance does not need the flags' % name,
            (rc, four(root) == main, [bare(J(root / N[k])) == bare(body[k]) for k in body], e['second_read_requested'], accepted(root, [f] + good[1:])[:2]),
            (0, True, [True] * 3, False, (2, [])))
    d.check('1b %s: the acceptance of the seed refuses and names it' % name, check_records40.verdict(f)[:3], (1, ['F_acted: absent'], 'accepted'))
    d.check('1b %s: written later from memory, same bytes but for its name, and accepted' % name, (y['left'], y['reads'], [p.name for p in (f / 'later').iterdir()],
            (f / 'later' / late).read_bytes().replace(late.encode(), b'F_acted', 1) == (good[0] / 'F_acted').read_bytes(), check_records40.verdict(f, f / 'later')[:4]),
            ([], reads_ok, [late], True, (0, [], 'accepted', [])))

# 2. the write of the records
''')
bare = "bare = lambda z: {k: v for k, v in z.items() if k != 'records'}\n"
sub(s, bare, '')
sub(s, "reads_ok = {'F': d.n,", bare + "reads_ok = {'F': d.n,")
sub(s, '''        (['C_profile', 'F_endpoint', 'F_profile', 'F_projection', 'F_statistics'],
         ['C_profile_2', 'F_endpoint_2', 'F_profile_2', 'F_projection_2', 'F_statistics_2']))''', '''        (['C_profile', 'F_acted', 'F_endpoint', 'F_profile', 'F_projection', 'F_statistics'],
         ['C_profile_2', 'F_acted_2', 'F_endpoint_2', 'F_profile_2', 'F_projection_2', 'F_statistics_2']))''')
sub(s, '''        *[('%s written as 0 instead of absent' % k,''', '''        *[('flags of one arm, %s, %s' % (k, how), k, lambda x, k=k, t=t: x.update(last=t)) for k in ('statistics', 'projection', 'profile', 'endpoint')
          for how, t in (('as numbers', FLAGS), ('as words', [bool(v) for v in FLAGS]), ('as one text', ''.join(str(int(v)) for v in FLAGS)),
                         ('by neutral keys', {'w%d' % i: v for i, v in enumerate(FLAGS)}))],
        ('counts of the acts', 'statistics', lambda x: x['gates'][s7].update(counts=COUNTS)),
        *[('%s written as 0 instead of absent' % k,''')
sub(s, "ROWS = [1.] * d.n\nR = {", "ROWS = [1.] * d.n\nHEAD, FLAGS = check_records40.record((good[1] / 'F_acted').read_bytes())\nCOUNTS, FLAGS = HEAD['counts'], FLAGS['S|F0'].tolist()\nR = {")
sub(s, '''exit_ok, right = dict(exit_ok, second_read_requested=True), exit_ok
''', '''# a file of its own with the flags, or any other one
for name in ('F_acted', 'MTR_F_ACTED_PRIVATE.json'):
    accept('file of the flags, ' + name, body)
    folder = out / ('3 file of the flags, ' + name)
    (folder / name).write_bytes((good[1] / 'F_acted').read_bytes())
    code, absent, held = accepted(folder, good)
    d.check('3 the flags as a file of its own among the joint members, %s: refused, named' % name, (code, absent), (1, [name + ': does not belong in this folder']))
exit_ok, right = dict(exit_ok, second_read_requested=True), exit_ok
''')
a = text[s].index("# registration page, B3: passing seeds whose ordered window lists differ give no pooled band\n")
b = text[s].index("docs = {a: ends(good[0]), b: ends(runs / 's07_refused'), c: ends(good[2])}\n")
text[s] = text[s][:a] + '''# supplement 06, 2: passing seeds whose ordered window lists differ give no pooled point and no pooled band
swapped = projection39.C.ids_digest([d.ids[1], d.ids[0], *d.ids[2:]])
together = lambda docs, ids=d.ids, passers=(a, b, c): endpoint40.together(docs, ids, passers)
same = together(docs)
d.check('4c one window list: five pooled points and five bands', (same['status'], [same['pooled'][k]['ci95'] is not None for k in endpoint40.NATIVE + endpoint40.PAIRS], same['reason']),
        ('complete', [True] * 5, None))
WHY = ('failed', None, {'stage': 'joint', 'category': 'window_lists_differ'},
       'the passing seeds and the joint step do not have one ordered window list: no pooled point and no pooled band')
fewer = {**docs[b], 'windows': d.n - 1, 'cells': {k: dict(v, support=d.n - 1) for k, v in docs[b]['cells'].items()}}
for name, x in (('two windows exchanged in one passing seed, the same number of windows', together({**docs, b: {**docs[b], 'order_sha256': swapped}})),
                ('the three seeds agree on a list that is not that of the joint step', together({s: {**x, 'order_sha256': swapped} for s, x in docs.items()})),
                ('the joint step has two windows exchanged', together(docs, [d.ids[1], d.ids[0], *d.ids[2:]])),
                ('no seed states its list', together({s: {**x, 'order_sha256': None} for s, x in docs.items()})),
                ('one window fewer in one passing seed', together({**docs, b: fewer}))):
    d.check('4c %s: no pooled point, no pooled band, status and reason, the values of each seed stay' % name, (x['status'], x['pooled'], x['failure'], x['reason']), WHY)
    d.check('4c %s: no value of the pooled part is left anywhere' % name, [json.dumps(v['point']) for v in same['pooled'].values() if json.dumps(v['point']) in json.dumps(x)]
            + [k for v in x['seeds'].values() for k in v if k == 'replicates'], [])
refused_docs = {**docs, b: {**ends(runs / 's07_refused'), 'order_sha256': swapped}}
x = together(refused_docs, passers=(a, c))
d.check('4c the list of a seed that did not pass is not asked: two seeds pooled', (x['status'], x['pooled'] is not None), ('complete', True))
''' + text[s][b:]
sub(s, "whole, less, none = (endpoint40.together({**docs, **x}, [a, c])", "whole, less, none = (endpoint40.together({**docs, **x}, d.ids, [a, c])")
# the program itself writes what no member may hold: the repeated step does the same, so the member is asked on its own
sub(s, '''# 3c. small cells, few neighbours, no C:''', '''# 3e. the program itself is at fault, while the members are written and again while the acceptance repeats the step
def leaves_means(*args):
    x = right(*args)
    for s, v in x['seeds'].items():
        v['replicates'] = docs_all[int(s)]['replicates']
    return x


def leaves_pooled_means(*args):
    x = right(*args)
    for i, k in enumerate(endpoint40.NATIVE + endpoint40.PAIRS):
        x['pooled'][k]['means'] = [r[i] for r in docs_all[a]['replicates']]
    return x


docs_all = {s: ends(f) for s, f in zip(d.SEEDS, good)}
stop = lambda *a, **k: (_ for _ in ()).throw(ValueError('made-up fault'))
share = N['supplement']
for name, module, key, fault, want in (
        ('the means of each seed stay in the joint file', endpoint40, 'together', leaves_means, N['endpoint'] + ': a list of 2000 entries'),
        ('pooled means in the joint file', endpoint40, 'together', leaves_pooled_means, N['endpoint'] + ': a list of 2000 entries'),
        ('fixed6 and a motion column written as 0', projection39, 'ABSENT', {**projection39.ABSENT, 'fixed6': 0, 'magnitude_motion': 0}, N['projection'] + ': fixed6 has a value'),
        ('what is absent is not said at all', projection39, 'ABSENT', None, N['projection'] + ': what is not computed is not named as absent'),
        ('executed share, close()', executed29, 'close', stop, share + ': 20261006, 14 blank cells, absent:made-up fault'),
        ('executed share, layout()', executed29, 'layout', stop, share + ': mean, 14 blank cells, absent:made-up fault'),
        ('executed share, derive()', paper29, 'derive', stop, share + ': 20261007, 14 blank cells, absent:made-up fault'),
        ('item 12a not put back', staged, 'stored_ratios', lambda *a: None, N['statistics'] + ': item 12a, native|donor of 20261006')):
    right = getattr(module, key)
    setattr(module, key, fault)
    q, t, _ = joint(good)
    rc, root, e = write('3e ' + name.replace('()', ''), q, t)
    code, absent, held = check_extra40.verdict(root, [(J(f / 'receipts.json')['handed'], [f]) for f in good])
    setattr(module, key, right)
    d.check('3e %s, there and in the repeat alike: refused, named' % name, (code, any(x.startswith(want) for x in absent)), (1, True))
    print('       named:', absent[:4])
q, t, _ = joint(good)
rc, root, e = write('3e C without a receipt', q, t)
bare_state = J(good[0] / 'receipts.json')['handed']
bare_state['receipts'] = {k: v for k, v in bare_state['receipts'].items() if k[0] != 'C'}
code, absent, held = check_extra40.verdict(root, [(bare_state, [good[0]])] + [(J(f / 'receipts.json')['handed'], [f]) for f in good[1:]])
d.check('3e a C journal lies with the records, the state names no receipt and no failure: refused, named', (code, any('names neither its receipt' in x for x in absent)), (1, True))

# 3c. small cells, few neighbours, no C:''')
sub(s, "('top1, one seed passes', 's06_top1',", "('still', 's06_still', good[1:]), ('no share', 's06_no_share', good[1:]),\n                                 ('top1, one seed passes', 's06_top1',")
sub(s, '''    x = J(root / N['projection'])
    print('       held back in the records:''', '''    if name == 'no share':
        d.check('3c no share: the reason of the seed is told beside its blank cells and those of the mean', [x for x in held if x.startswith(N['supplement'])],
                ['%s: %s, 14 blank cells, independent W1' % (N['supplement'], x) for x in (d.SEEDS[0], 'mean')])
    x = J(root / N['projection'])
    print('       held back in the records:''')
sub(s, "    x = again(change)\n", "    x = again(change)\n", 1)

# ------------------------------------------------------------------ run_finish40, run_missing40, run_endpoint40, check_code40
s = new('run_finish39.py')
sub(s, "ARMS = ('F_product', 'F_statistics', 'F_projection',", "ARMS = ('F_product', 'F_statistics', 'F_acted', 'F_projection',")
sub(s, 'for arm in ARMS[:5] + (ARMS[5:] if', 'for arm in ARMS[:6] + (ARMS[6:] if')
new('run_missing39.py')
new('run_endpoint39.py')
s = new('check_code39.py')

# ------------------------------------------------------------------ make_shapes40
s = new('make_shapes39.py')
sub(s, "ALL = ('F_product', 'F_statistics', 'F_projection',", "ALL = ('F_product', 'F_statistics', 'F_acted', 'F_projection',")

# ------------------------------------------------------------------ drive40
s = new('drive39.py')
sub(s, '"""Runs what supplement 05 and the last review touched, on this PC,', '"""Runs what supplements 05 and 06 and the last two reviews touched, on this PC,')
sub(s, "three seeds from start to end, every seed with a fault, the joint step, the records, the refusals, the endpoint aggregates.\n",
    "three seeds from start to end, every seed with a fault, the joint step, the records, the refusals, the endpoint aggregates,\nthe acts.\n")
sub(s, "'ends_compute', 'ends_call', 'no_status', 'FDE_column'):", "'ends_compute', 'ends_call', 'no_status', 'FDE_column', 'acted_call', 'no_share'):")
sub(s, "'raw', 'F_statistics', 'F_projection', 'F_profile', 'F_endpoint', 'C_profile')\n", "'raw', 'F_statistics', 'F_acted', 'F_projection', 'F_profile', 'F_endpoint', 'C_profile')\n"
    "runs['s06_acted_write'] = (six, 'good', 'raw', 'F_acted', 'F_acted_2')\n")
sub(s, "for a in ('F_product', 'F_statistics', 'F_projection',", "for a in ('F_product', 'F_statistics', 'F_acted', 'F_projection',")
sub(s, "for f in ('top1', 'flat', 'six', 'menus', 'no_C'):", "for f in ('top1', 'flat', 'six', 'still', 'menus', 'no_C'):")
sub(s, "          'refuse': ['run_refuse40.py',", "          **{'acted' + s: ['run_acted40.py', *D('s' + s, 'acted' + s)] for s in ('06', '07', '08')},\n          'refuse': ['run_refuse40.py',")
save()
