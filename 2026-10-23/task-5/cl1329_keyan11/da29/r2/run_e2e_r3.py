"""Research 11, CL1329 r2. One offline run-through, synthetic numbers only, PC only.
From the candidate input (aligned rows with the original execution flag, the original
action and the same-window gains) through seed merging to the final table text, for the
DenseTNT T1 line, the NDPNet T1 route and the MTR formal-F line. Uses the original gain20,
tables21, paper23, paper_routes23, paper24, t1_receiver24 and fitted24 unchanged.
Opens no study file. Supersedes ..\\run_e2e_r2.py for the r2 candidates.
Usage: python -B run_e2e_r3.py <T5 root> <output folder>
Harness note: the PC interpreter is 3.9 and the pinned analysis_core.py line 47 evaluates
an annotation that needs 3.10, so that one module is loaded from its unchanged bytes
with postponed annotations.
Not covered here: the original scoring section of the T1 main.py and the MTR chain
summarize_one -> collect. Those need the server tree and real streams.
"""
import __future__
import hashlib, importlib, shutil, sys, types
from math import fsum
from pathlib import Path
from types import SimpleNamespace as NS

SEEDS = (20261006, 20261007, 20261008)
# kind, x = S against C, y = N6 against C, in mm. E empty menu (both arms fall back to C),
# M non-empty menu and S abstains, X S executes, Z S executes with zero gain.
DATA = {
    20261006: [('E', 0, 0), ('E', 0, 0), ('M', 0, 2.0), ('M', 0, -1.0), ('X', 5.0, 1.0),
               ('X', -2.0, 0.5), ('X', 3.0, -1.0), ('Z', 0, 0), ('M', 0, 0.5), ('X', 1.5, 0.25)],
    20261007: [('E', 0, 0), ('E', 0, 0), ('M', 0, -6.0), ('M', 0, -3.0), ('X', 1.0, 2.5),
               ('X', -1.0, 0.5), ('X', 0.5, 1.0), ('Z', 0, 0), ('M', 0, -1.0), ('X', 2.0, 2.25)],
    20261008: [('E', 0, 0), ('E', 0, 0), ('M', 0, 1.0), ('M', 0, -2.0), ('M', 0, 0.5),
               ('M', 0, -0.25), ('M', 0, 0.0), ('M', 0, 0.75), ('M', 0, -1.5), ('M', 0, 0.5)],
}
# Two six-window sets from the mainline note: same A, same X, same marginals of Y,
# same original summaries and the same D_A. Only T_off tells them apart.
TOY_X = (6, -3, -1, 1, 0, 0)
TOY_A = (1, 1, 1, 1, 0, 0)
TOY_Y = ((-1, 3, 5, -5, 2, -2), (-1, 3, 2, -2, 5, -5))
ORDER = ('B', 'W3', 'B_minus_W3', 'W4', 'N6_S0', 'W2', 'W1', 'S_S0')
LOG = []


def check(name, ok, detail=''):
    LOG.append(('ok  ' if ok else 'FAIL') + ' ' + name + (' | ' + str(detail) if detail != '' else ''))
    return ok


def sha(b):
    return hashlib.sha256(b).hexdigest()


def near(a, b):
    return abs(a - b) < 1e-12


def plain(rows):
    """Independent recomputation by ordinary sums, straight from (kind, x, y)."""
    n = len(rows)
    on = [k in 'XZ' for k, x, y in rows]
    pos, neg = (lambda t: max(t, 0.)), (lambda t: max(-t, 0.))
    mean = lambda f: sum(f(x, y, a) for (k, x, y), a in zip(rows, on)) / n
    out = dict(
        W1=mean(lambda x, y, a: x), W4=mean(lambda x, y, a: y), W2=mean(lambda x, y, a: x - y),
        D_A=mean(lambda x, y, a: a * (x - y)), T_off=mean(lambda x, y, a: (1 - a) * abs(x - y)),
        N_A=mean(lambda x, y, a: a * y),
        a_A=mean(lambda x, y, a: a * (pos(x) - pos(y))), b_A=mean(lambda x, y, a: a * (neg(y) - neg(x))),
        R_A=mean(lambda x, y, a: a * (x - max(y, 0.))),
        absD_A=mean(lambda x, y, a: a * abs(x - y)), absY_A=mean(lambda x, y, a: a * abs(y)),
        u=mean(lambda x, y, a: (1 - a) * pos(y)), v=mean(lambda x, y, a: (1 - a) * neg(y)),
        a=mean(lambda x, y, a: pos(x) - pos(y)), p=mean(lambda x, y, a: pos(pos(x) - pos(y))),
        q=mean(lambda x, y, a: pos(neg(y) - neg(x))),
        acted=sum(on), empty=sum(1 for k, x, y in rows if k == 'E'))
    out['D_off'] = out['W2'] - out['D_A']
    return out


