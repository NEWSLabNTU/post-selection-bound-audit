from pathlib import Path
H = Path(__file__).resolve().parents[1] / 'rehearsal'
t = (H / 'test_read53.py').read_text('utf-8')


def one(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a)
    t = t.replace(a, b)


one('"""Can read53.py say no?', '"""Supersedes test_read53.py (kept). Can read54.py say no?')
one('that passes, and copies of it with one thing changed. Each case names the asked things that must not hold.', 'that passes, and copies of it with one thing changed. Each case names the asked things that must\nnot hold, and in which of the two truths. Two cases are right results of a rare kind and must pass or be told without breaking the reader off.')
one('Usage: test_read53.py <folder of a passing pair of runs> <kept rows> <new folder for the copies>"""', 'Usage: test_read54.py <folder of a passing pair of runs> <kept rows> <new folder for the copies> <windows> <design> [<part> <of>]"""')
one('import read53_records as r\n    s, g', 'import read53_records as r\n    s, g')
one("base, kept, out = Path(sys.argv[1]).resolve(), sys.argv[2], Path(sys.argv[3]).resolve()", "base, kept, out, n, design = Path(sys.argv[1]).resolve(), sys.argv[2], Path(sys.argv[3]).resolve(), sys.argv[4], sys.argv[5]\npart, of = map(int, sys.argv[6:8] or (0, 1))")
one("def refused(here):\n", '''def put(which, name, edit):
    """edit(document) on one JSON file of the admin folder, the last of that pattern."""
    def f(here):
        p = sorted((here / which / 'root/admin').glob(name))[-1]
        x = J(p)
        edit(x)
        p.write_text(json.dumps(x))
    return f


def made(k, v):
    def f(here):
        x = J(here / 'MADE.json')
        x[k] = v
        (here / 'MADE.json').write_text(json.dumps(x))
    return f


def whole(p, name, f):
    """A whole array of a record changed at once."""
    b = bytearray(p.read_bytes())
    i = b.index(b'\\n') + 1
    for a, s in json.loads(bytes(b[:i]))['arrays']:
        m = 8 * int(np.prod(s))
        if a == name:
            b[i:i + m] = np.asarray(f(np.frombuffer(bytes(b[i:i + m]), '<f8').copy()), '<f8').tobytes()
        i += m
    p.write_bytes(bytes(b))


def one_lost(v):
    v[0] = 0 if v[0] else 1
    return v


def nowhere(here):
    """What the records hold when S acts in no window: a right result of a rare kind."""
    import read53_records as r
    p = folder(here, 'blank')
    w4 = r.record(p / 'F_product')[1]['W4'].copy()
    whole(p / 'F_product', 'W1', lambda v: 0 * v)
    whole(p / 'F_product', 'W2', lambda v: -w4)
    whole(p / 'F_statistics', 'S_choice', lambda v: 0 * v - 1)
    whole(p / 'F_acted', 'S|F0', lambda v: 0 * v)


def log(here):
    with (here / 'planted/root/admin/STORE_20261006.jsonl').open('a') as f:
        f.write(json.dumps(dict(event='failed', arm='F_gain')) + '\\n' + json.dumps(dict(event='sealed', arm='F_gain_2')) + '\\n')


def refused(here):
''')
a, b = t.index('GAIN = '), t.index("bad = 0\nfor k")
t = t[:a] + '''GAIN = 'F_gain at the place S chose against W1: within 1e-7 mm'
EVERY = 'F_gain of every replacement against the definition, worked out anew: within 1e-7 mm'
THERE = 'the two records are there, at the first try'
ALL = 'every record compared here is there'
RELEASE = 'the release: its code, its made-up truth, its windows'
at = lambda h, w: (folder(h, w) / 'F_gain', 'gain')
P, B = (lambda *x: ['planted: ' + k for k in x]), (lambda *x: ['blank: ' + k for k in x])
CASES = {
    'as it is': (lambda h: None, []),
    'a gain moved by 5e-8 mm, inside the limit': (lambda h: change(*at(h, 'planted'), place(folder(h, 'planted'), h, True), 5e-8), []),
    'the blank truth in the place of the planted one': (swap('planted', 'blank'), P('W4', 'W2')),
    'the planted truth in the place of the blank one': (swap('blank', 'planted'), B('W4', 'W2')),
    'the gain at the chosen place moved by 2e-7 mm': (lambda h: change(*at(h, 'planted'), place(folder(h, 'planted'), h, True), 2e-7), P(GAIN, EVERY)),
    'a gain beside the chosen place moved by 2e-7 mm': (lambda h: change(*at(h, 'blank'), place(folder(h, 'blank'), h, False), 2e-7), B(EVERY)),
    'a gain beside the chosen place is no number': (lambda h: change(*at(h, 'blank'), place(folder(h, 'blank'), h, False), float('nan')), B(EVERY)),
    'F_gain is not there': (lambda h: (folder(h, 'blank') / 'F_gain').unlink(), B(THERE, ALL)),
    'F_pick came at the second try': (lambda h: (folder(h, 'planted') / 'F_pick').rename(folder(h, 'planted') / 'F_pick_2'), P(THERE)),
    'the log tells of a record written twice': (log, P('repairs the program did by itself: folders, records written twice, other events')),
    'the acceptance says a kept record is not to be used': (refused, B('lines of the acceptance that name F_gain or F_pick')),
    'the acceptance refused': (put('planted', 'CHECK_20261006_*.json', lambda x: x.update(rc=1)), P('acceptance')),
    'there was a stop': (lambda h: (h / 'planted/root/admin/HOLD_20261006_01.json').write_text('{}'), P('the stops')),
    'a label-free pass ended with 10': (put('blank', 'EXIT_prelabel_20261007_01.json', lambda x: x.update(rc=10)), B('the exits')),
    '06 was not handed over': (lambda h: (h / 'blank/root/admin/HANDED_20261006.json').unlink(), B('06 is handed over')),
    'other programs': (made('programs', '0' * 64), ['both: the pinned programs']),
    'other programs in the release': (put('planted', 'RELEASE.json', lambda x: x['code'].update({sorted(x['code'])[0]: '0' * 64})), P(RELEASE)),
    'another design': (made('design', 'x,along,1,1,1'), ['both: the design']),
    'another number of windows': (made('windows', 5857), ['both: the number of windows']),
    'the numbers of replacements of one window': (lambda h: whole(folder(h, 'planted') / 'F_gain', 'replacements', one_lost), P('replacements of each window as in the menus')),
    'W1 without an act of S': (lambda h: whole(folder(h, 'planted') / 'F_acted', 'S|F0', lambda v: (np.arange(len(v)) != np.flatnonzero(v)[0]) * v), P('W1 is zero where S did not act')),
    'the gain of C-eval of one window': (lambda h: change(folder(h, 'blank') / 'F_statistics', 'baseline', 0, 2e-7), B('the gain of C-eval itself against F_statistics: within 1e-7 mm')),
    'S acts nowhere in the blank one: right, and the reader goes on': (nowhere, []),
}
CASES = dict(list(CASES.items())[part::of])
''' + t[b:]
one("str(HERE / 'read53.py'), str(here), kept]", "str(HERE / 'read54.py'), str(here), kept, n, design]")
one("    p = subprocess.run(", "    p = subprocess.run(")
(H / 'test_read54.py').write_text(t, 'utf-8', newline='\n')
print('ok', len(t.splitlines()))