def t1_inputs(model, gates, data=DATA, mutate=None):
    products, per = [], {}
    for s in SEEDS:
        scenes = []
        for i, (kind, x, y) in enumerate(data[s]):
            on = kind in 'XZ'
            menu = [['K', 0]] + ([] if kind == 'E' else [['R', i, 1], ['R', i, 2]])
            cell = dict(C_eval=100.0, N6=100.0 + y, S=100.0 + x, W4=float(y), W2=float(x) - float(y),
                        W1=float(x), W3=None, S_action=['R', i, 1] if on else None,
                        S_abstain=not on, other_totals={})
            scene = {'id': 'w%02d' % i, 'index': i, 'fold': i % 5, 'actions': menu, 'F0-29': cell}
            if mutate is not None:
                mutate(s, i, scene)
            scenes.append(scene)
        n = len(scenes)
        products.append(dict(seed=s, scope='T1', model=model, gate={'pass': gates[s]},
                             census=[['w%02d' % i, True] for i in range(n)], scenes=scenes))
        per[str(s)] = {'views': {'F0-29': {k: {'point': fsum(c['F0-29'][k] for c in scenes) / n}
                                           for k in ('W1', 'W4', 'W2')}}}
    return products, dict(model=model, passing=[s for s in SEEDS if gates[s]], per_seed=per)


def t1_rows(model, j):
    ok = tuple(j['passing'])
    keys = [('seed', (s,)) for s in ok] + ([('joint', ok)] if len(ok) > 1 else [])
    rows = []
    for kind, members in keys:
        for f in ORDER:
            v = 0.0
            if f in ('W1', 'W4', 'W2'):
                v = fsum(j['per_seed'][str(s)]['views']['F0-29'][f]['point'] for s in members) / len(members)
            rows.append((model, None, 'F0-29', 'mm', kind, members, None, f, v))
    return tuple(rows)


class Registrar:
    """Stand-in for the authenticated T1 registrar. Records what it is handed."""
    def __init__(self):
        self.primary = self.text = None

    def verify_later_t1(self, approval, reading):
        return True

    def receive_primary_once(self, pin, passing, styled):
        assert self.primary is None
        self.primary = styled
        return True

    def receive_supplement_once(self, pin, text):
        assert self.text is None
        self.text = text
        return True


def table(text):
    lines = [l.split('\t') for l in text.splitlines()]
    return lines[0], lines[1:]


def first18(text):
    return ['\t'.join(l.split('\t')[:18]) for l in text.splitlines()]


def row_checks(tag, r, col, want):
    got = {k: (float(r[col[k]]) if r[col[k]] != '' else None) for k in col if k.endswith('_mm')}
    for name, key in (('D_A_mm', 'D_A'), ('T_off_mm', 'T_off'), ('D_off_mm', 'D_off'),
                      ('N_A_vs_C_mm', 'N_A'), ('u_off_mm', 'u'), ('v_off_mm', 'v'),
                      ('a_A_mm', 'a_A'), ('b_A_mm', 'b_A'), ('R_A_mm', 'R_A'),
                      ('absD_A_mm', 'absD_A'), ('absY_A_mm', 'absY_A')):
        check('%s %s equals the plain window sum' % (tag, name), near(got[name], want[key]),
              got[name])
    check('%s counts' % tag, int(r[col['S_acted']]) == want['acted']
          and r[col['empty_double_fallback']] == str(want['empty']) and r[col['D_A_status']] == 'same_read')
    off = want['D_off']
    check('%s |D_off| <= T_off <= min(2(p-a)+D_off, 2q-D_off)' % tag,
          abs(off) <= want['T_off'] + 1e-12
          and want['T_off'] <= min(2 * (want['p'] - want['a']) + off, 2 * want['q'] - off) + 1e-12,
          (abs(off), want['T_off']))


def run_t1(out):
    import tables21, tables29, t1_receiver24, t1_receiver29, paper23, paper24, paper29, executed29
    pin = 'ab' * 32
    reading = dict(scope='T1', model='DenseTNT', B5=t1_receiver24.B5, B4=t1_receiver24.CLOSE,
                   activation=t1_receiver24.ACTIVE, B1_closes=t1_receiver24.FAMILY,
                   ruling='synthetic', configuration=pin)
    approval = dict(ruling='synthetic', accepted_K6='cd' * 32, T1_private='ef' * 32)

    def chain(products, j):
        ref = tables21.t1(products, j, 1e-9)
        side = tables29.t1(products, j, 1e-9)
        rows = t1_rows('DenseTNT', j)
        ok = tuple(j['passing'])
        a, b = Registrar(), Registrar()
        assert t1_receiver24.receiver(reading, approval, a)('T1', pin, 'DenseTNT', ok, rows, ref) is True
        assert t1_receiver29.receiver(reading, approval, b)('T1', pin, 'DenseTNT', ok, rows, side) is True
        return ref, side, a.text, b.text

    full = {s: True for s in SEEDS}
    ref, side, base_text, text = chain(*t1_inputs('DenseTNT', full))
    (out / 'E2E_T1.tsv').open('x', encoding='utf-8', newline='').write(text)
    check('T1 original supplement tuples unchanged',
          all(side[k] == ref[k] for k in ref) and set(side) - set(ref) == {'executed_mm', 'executed_status'})
    check('T1 original 18 columns identical to the t1_receiver24 text', first18(text) == base_text.splitlines())
    head, body = table(text)
    check('T1 header', tuple(head) == paper23.HEAD + paper24.EXTRA + paper29.SIGNED, len(head))
    check('T1 row keys', [r[2] for r in body] == [str(s) for s in SEEDS] + ['mean'])
    col = {n: i for i, n in enumerate(head)}
    want = {s: plain(DATA[s]) for s in SEEDS}
    for r, s in zip(body, SEEDS):
        row_checks('T1 %d' % s, r, col, want[s])
        check('T1 %d W2 column untouched' % s, near(float(r[col['W2_mm']]), want[s]['W2']))
    s6, s7, s8, mean = body
    check('negative contribution kept: seed 07 W2 > 0 with D_A < 0',
          float(s7[col['W2_mm']]) > 0 > float(s7[col['D_A_mm']]), s7[col['D_A_mm']])
    check('all abstain: D_A exactly 0 while T_off stays non-zero',
          s8[col['D_A_mm']] == '0.0' and s8[col['S_acted']] == '0' and float(s8[col['T_off_mm']]) > 0.6,
          s8[col['T_off_mm']])
    menu = sum(x - y for k, x, y in DATA[20261006] if k != 'E') / 10
    check('acted differs from menu only: a non-empty-menu flag would give W2 instead',
          near(menu, want[20261006]['W2']) and abs(menu - float(s6[col['D_A_mm']])) > 0.1, menu)
    check('zero-gain replacement counts as executed', int(s6[col['S_acted']]) == 5
          and sum(1 for k, x, y in DATA[20261006] if k == 'X') == 4)
    for k in ('D_A_mm', 'T_off_mm', 'D_off_mm', 'N_A_vs_C_mm', 'a_A_mm', 'b_A_mm', 'R_A_mm'):
        check('T1 mean row %s is the equal-seed mean' % k,
              near(float(mean[col[k]]), fsum(float(r[col[k]]) for r in body[:3]) / 3), mean[col[k]])
    check('T1 mean row counts', mean[col['S_acted']] == '10' and mean[col['windows']] == '30'
          and mean[col['empty_double_fallback']] == '6')

    # The two six-window sets: equal original columns, equal D_A, different T_off and b_A.
    toy = {s: [('X' if a else 'M', float(x), float(y)) for x, y, a in zip(TOY_X, TOY_Y[i % 2], TOY_A)]
           for i, s in enumerate(SEEDS)}
    ref, side, base_text, text = chain(*t1_inputs('DenseTNT', full, data=toy))
    (out / 'E2E_TOY.tsv').open('x', encoding='utf-8', newline='').write(text)
    head, body = table(text)
    check('six-window pair: the 15 original value columns of the two sets are identical',
          body[0][3:18] == body[1][3:18], body[0][3:6])
    check('six-window pair: D_A identical', body[0][col['D_A_mm']] == body[1][col['D_A_mm']],
          body[0][col['D_A_mm']])
    check('six-window pair: T_off 2/3 and 5/3', near(float(body[0][col['T_off_mm']]), 2 / 3)
          and near(float(body[1][col['T_off_mm']]), 5 / 3))
    check('six-window pair: b_A +1/3 and -1/6', near(float(body[0][col['b_A_mm']]), 1 / 3)
          and near(float(body[1][col['b_A_mm']]), -1 / 6),
          (body[0][col['b_A_mm']], body[1][col['b_A_mm']]))
    for r, s in zip(body, SEEDS):
        row_checks('toy %d' % s, r, col, plain(toy[s]))

    # Missing flag in one seed: that seed and the mean stay empty, the pooled set is unchanged.
    def drop(s, i, scene):
        if s == 20261007:
            del scene['F0-29']['S_abstain']
    ref, side, base_text, text = chain(*t1_inputs('DenseTNT', full, mutate=drop))
    head, body = table(text)
    check('missing flag: 18 original columns unchanged, four rows kept',
          first18(text) == base_text.splitlines() and len(body) == 4)
    check('missing flag: seed 07 and mean empty with reason, never counted as abstention',
          all(body[i][col['D_A_mm']] == '' and body[i][col['T_off_mm']] == ''
              and body[i][col['D_A_status']] == 'absent:execution flag' for i in (1, 3)))
    check('missing flag: seeds 06 and 08 keep their values',
          body[0][col['D_A_mm']] == s6[col['D_A_mm']] and body[2][col['T_off_mm']] == s8[col['T_off_mm']])

    def emptied(name, mutate, reason, seed_row=0):
        ref, side, base_text, text = chain(*t1_inputs('DenseTNT', full, mutate=mutate))
        head, body = table(text)
        check(name + ': seed and mean emptied with reason, other seeds and original table intact',
              first18(text) == base_text.splitlines() and body[seed_row][col['D_A_mm']] == ''
              and body[3][col['D_A_mm']] == '' and body[seed_row][col['D_A_status']] == 'absent:' + reason
              and all(body[i][col['D_A_mm']] != '' for i in range(3) if i != seed_row),
              body[seed_row][col['D_A_status']])

    def no_action(s, i, scene):
        if s == 20261006 and scene['F0-29']['S_action'] is not None:
            scene['F0-29']['S_action'] = None
    emptied('flag says executed, action absent', no_action, 'flag and action disagree')

    def illegal(s, i, scene):
        if s == 20261006 and i == 4:
            scene['F0-29']['S_action'] = ['R', 99, 1]
    emptied('action outside the scene menu', illegal, 'action outside the legal menu')

    def swapped(s, i, scene):
        # Windows 3 (abstains) and 7 (executes with zero gain): flags exchanged, actions kept.
        if s == 20261006 and i in (3, 7):
            scene['F0-29']['S_abstain'] = not scene['F0-29']['S_abstain']
    emptied('two flags exchanged, same count', swapped, 'flag and action disagree')

    def gain_off(s, i, scene):
        if s == 20261007 and i == 2:
            c = scene['F0-29']
            c['S'] += 0.5
            c['W1'] += 0.5
            c['W2'] += 0.5
    emptied('abstaining window with a non-zero S gain', gain_off, 'abstention with non-zero S gain', 1)

    def empty_moves(s, i, scene):
        if s == 20261008 and i == 0:
            c = scene['F0-29']
            c['N6'] += 0.25
            c['W4'] += 0.25
            c['W2'] -= 0.25
    ref, side, base_text, text = chain(*t1_inputs('DenseTNT', full, mutate=empty_moves))
    head, body = table(text)
    check('empty menu where N6 does not fall back: values kept, that count left empty',
          body[2][col['D_A_mm']] == '0.0' and body[2][col['empty_double_fallback']] == ''
          and body[3][col['empty_double_fallback']] == '' and body[0][col['empty_double_fallback']] == '2')

    # One seed fails its gate: rows for the passing seeds and their mean only.
    gates = {20261006: True, 20261007: True, 20261008: False}
    ref, side, base_text, text = chain(*t1_inputs('DenseTNT', gates))
    head, body = table(text)
    check('gate fail: rows 06, 07, mean', [r[2] for r in body] == ['20261006', '20261007', 'mean'])
    check('gate fail: mean of two', near(float(body[2][col['D_A_mm']]), 0.15)
          and near(float(body[2][col['T_off_mm']]), 0.675), body[2][col['T_off_mm']])

    # NDPNet: the original receiver accepts DenseTNT only. Route through ndp_finish.
    products, j = t1_inputs('NDPNet', full)
    side = tables29.t1(products, j, 1e-9)
    rows = t1_rows('NDPNet', j)
    sink = NS(model='NDPNet', pin=pin, table=None, rows=None, side21=None)
    recv = paper23.T1Receiver(pin, 'NDPNet', lambda scope, cfg, model, passing, r: True)
    got = []
    finish = paper29.ndp_finish(NS(paper_summary=sink), recv, got.append)
    sink.table, sink.rows, sink.side21 = NS(passing=SEEDS), rows, side
    check('NDPNet: original ndp_finish accepted', finish('NDPNet', SEEDS, rows) is True and len(got) == 1)
    head, body = table(got[0])
    check('NDPNet: 18 original columns equal paper24.t1 of the same receiver, added keys carried',
          first18(got[0]) == paper24.t1(recv).splitlines() and [r[0] for r in body] == ['NDPNet'] * 4
          and near(float(body[1][col['D_A_mm']]), -0.375) and near(float(body[1][col['T_off_mm']]), 1.0))
    lost = paper29.safe(paper24.t1(recv), 'NDPNet', {'W2_side_mm': side['W2_side_mm']})
    check('NDPNet: a side without the added keys gives empty cells, not values',
          all(r[col['D_A_mm']] == '' for r in table(lost)[1]))

    # Function level. Three windows from the mainline note.
    w = [1 / 3] * 3
    x, y = (0., 0., 1.), (2., -2., 0.)
    d = [a - b for a, b in zip(x, y)]
    true_a, wrong_a = [True, False, True], [False, True, True]
    good = executed29.one(x, y, d, true_a, true_a, w, 1e-9)
    check('three windows, true flags: D_A = -1/3', near(good['D_A'], -1 / 3), good['D_A'])
    try:
        executed29.one(x, y, d, wrong_a, true_a, w, 1e-9, count=2)
        check('three windows, flags 011 against actions 101 are refused', False)
    except executed29.Mismatch as e:
        check('three windows, flags 011 against actions 101 are refused', str(e) == 'flag and action disagree', e)
    blind = executed29.one(x, y, d, wrong_a, wrong_a, w, 1e-9, count=2)
    check('recorded limit: if flag and action were wrong together, counts, fallback and algebra '
          'all pass and D_A reads +1', near(blind['D_A'], 1.0), blind['D_A'])
    # Two windows from the mainline review of the first candidate.
    x, y = (2., 0.), (1., -2.)
    d = [a - b for a, b in zip(x, y)]
    for flag, action, why in (([False, True], [True, False], 'flag and action disagree'),
                              ([False, True], [False, True], 'abstention with non-zero S gain')):
        try:
            executed29.one(x, y, d, flag, action, [.5, .5], 1e-9, count=1)
            check('two windows, exchanged flags refused', False, why)
        except executed29.Mismatch as e:
            check('two windows, exchanged flags refused: ' + why, str(e) == why, e)
    check('None among the flags leaves the cell empty',
          executed29.one(x, y, d, [True, None], [True, False], [.5, .5], 1e-9) is None)


def package(root, cand, out):
    base = root / 'cl829_mtr_formal_training_entry' / 'exec'
    pins = [l.split('\t') for l in (base / 'cl1327_mt' / 'OVERLAY.tsv').read_text('utf-8').splitlines()]
    new = dict(reversed(l.split('\t')) for l in (cand / 'mtr' / 'OVERLAY.tsv').read_text('utf-8').splitlines())
    pkg = out / 'fit29'
    pkg.mkdir()
    for pin, name in pins:
        src = base / ('cl1327_mt' if name in ('main.py', 'three.py') else 'cl1324_mt/fitted') / name
        raw = src.read_bytes()
        assert sha(raw) == pin, name
        (pkg / name).write_bytes(raw)
    changed = []
    for name in ('main.py', 'three.py', 'executed29.py'):
        shutil.copyfile(cand / 'mtr' / name, pkg / name)
    for name, pin in new.items():
        assert sha((pkg / name).read_bytes()) == pin, name
        if dict((n, p) for p, n in pins).get(name) != pin:
            changed.append(name)
    return len(pins), len(new), sorted(changed)


def run_mtr(root, cand, out):
    import numpy as np
    import paper23, paper24, paper29
    n_old, n_new, changed = package(root, cand, out)
    check('MTR package: every original OVERLAY entry matched its pin, and the candidate OVERLAY '
          'matches the assembled package', n_old == 30 and n_new == 31
          and changed == ['executed29.py', 'main.py', 'three.py'], (n_old, n_new, changed))
    sys.path.insert(0, str(out))
    if sys.version_info < (3, 10):
        pkg = importlib.import_module('fit29')
        path = out / 'fit29' / 'analysis_core.py'
        mod = types.ModuleType('fit29.analysis_core')
        mod.__file__, mod.__package__ = str(path), 'fit29'
        sys.modules[mod.__name__] = mod
        exec(compile(path.read_bytes(), str(path), 'exec',
                     flags=__future__.annotations.compiler_flag, dont_inherit=True), vars(mod))
        pkg.analysis_core = mod
        check('harness only: analysis_core loaded from unchanged bytes with postponed annotations',
              True, 'interpreter %d.%d' % sys.version_info[:2])
    main = importlib.import_module('fit29.main')
    three = importlib.import_module('fit29.three')
    fitted24 = importlib.import_module('fit29.fitted24')
    src = (out / 'fit29' / 'three.py').read_text('utf-8')
    check('three.py takes the scalars before the per-seed object is dropped',
          0 < src.index('executed[s]=z.executed29') < src.index('del z'))
    ids = ['w%02d' % i for i in range(10)]

    def seed_z(s, bend=None, flag=None, choice=None):
        x = np.array([float(r[1]) for r in DATA[s]])
        y = np.array([float(r[2]) for r in DATA[s]])
        on = np.array([r[0] in 'XZ' for r in DATA[s]])
        ind = {'W1': x.copy(), 'W4': y.copy(), 'W2': x - y}
        if bend is not None:
            ind[bend[0]][bend[1]] += 1e-3
        pick = np.where(on, 3, -1).astype(np.int64)
        if choice is not None:
            pick[choice[0]] = choice[1]
        rows = [NS(L=0 if r[0] == 'E' else 2) for r in DATA[s]]
        z = NS(W1=x, W4=y, W2=x - y, gate={'pass': True}, duals=(None, None, 1e-9),
               fit=NS(acted={'S|F0': on if flag is None else flag}, s_choice=pick), independent=ind)
        return z, rows

    def chain(zs, counts):
        cells = {s: main.executed_share(zs[s][0], zs[s][1], counts[s], 1e-9) for s in SEEDS}
        only = {s: zs[s][0] for s in SEEDS}
        point = lambda k, s: float(fsum(getattr(only[s], k)) / 10)
        report = dict(passers=SEEDS, endpoint={k: dict(
            per={s: (point(k, s), None, None) for s in SEEDS},
            joint=(fsum(point(k, s) for s in SEEDS) / 3, None, None)) for k in ('W1', 'W4', 'W2')})
        report['gain24'] = fitted24.after_joint(only, report, ids)
        ref = dict(report['gain24'])
        report['gain24'] = three.attach_executed(report, only, cells)
        w2 = {(s,): report['endpoint']['W2']['per'][s][0] for s in SEEDS}
        w2[SEEDS] = report['endpoint']['W2']['joint'][0]
        return ref, report['gain24'], paper24.mtr_f(w2, ref), paper29.mtr_f(w2, report['gain24'])

    want = {s: plain(DATA[s]) for s in SEEDS}
    counts = {s: want[s]['acted'] for s in SEEDS}
    ref, side, base_text, text = chain({s: seed_z(s) for s in SEEDS}, counts)
    (out / 'E2E_MTR.tsv').open('x', encoding='utf-8', newline='').write(text)
    check('MTR original supplement keys unchanged',
          all(side[k] == ref[k] for k in ref) and set(side) - set(ref) == {'executed_mm', 'executed_status'})
    check('MTR original 18 columns identical to the paper24.mtr_f text', first18(text) == base_text.splitlines())
    head, body = table(text)
    col = {n: i for i, n in enumerate(head)}
    check('MTR header and rows', tuple(head) == paper23.HEAD + paper24.EXTRA + paper29.SIGNED
          and [r[2] for r in body] == [str(s) for s in SEEDS] + ['mean'] and body[0][0] == 'MTR')
    for r, s in zip(body, SEEDS):
        row_checks('MTR %d' % s, r, col, want[s])
    check('MTR negative kept and mean', float(body[1][col['D_A_mm']]) < 0
          and near(float(body[3][col['D_A_mm']]), 0.1) and near(float(body[3][col['T_off_mm']]), 2 / 3),
          (body[3][col['D_A_mm']], body[3][col['T_off_mm']]))

    def emptied(name, zs, cnt, reason, row=0):
        ref, side, base_text, text = chain(zs, cnt)
        head, body = table(text)
        check('MTR ' + name + ': seed and mean emptied, other seeds and the original table intact',
              side['executed_status'] == 'absent:' + reason and body[row][col['D_A_mm']] == ''
              and body[3][col['D_A_mm']] == '' and first18(text) == base_text.splitlines()
              and all(body[i][col['D_A_mm']] != '' for i in range(3) if i != row),
              side['executed_status'])

    base = lambda: {s: seed_z(s) for s in SEEDS}
    zs = base()
    zs[20261006] = seed_z(20261006, bend=('W2', 4))
    emptied('independent W2 differs inside an executed window', zs, counts, 'independent W2')
    zs = base()
    zs[20261006] = seed_z(20261006, bend=('W4', 5))
    emptied('independent W4 differs inside an executed window', zs, counts, 'independent W4')
    bad = dict(counts)
    bad[20261007] = 4
    emptied('execution count differs from the count the reader keeps', base(), bad, 'execution count', 1)
    zs = base()
    flag = np.array([r[0] in 'XZ' for r in DATA[20261007]], dtype=object)
    flag[2] = None
    zs[20261007] = seed_z(20261007, flag=flag)
    emptied('None in the flag vector is absent, not an abstention', zs, counts, 'execution flag', 1)
    zs = base()
    zs[20261007] = seed_z(20261007, flag=np.array([float(r[0] in 'XZ') for r in DATA[20261007]]))
    emptied('numeric flags are refused before conversion', zs, counts, 'flag type', 1)
    zs = base()
    zs[20261008] = seed_z(20261008, choice=(3, 0))
    emptied('choice index says executed where the flag abstains', zs, counts, 'flag and action disagree', 2)


def main(root, out):
    root, out = Path(root), Path(out)
    here = Path(__file__).resolve().parent
    out.mkdir(parents=True)
    for rel in ('cl1321_keyan10/candidate/t1', 'cl1320_keyan10/supplement', 'cl1323_keyan10',
                'cl1324_keyan10', 'cl1324_keyan10/dense'):
        sys.path.insert(0, str(root / rel))
    sys.path.insert(0, str(here))
    for name, step in (('T1', lambda: run_t1(out)), ('MTR', lambda: run_mtr(root, here / 'cand', out))):
        try:
            step()
        except Exception as e:
            check(name + ' run-through completed', False, type(e).__name__ + ': ' + str(e))
    bad = sum(1 for l in LOG if l.startswith('FAIL'))
    LOG.append('checks=%d failed=%d' % (len(LOG), bad))
    (out / 'E2E_CHECKS.txt').open('x', encoding='utf-8', newline='\n').write('\n'.join(LOG) + '\n')
    print('\n'.join(LOG))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1], sys.argv[2]))
